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
    .add_local_file(CT / "eval" / "preguntas_eval.jsonl", "/workspace/colombia_tax/eval/preguntas_eval.jsonl")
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
def evaluar_remoto(tag: str, adapter: str, weights: str, seed: int, limit: int) -> dict:
    import json
    import subprocess

    out = f"{VOLUMEN}/eval/{tag}-seed{seed}"
    cmd = ["python", "/workspace/colombia_tax/eval/evaluar.py", "--seed", str(seed), "--output_dir", out]
    if adapter:
        cmd += ["--adapter", adapter]
    if weights:
        cmd += ["--weights", weights]
    if limit:
        cmd += ["--limit", str(limit)]
    print("$", " ".join(cmd), flush=True)
    subprocess.run(cmd, check=True)
    volume.commit()
    return json.loads(Path(out, "resultado.json").read_text(encoding="utf-8"))


@app.local_entrypoint()
def entrenar(corrida: str = "lora", max_steps: int = 0, sufijo: str = "") -> None:
    print("código de salida:", entrenar_remoto.remote(corrida, max_steps, sufijo))


@app.local_entrypoint()
def evaluar(tag: str, seeds: str = "0,1,2", adapter: str = "", weights: str = "", limit: int = 0) -> None:
    import json

    args = [(tag, adapter, weights, int(s), limit) for s in seeds.split(",")]
    for r in evaluar_remoto.starmap(args):
        print(json.dumps(r, ensure_ascii=False))
