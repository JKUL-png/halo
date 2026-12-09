"""Entrenamiento y evaluación de Inkling-2-Mini (impuestos de Colombia) en H200 de Modal.

Usa el Volume "halo-runs" donde smoke_inkling.py::descargar dejó el modelo.
  python -m modal run colombia_tax/modal/run_colombia.py::evaluar --tag base --seeds 0,1,2
  python -m modal run colombia_tax/modal/run_colombia.py::entrenar --corrida lora       # corrida 0 (r16, 3 épocas)
  python -m modal run colombia_tax/modal/run_colombia.py::entrenar --corrida r64        # corrida 1
  python -m modal run colombia_tax/modal/run_colombia.py::entrenar --corrida expertos   # corrida 2
  python -m modal run colombia_tax/modal/run_colombia.py::evaluar --tag lora --adapter /mnt/halo/checkpoints/<run>/checkpoint-N
  python -m modal run colombia_tax/modal/run_colombia.py::evaluar --tag expertos --weights /mnt/halo/checkpoints/<run>/checkpoint-N
Una prueba corta: entrenar --corrida expertos --max-steps 2 --sufijo smoke, y evaluar --limit 8.
Cada semilla se evalúa en su propia H200, en paralelo. Cada función tiene timeout, y Modal apaga la GPU al terminar.
"""
from pathlib import Path

import modal

HALO_IMAGE = "public.ecr.aws/whitecircle/halo:hopper-1.3.0"
CT = Path(__file__).resolve().parent.parent
VOLUMEN = "/mnt/halo"
# corrida -> config de Halo (en el repo, examples/sft/inkling2/<nombre>)
CORRIDAS = {
    "lora": "inkling2-mini-colombia-lora.yaml",
    "r64": "inkling2-mini-colombia-r64.yaml",
    "expertos": "inkling2-mini-colombia-expertos.yaml",
}
EJEMPLOS = "examples/sft/inkling2"

app = modal.App("colombia-tax-run")
image = (
    modal.Image.from_registry(HALO_IMAGE)
    .entrypoint([])
    .run_commands("pip install 'whitehalo==1.3.0'")
    .env(
        {
            "PYTHONPATH": "/workspace",
            "CUDA_DEVICE_MAX_CONNECTIONS": "1",
            "PYTORCH_CUDA_ALLOC_CONF": "expandable_segments:True",
            "HF_HOME": f"{VOLUMEN}/hf",
            "HF_DATASETS_CACHE": f"{VOLUMEN}/hf/datasets",
            "TMPDIR": f"{VOLUMEN}/tmp",
            "HALO_DATA_ROOT": VOLUMEN,
            "HALO_IN_CONTAINER": "1",
        }
    )
    .add_local_file(CT / "sft" / "train.jsonl", "/workspace/colombia_tax/sft/train.jsonl")
    .add_local_file(CT / "eval" / "evaluar.py", "/workspace/colombia_tax/eval/evaluar.py")
    .add_local_file(CT / "eval" / "fusionar_expertos.py", "/workspace/colombia_tax/eval/fusionar_expertos.py")
    .add_local_file(CT / "hf" / "tarjeta_dataset.txt", "/workspace/colombia_tax/hf/tarjeta_dataset.txt")
    .add_local_file(CT / "hf" / "tarjeta_modelo.txt", "/workspace/colombia_tax/hf/tarjeta_modelo.txt")
    .add_local_file(CT / "eval" / "preguntas_eval.jsonl", "/workspace/colombia_tax/eval/preguntas_eval.jsonl")
    .add_local_dir(CT / "hf" / "space", "/workspace/colombia_tax/hf/space")
    .add_local_file(CT / "hf" / "tarjeta_space.txt", "/workspace/colombia_tax/hf/tarjeta_space.txt")
)
for _nombre in CORRIDAS.values():
    image = image.add_local_file(CT / "modal" / _nombre, f"/workspace/{EJEMPLOS}/{_nombre}")
volume = modal.Volume.from_name("halo-runs", create_if_missing=True, version=2)
hf_secret = modal.Secret.from_name("huggingface-secret")


@app.function(image=image, gpu="H200", volumes={VOLUMEN: volume}, secrets=[hf_secret], timeout=90 * 60)
def entrenar_remoto(corrida: str, max_steps: int = 0, sufijo: str = "") -> int:
    import os
    import time

    import whitehalo as wh

    os.chdir("/workspace")
    salida = f"{VOLUMEN}/checkpoints/{Path(CORRIDAS[corrida]).stem}{'-' + sufijo if sufijo else ''}"
    overrides = [wh.override("output_dir", salida)]
    if max_steps:
        overrides += [wh.override("max_steps", str(max_steps)), wh.override("save_strategy", "steps"),
                      wh.override("save_steps", str(max_steps)), wh.override("eval_strategy", "no")]
    print("salida:", salida, flush=True)
    t0 = time.time()
    result = wh.sft(wh.example(f"{EJEMPLOS}/{CORRIDAS[corrida]}"), overrides=overrides)
    print(f"SFT terminó con código {result.returncode} en {time.time() - t0:.0f} s", flush=True)
    volume.commit()
    for p in sorted(Path(salida).glob("checkpoint-*")):
        print(p.name, sorted(x.name for x in p.iterdir()))
    return result.returncode


@app.function(image=image, gpu="H200", volumes={VOLUMEN: volume}, secrets=[hf_secret], timeout=60 * 60)
def evaluar_remoto(tag: str, adapter: str, weights: str, seed: int, limit: int, expert_adapter: str = "") -> dict:
    import json
    import subprocess

    out = f"{VOLUMEN}/eval/{tag}-seed{seed}"
    cmd = ["python", "/workspace/colombia_tax/eval/evaluar.py", "--seed", str(seed), "--output_dir", out]
    if adapter:
        cmd += ["--adapter", adapter]
    if weights:
        cmd += ["--weights", weights]
    if expert_adapter:
        cmd += ["--expert_adapter", expert_adapter]
    if limit:
        cmd += ["--limit", str(limit)]
    print("$", " ".join(cmd), flush=True)
    subprocess.run(cmd, check=True)
    volume.commit()
    return json.loads(Path(out, "resultado.json").read_text(encoding="utf-8"))


@app.function(image=image, gpu="H200", memory=160 * 1024, volumes={VOLUMEN: volume}, timeout=90 * 60)
def probar_fusion(adapter: str, referencia: str, seed: int, limit: int) -> dict:
    """1) Verifica el pliegue en memoria (fusionar_expertos.py) contra el checkpoint que el entrenamiento guardó
    fusionado. 2) Corre el eval_command de los jueces con --expert_adapter desde cero: sin token (no se monta el
    secreto) y con la base descargada a /tmp. Mide tiempo, disco y GPU."""
    import json
    import os
    import subprocess
    import time

    env = dict(os.environ, HF_HOME="/tmp/hf", HF_DATASETS_CACHE="/tmp/hf/datasets", TMPDIR="/tmp")
    env.pop("HF_TOKEN", None)
    t0 = time.time()
    ver = subprocess.run(["python", "colombia_tax/eval/fusionar_expertos.py", "--adapter", adapter,
                          "--verificar_contra", referencia], cwd="/workspace", env=env, capture_output=True, text=True)
    print(ver.stdout[-3000:], ver.stderr[-3000:], flush=True)
    ver.check_returncode()
    verificacion = json.loads(next(l for l in ver.stdout.splitlines() if l.startswith("VERIFICACION "))[13:])
    t_ver = time.time() - t0

    out = f"{VOLUMEN}/eval/expertos-fusion-seed{seed}"
    cmd = ["python", "colombia_tax/eval/evaluar.py", "--expert_adapter", adapter, "--seed", str(seed), "--output_dir", out]
    if limit:
        cmd += ["--limit", str(limit)]
    print("$", " ".join(cmd), flush=True)
    t0 = time.time()
    subprocess.run(cmd, check=True, cwd="/workspace", env=env)
    total = time.time() - t0
    volume.commit()
    res = json.loads(Path(out, "resultado.json").read_text(encoding="utf-8"))
    disco = subprocess.run("du -sh /tmp/hf", shell=True, capture_output=True, text=True).stdout
    return {"verificacion": verificacion, "verificacion_s": round(t_ver), "eval_total_s": round(total),
            "resultado": res, "disco_cache_hf": disco}


@app.local_entrypoint()
def fusion(adapter: str = f"{VOLUMEN}/checkpoints/inkling2-mini-colombia-expertos/checkpoint-56/resume_adapter",
           referencia: str = f"{VOLUMEN}/checkpoints/inkling2-mini-colombia-expertos/checkpoint-56",
           seed: int = 0, limit: int = 0) -> None:
    import json

    print(json.dumps(probar_fusion.remote(adapter, referencia, seed, limit), ensure_ascii=False, indent=1))


@app.function(image=image, gpu="H200", volumes={VOLUMEN: volume}, secrets=[hf_secret], timeout=120 * 60)
def comando_remoto(comando: str, publico: bool) -> str:
    """Corre un comando de evaluación tal cual, desde /workspace, con la caché de HF vacía en /tmp. Sin token si
    publico=True (como los jueces); con el token solo mientras los repos de HF sigan privados."""
    import os
    import shlex
    import subprocess
    import time

    env = dict(os.environ, HF_HOME="/tmp/hf", HF_DATASETS_CACHE="/tmp/hf/datasets", TMPDIR="/tmp")
    if publico:
        env.pop("HF_TOKEN", None)
    print("$", comando, flush=True)
    t0 = time.time()
    subprocess.run(shlex.split(comando), check=True, cwd="/workspace", env=env)
    print(f"comando terminado en {time.time() - t0:.0f} s", flush=True)
    salida = next((a for a in shlex.split(comando)[shlex.split(comando).index("--output_dir") + 1:][:1]), None)
    if salida and Path(salida, "resumen.json").exists():
        return Path(salida, "resumen.json").read_text(encoding="utf-8")
    return ""


@app.local_entrypoint()
def comando(cmd: str, publico: bool = False) -> None:
    print(comando_remoto.remote(cmd, publico))


REPO_ADAPTADOR = "JKU7/Inkling-2-Mini-colombia-tax-expert-lora"
REPO_DATASET = "JKU7/colombia-tax-sft-es"
ADAPTADOR_FINAL = f"{VOLUMEN}/checkpoints/inkling2-mini-colombia-expertos/checkpoint-56/resume_adapter"


def _hacer_publico(api, repo: str, repo_type: str) -> None:
    if hasattr(api, "update_repo_settings"):
        api.update_repo_settings(repo, private=False, repo_type=repo_type)
    else:
        api.update_repo_visibility(repo, private=False, repo_type=repo_type)


@app.function(image=image, volumes={VOLUMEN: volume}, secrets=[hf_secret], cpu=2, timeout=30 * 60)
def subir_hf_remoto(publico: bool) -> dict:
    """Sube el dataset (sft/train.jsonl + tarjeta) y el adaptador final sin fusionar (resume_adapter/ + tarjeta).
    Crea los repos privados salvo con publico=True. Devuelve la revisión (commit) de cada repo, para fijarla."""
    import shutil
    import tempfile

    from huggingface_hub import HfApi

    api = HfApi()
    out = {}
    with tempfile.TemporaryDirectory() as tmp:
        ds = Path(tmp, "dataset")
        (ds / "data").mkdir(parents=True)
        shutil.copyfile("/workspace/colombia_tax/sft/train.jsonl", ds / "data" / "train.jsonl")
        shutil.copyfile("/workspace/colombia_tax/hf/tarjeta_dataset.txt", ds / "README.md")
        api.create_repo(REPO_DATASET, repo_type="dataset", private=not publico, exist_ok=True)
        c = api.upload_folder(repo_id=REPO_DATASET, repo_type="dataset", folder_path=str(ds),
                              commit_message="Colombian tax SFT data (618 rows) for the White Circle Halo Competition")
        out["dataset"] = {"repo": REPO_DATASET, "revision": c.oid}

        ad = Path(tmp, "adaptador")
        ad.mkdir()
        for f in ("adapter_config.json", "adapter_model.safetensors"):
            shutil.copyfile(Path(ADAPTADOR_FINAL, f), ad / f)
        shutil.copyfile("/workspace/colombia_tax/hf/tarjeta_modelo.txt", ad / "README.md")
        api.create_repo(REPO_ADAPTADOR, repo_type="model", private=not publico, exist_ok=True)
        c = api.upload_folder(repo_id=REPO_ADAPTADOR, folder_path=str(ad),
                              commit_message="Expert LoRA adapter (run 2) for the White Circle Halo Competition")
        out["adaptador"] = {"repo": REPO_ADAPTADOR, "revision": c.oid}
    for k in ("dataset", "adaptador"):
        if publico:  # create_repo(exist_ok=True) no cambia la visibilidad de un repo que ya existe
            _hacer_publico(api, out[k]["repo"], "dataset" if k == "dataset" else "model")
        out[k]["privado"] = api.repo_info(out[k]["repo"], repo_type="dataset" if k == "dataset" else "model").private
    return out


@app.local_entrypoint()
def subir_hf(confirmo: bool = False, publico: bool = False) -> None:
    """Solo con el OK del usuario: --confirmo (privado) o --confirmo --publico."""
    if not confirmo:
        raise SystemExit("no se sube nada sin --confirmo (y el OK del usuario)")
    print(subir_hf_remoto.remote(publico))


REPO_SPACE = "JKU7/colombia-tax-halo-writeup"


@app.function(image=image, secrets=[hf_secret], cpu=1, timeout=15 * 60)
def subir_space_remoto(publico: bool) -> dict:
    """Sube el write-up (página generada por build_data.py + README.md) a un Space estático. Privado salvo con publico=True."""
    from huggingface_hub import HfApi

    import shutil
    import tempfile

    api = HfApi()
    api.create_repo(REPO_SPACE, repo_type="space", space_sdk="static", private=not publico, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for f in ("index.html", "style.css", "app.js", "data.js"):  # build_data.py y la plantilla no se publican en el Space
            shutil.copyfile(f"/workspace/colombia_tax/hf/space/{f}", Path(tmp, f))
        shutil.copyfile("/workspace/colombia_tax/hf/tarjeta_space.txt", Path(tmp, "README.md"))
        c = api.upload_folder(repo_id=REPO_SPACE, repo_type="space", folder_path=tmp,
                              commit_message="Write-up for the White Circle Halo Competition")
    if publico:
        _hacer_publico(api, REPO_SPACE, "space")
    return {"repo": REPO_SPACE, "revision": c.oid, "privado": api.repo_info(REPO_SPACE, repo_type="space").private}


@app.local_entrypoint()
def subir_space(confirmo: bool = False, publico: bool = False) -> None:
    """Solo con el OK del usuario: --confirmo (privado) o --confirmo --publico."""
    if not confirmo:
        raise SystemExit("no se sube nada sin --confirmo (y el OK del usuario)")
    print(subir_space_remoto.remote(publico))


REPO_TRAYECTORIAS = "JKU7/colombia-tax-halo-trajectories"


@app.function(image=image, secrets=[hf_secret], cpu=1, timeout=15 * 60)
def subir_trayectorias_remoto(tar_gz: bytes, tarjeta: str) -> dict:
    """Sube trajectories.tar.gz (ya limpio con preparar_trayectorias.py) a un dataset público de HF."""
    import tempfile

    from huggingface_hub import HfApi

    api = HfApi()
    api.create_repo(REPO_TRAYECTORIAS, repo_type="dataset", private=False, exist_ok=True)
    _hacer_publico(api, REPO_TRAYECTORIAS, "dataset")
    with tempfile.TemporaryDirectory() as tmp:
        Path(tmp, "trajectories.tar.gz").write_bytes(tar_gz)
        Path(tmp, "README.md").write_text(tarjeta, encoding="utf-8")
        c = api.upload_folder(repo_id=REPO_TRAYECTORIAS, repo_type="dataset", folder_path=tmp,
                              commit_message="Claude Code trajectories for the White Circle Halo Competition")
    return {"repo": REPO_TRAYECTORIAS, "revision": c.oid,
            "privado": api.repo_info(REPO_TRAYECTORIAS, repo_type="dataset").private}


@app.local_entrypoint()
def subir_trayectorias(archivo: str, tarjeta: str, confirmo: bool = False) -> None:
    """Solo con el OK del usuario: --archivo trajectories.tar.gz --tarjeta tarjeta.md --confirmo."""
    if not confirmo:
        raise SystemExit("no se sube nada sin --confirmo (y el OK del usuario)")
    print(subir_trayectorias_remoto.remote(Path(archivo).read_bytes(), Path(tarjeta).read_text(encoding="utf-8")))


@app.local_entrypoint()
def entrenar(corrida: str = "lora", max_steps: int = 0, sufijo: str = "") -> None:
    print("código de salida:", entrenar_remoto.remote(corrida, max_steps, sufijo))


@app.local_entrypoint()
def evaluar(tag: str, seeds: str = "0,1,2", adapter: str = "", weights: str = "", limit: int = 0,
            expert_adapter: str = "") -> None:
    import json

    args = [(tag, adapter, weights, int(s), limit, expert_adapter) for s in seeds.split(",")]
    for r in evaluar_remoto.starmap(args):
        print(json.dumps(r, ensure_ascii=False))
