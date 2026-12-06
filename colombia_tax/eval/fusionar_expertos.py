"""Aplica el adaptador LoRA de expertos (corrida 2) a Inkling-2-Mini en memoria, con la misma aritmética que Halo.

evaluar.py --expert_adapter lo usa: carga el modelo base con el cargador oficial de Halo (load_model, que pasa los
expertos a bf16 como from_pretrained) y le suma los deltas antes de generar. No escribe nada en disco.

Por qué así: Halo guarda los adaptadores de los expertos como tensores agrupados (peft_type LORA_WITH_EP_EXPERT_LORA),
que PEFT no carga. Su fusión por streaming (scripts/after_training/merge_peft_adapters.py) se niega sobre la release,
que guarda los expertos empaquetados (NVFP4/MXFP8), y también sobre una copia bf16 de Mini, cuyo checkpoint guarda los
expertos con otro nombre (model.llm...experts.w13_weight / w2_weight) que el de la capa (probado el 2026-12-05). El
único pliegue de Halo para estos adaptadores es merge_expert_lora_on_save, al guardar durante el entrenamiento.

La aritmética es la de ese pliegue (halo/distributed/expert_parallel/moe_layer/gather.py y
halo/models/moe/expert_lora_spec.py::expert_lora_delta):
  - expertos: delta = escala · bmm(A.float(), B.float()), con A [E, in, r] y B [E, r, out] en la convención de la capa
    EP ([E, K, N]); el modelo de transformers guarda gate_up_proj como [E, 2M, H] y down_proj como [E, H, M], la
    transpuesta (halo/distributed/expert_parallel/moe_layer/compute.py::_init_fused_glu_params), así que
    W = (W.float() + delta.transpose(1, 2)).to(bf16);
  - o_proj.linear (PEFT): W = (W.float() + escala · B.float() @ A.float()).to(bf16);
  - escala = lora_alpha / r (sin rslora).

--verificar_contra <checkpoint fusionado por el entrenamiento> carga además ese checkpoint y compara cada peso.
"""
import argparse
import json
import re
from pathlib import Path

MODELO = "thinkingmachines/Inkling-2-Mini"
REVISION = "fcd43a4241eb71e9f56f5f4d4bb125438cc613d9"
PREFIJO = "base_model.model."
_EXPERTO = re.compile(r"^(?P<mod>.+\.mlp\.experts)\.(?P<attr>gate_up_proj|down_proj)\.lora_(?P<lado>[AB])$")
_LINEAL = re.compile(r"^(?P<mod>.+)\.lora_(?P<lado>[AB])\.weight$")


def bajar_adaptador(adapter: str, revision: str | None = None) -> Path:
    if Path(adapter).is_dir():
        return Path(adapter)
    from huggingface_hub import snapshot_download
    return Path(snapshot_download(adapter, revision=revision, allow_patterns=["adapter_config.json", "*.safetensors"]))


def leer_adaptador(adapter: str, revision: str | None = None, model: str = MODELO, model_revision: str = REVISION):
    from safetensors.torch import load_file

    carpeta = bajar_adaptador(adapter, revision)
    cfg = json.loads((carpeta / "adapter_config.json").read_text(encoding="utf-8"))
    if cfg.get("base_model_name_or_path") != model or cfg.get("revision") not in (None, model_revision):
        raise SystemExit(f"el adaptador es de {cfg.get('base_model_name_or_path')}@{cfg.get('revision')}, "
                         f"no de {model}@{model_revision}")
    ep = cfg.get("ep_expert_lora") or {}
    for c in (cfg, ep):
        if c and c.get("use_rslora"):
            raise SystemExit("rslora no está soportado aquí")
    escala = cfg["lora_alpha"] / cfg["r"]
    escala_exp = ep.get("lora_alpha", cfg["lora_alpha"]) / ep.get("r", cfg["r"])
    return load_file(str(carpeta / "adapter_model.safetensors")), escala, escala_exp


def aplicar(model, adapter: str, revision: str | None = None, model_revision: str = REVISION) -> dict:
    """Suma los deltas del adaptador a los pesos de ``model`` (in place). Devuelve cuántos tensores tocó."""
    import torch

    tensores, escala, escala_exp = leer_adaptador(adapter, revision, model_revision=model_revision)
    params = dict(model.named_parameters())
    pares = {}
    for k, t in tensores.items():
        nombre = k[len(PREFIJO):] if k.startswith(PREFIJO) else k
        m = _EXPERTO.match(nombre)
        if m:
            pares.setdefault(("experto", f"{m['mod']}.{m['attr']}"), {})[m["lado"]] = t
            continue
        m = _LINEAL.match(nombre)
        if not m:
            raise SystemExit(f"clave del adaptador que no sé aplicar: {k}")
        pares.setdefault(("lineal", f"{m['mod']}.weight"), {})[m["lado"]] = t
    tocados = {"experto": 0, "lineal": 0}
    with torch.no_grad():
        for (tipo, destino), ab in sorted(pares.items()):
            if destino not in params:
                raise SystemExit(f"el modelo no tiene {destino}")
            w = params[destino]
            a, b = ab["A"].to(w.device).float(), ab["B"].to(w.device).float()
            if tipo == "experto":
                delta = (escala_exp * torch.bmm(a, b)).transpose(1, 2)
            else:
                delta = escala * (b @ a)
            if delta.shape != w.shape:
                raise SystemExit(f"{destino}: delta {tuple(delta.shape)} y peso {tuple(w.shape)} no coinciden")
            w.copy_((w.float() + delta).to(w.dtype))
            tocados[tipo] += 1
    print(f"adaptador aplicado: {tocados['experto']} tensores de expertos y {tocados['lineal']} lineales "
          f"(escala {escala_exp:g} / {escala:g})", flush=True)
    return tocados


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--adapter", required=True, help="repo de HF o carpeta con adapter_config.json y adapter_model.safetensors")
    ap.add_argument("--adapter_revision", default=None)
    ap.add_argument("--model", default=MODELO)
    ap.add_argument("--revision", default=REVISION)
    ap.add_argument("--verificar_contra", required=True, help="checkpoint fusionado por el entrenamiento")
    args = ap.parse_args()

    import torch
    from halo.checkpoint.tools.bf16_conversion import load_model

    model = load_model(args.model, "causal_lm", revision=args.revision, device_map="cuda", dtype=torch.bfloat16)
    tocados = aplicar(model, args.adapter, args.adapter_revision, args.revision)
    adaptados = lambda n: ".mlp.experts." in n or ".self_attn.o_proj.linear." in n  # noqa: E731
    ref = load_model(args.verificar_contra, "causal_lm", device_map="cuda", dtype=torch.bfloat16)
    rp = dict(ref.named_parameters())
    resumen = {"tensores": 0, "identicos": 0, "max_dif": 0.0, "peor": None, "tocados": tocados,
               "faltan_en_ref": [], "dif_fuera_de_lora": 0}
    for n, p in model.named_parameters():
        if n not in rp:
            resumen["faltan_en_ref"].append(n)
            continue
        q = rp[n]
        resumen["tensores"] += 1
        if p.shape != q.shape:
            raise SystemExit(f"{n}: forma {tuple(p.shape)} contra {tuple(q.shape)} en la referencia")
        dif = float((p.float() - q.float()).abs().max())
        if dif == 0:
            resumen["identicos"] += 1
        elif not adaptados(n):
            resumen["dif_fuera_de_lora"] += 1
        if dif > resumen["max_dif"]:
            resumen["max_dif"], resumen["peor"] = dif, n
            resumen["peor_escala"] = float(q.float().abs().mean())
            resumen["peor_frac_distinta"] = float((p != q).float().mean())
    resumen["faltan_en_ref"] = resumen["faltan_en_ref"][:5]
    print("VERIFICACION", json.dumps(resumen), flush=True)


if __name__ == "__main__":
    main()
