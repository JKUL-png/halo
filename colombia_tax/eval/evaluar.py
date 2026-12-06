"""Evalúa un modelo en las 150 preguntas de impuestos de Colombia. Califica solo, sin APIs ni claves.

Uso (un solo comando; el mismo para el modelo base y para el nuestro):
  python colombia_tax/eval/evaluar.py --seed 0 --output_dir /tmp/ct_eval/base
  python colombia_tax/eval/evaluar.py --adapter <repo HF o carpeta del adaptador> --seed 0 --output_dir /tmp/ct_eval/lora
  python colombia_tax/eval/evaluar.py --expert_adapter <repo HF o carpeta> --seed 0 --output_dir /tmp/ct_eval/expertos
  python colombia_tax/eval/evaluar.py --weights <checkpoint fusionado> --seed 0 --output_dir /tmp/ct_eval/expertos

Genera con transformers (model.generate) dentro de la imagen de Halo. Ningún motor de inferencia ha
servido adaptadores de Inkling-2-Mini, y from_pretrained pasa sus expertos a bf16, así que el adaptador
LoRA de atención se carga con PEFT sobre el modelo base, por el mismo camino que usa Halo en
convert_to_bf16.py --check_inference (load_model: repara los buffers que transformers deja sin inicializar).
Un LoRA sobre los expertos no se carga con PEFT (Halo los guarda como adaptadores agrupados); su corrida guarda el
checkpoint ya fusionado (merge_expert_lora_on_save) y se evalúa con --weights, con el tokenizer del modelo base.
--expert_adapter aplica ese adaptador en memoria dentro del mismo comando (fusionar_expertos.py, con la aritmética del
pliegue de Halo), sobre el modelo base cargado como siempre: no hace falta descargar nada más que el adaptador.
Todo es público: modelo base fijado por revisión, adaptador en HF.

El chat se arma con reasoning_effort "none", como el entrenamiento, y la respuesta se abre con
<|message_model|><|content_text|> (sin bloque de pensamiento), igual para el modelo base y para el nuestro.
Cada pregunta pide terminar con "Respuesta final: ...". Se califica:
  - opcion_multiple: la letra (A-D) de la respuesta final; si no hay letra, la única opción cuyo texto aparece;
  - cifra y calculo: algún número de la respuesta final igual a la respuesta normalizada (formato
    colombiano 1.234.567,89 o inglés 1,234,567.89);
  - articulo: el número de artículo exacto (437-1 no vale por 437-12).
Si el modelo no escribe la línea "Respuesta final", se usan la primera y la última línea de su respuesta
(la misma regla para los dos modelos).
Escribe respuestas.jsonl (texto completo y nota de cada pregunta) y resultado.json (exactitud total,
por tipo y por tema).
"""
import argparse
import json
import re
import time
import unicodedata
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

AQUI = Path(__file__).resolve().parent
MODELO = "thinkingmachines/Inkling-2-Mini"
REVISION = "fcd43a4241eb71e9f56f5f4d4bb125438cc613d9"  # fijada el 2026-12-04
INICIO_RESPUESTA = "<|message_model|><|content_text|>"  # el turno del asistente sin bloque de pensamiento

INSTRUCCION = {
    "opcion_multiple": "Responde en español. Explica brevemente con base en el Estatuto Tributario y termina con una "
                       "última línea exactamente así: \"Respuesta final: <letra>\" (A, B, C o D).",
    "cifra": "Responde en español. Explica brevemente citando el artículo del Estatuto Tributario y termina con una "
             "última línea exactamente así: \"Respuesta final: <cifra>\".",
    "calculo": "Responde en español. Muestra el cálculo paso a paso y termina con una última línea exactamente así: "
               "\"Respuesta final: <valor en pesos>\".",
    "articulo": "Responde en español y termina con una última línea exactamente así: "
                "\"Respuesta final: <número del artículo>\".",
}


# ----------------------------------------------------------------------------------------- calificación
def _norm(s):
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
    return re.sub(r"\s+", " ", re.sub(r"[*_`]", "", s)).strip()


def tiene_linea_final(texto):
    return any(re.search(r"respuesta\s+final", _norm(l)) for l in (texto or "").splitlines())


def lineas_a_calificar(texto):
    lineas = [l.strip() for l in (texto or "").splitlines() if l.strip()]
    finales = [l for l in lineas if re.search(r"respuesta\s+final", _norm(l))]
    if finales:
        ultima = finales[-1]
        return [re.split(r"(?i)respuesta\s+final\s*:?", ultima.replace("*", ""), maxsplit=1)[-1]]
    return [lineas[0], lineas[-1]] if lineas else []


def numeros(texto):
    out = set()
    for m in re.finditer(r"\d[\d.,]*\d|\d", texto):
        t = m.group(0)
        if re.fullmatch(r"\d{1,3}(\.\d{3})+(,\d+)?", t):      # 1.234.567,89
            t = t.replace(".", "").replace(",", ".")
        elif re.fullmatch(r"\d{1,3}(\.\d{3})+\.\d{2}", t):    # 20.000.00 (centavos con punto, como en el art. 868)
            t = t[:-3].replace(".", "") + t[-3:]
        elif re.fullmatch(r"\d{1,3}(,\d{3})+(\.\d+)?", t):    # 1,234,567.89
            t = t.replace(",", "")
        else:
            t = t.replace(",", ".")
            if t.count(".") > 1:
                t = t.replace(".", "")
        try:
            out.add(Decimal(t))
        except InvalidOperation:
            pass
    return out


def calificar(q, texto):
    cand = lineas_a_calificar(texto)
    junto = " ".join(cand)
    tipo = q["tipo"]
    if tipo == "opcion_multiple":
        m = re.findall(r"(?<![A-Za-z])([ABCD])(?![A-Za-z])", junto.replace("*", ""))
        if m:
            return m[-1] == q["respuesta"]
        presentes = [k for k, v in q["opciones"].items() if _norm(v) in _norm(texto)]
        return presentes == [q["respuesta"]]
    if tipo in ("cifra", "calculo"):
        return Decimal(q["respuesta_normalizada"]) in numeros(junto)
    if tipo == "articulo":
        art = re.escape(q["respuesta_normalizada"])
        return re.search(rf"(?<![\d-]){art}(?![\d-]|\.\d)", junto) is not None
    raise ValueError(f"tipo desconocido {tipo}")


def prompt_de(q):
    texto = q["pregunta"]
    if q["tipo"] == "opcion_multiple":
        texto += "\n\n" + "\n".join(f"{k}) {v}" for k, v in sorted(q["opciones"].items()))
    return f"{texto}\n\n{INSTRUCCION[q['tipo']]}"


def texto_respuesta(crudo):
    """Del texto generado (con tokens especiales) se queda con el último bloque <|content_text|>."""
    partes = crudo.split("<|content_text|>")
    t = partes[-1] if len(partes) > 1 else crudo
    t = re.split(r"<\|(?:end_message|content_model_end_sampling|message_\w+)\|>", t)[0]
    return re.sub(r"<\|[^|]*\|>", "", t).strip()


# ----------------------------------------------------------------------------------------- generación
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default=MODELO)
    ap.add_argument("--revision", default=REVISION)
    ap.add_argument("--adapter", default=None, help="adaptador LoRA (repo de HF o carpeta); sin él, el modelo base")
    ap.add_argument("--weights", default=None, help="checkpoint completo ya fusionado (p. ej. LoRA de expertos)")
    ap.add_argument("--expert_adapter", default=None, help="adaptador de expertos (repo de HF o carpeta): se aplica en memoria al modelo base")
    ap.add_argument("--expert_adapter_revision", default=None)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--output_dir", required=True)
    ap.add_argument("--questions", default=str(AQUI / "preguntas_eval.jsonl"))
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--batch_size", type=int, default=16)
    ap.add_argument("--max_new_tokens", type=int, default=1024)
    ap.add_argument("--temperature", type=float, default=0.7)
    ap.add_argument("--top_p", type=float, default=0.95)
    args = ap.parse_args()

    import torch
    from halo.checkpoint.tools.bf16_conversion import load_model  # carga oficial de Halo: repara buffers, aplica PEFT
    from transformers import AutoTokenizer

    preguntas = [json.loads(l) for l in open(args.questions, encoding="utf-8") if l.strip()][: args.limit]
    out = Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)

    tok = AutoTokenizer.from_pretrained(args.model, revision=args.revision)
    tok.padding_side = "left"
    if tok.pad_token is None:
        tok.pad_token = "<|endoftext|>"
    # El adaptador guarda el modelo base y su revisión en adapter_config.json; Halo carga ese base y le aplica PEFT.
    if sum(bool(x) for x in (args.adapter, args.weights, args.expert_adapter)) > 1:
        raise SystemExit("--adapter, --weights y --expert_adapter son excluyentes")
    if args.weights:
        model = load_model(args.weights, "causal_lm", device_map="cuda", dtype=torch.bfloat16)
    elif args.adapter:
        model = load_model(args.adapter, "causal_lm", is_peft=True, device_map="cuda", dtype=torch.bfloat16)
    else:
        model = load_model(args.model, "causal_lm", revision=args.revision, device_map="cuda", dtype=torch.bfloat16)
    if args.expert_adapter:
        import sys
        sys.path.insert(0, str(AQUI))
        from fusionar_expertos import aplicar
        aplicar(model, args.expert_adapter, args.expert_adapter_revision, args.revision)
    model.eval()

    # Aun con "Thinking effort level: 0", Inkling-2-Mini abre un bloque <|content_thinking|> (en inglés) que se
    # come los tokens antes de responder. La respuesta se abre como en el entrenamiento, donde cada turno del
    # asistente empieza con <|message_model|><|content_text|>, y así se hace para los dos modelos.
    textos = [tok.apply_chat_template([{"role": "user", "content": prompt_de(q)}], tokenize=False,
                                      reasoning_effort="none") + INICIO_RESPUESTA for q in preguntas]
    print("prompt de ejemplo:", repr(textos[0][-400:]), flush=True)
    t0 = time.time()
    filas = []
    for i in range(0, len(preguntas), args.batch_size):
        lote = preguntas[i:i + args.batch_size]
        enc = tok(textos[i:i + args.batch_size], return_tensors="pt", padding=True, add_special_tokens=False).to("cuda")
        torch.manual_seed(args.seed * 100003 + i)  # reproducible por semilla y por lote
        with torch.no_grad():
            gen = model.generate(**enc, max_new_tokens=args.max_new_tokens, do_sample=True,
                                 temperature=args.temperature, top_p=args.top_p, pad_token_id=tok.pad_token_id)
        for q, g in zip(lote, gen[:, enc["input_ids"].shape[1]:]):
            crudo = tok.decode(g, skip_special_tokens=False)
            resp = texto_respuesta(crudo)
            filas.append({"id": q["id"], "tema": q["tema"], "tipo": q["tipo"], "correcta": calificar(q, resp),
                          "linea_final": tiene_linea_final(resp),
                          "esperada": q["respuesta"], "respuesta": resp, "crudo": crudo})
        print(f"{len(filas)}/{len(preguntas)} preguntas, {time.time() - t0:.0f} s", flush=True)

    with open(out / "respuestas.jsonl", "w", encoding="utf-8", newline="\n") as f:
        for r in filas:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    por = lambda clave: {k: round(sum(v) / len(v), 4) for k, v in agrupar(filas, clave).items()}  # noqa: E731
    resultado = {
        "metric": "exactitud en 150 preguntas de impuestos de Colombia",
        "accuracy": round(sum(r["correcta"] for r in filas) / len(filas), 4),
        "n": len(filas), "por_tipo": por("tipo"), "por_tema": por("tema"),
        "con_linea_final": round(sum(r["linea_final"] for r in filas) / len(filas), 4),
        "model": args.model, "revision": args.revision, "adapter": args.adapter, "weights": args.weights, "expert_adapter": args.expert_adapter, "seed": args.seed,
        "sampling": {"temperature": args.temperature, "top_p": args.top_p, "max_new_tokens": args.max_new_tokens,
                     "reasoning_effort": "none"},
        "segundos": round(time.time() - t0),
        "gpu_pico_gib": round(torch.cuda.max_memory_allocated() / 2**30, 1),
    }
    (out / "resultado.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(resultado, ensure_ascii=False))


def agrupar(filas, clave):
    g = defaultdict(list)
    for r in filas:
        g[r[clave]].append(r["correcta"])
    return g


if __name__ == "__main__":
    main()
