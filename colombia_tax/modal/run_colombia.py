"""Entrenamiento real y evaluación de Inkling-2-Mini (impuestos de Colombia) en una H200 de Modal.

Usa el Volume "halo-runs" donde smoke_inkling.py::descargar dejó el modelo.
  python -m modal run colombia_tax/modal/run_colombia.py::evaluar --tag base --seeds 0,1,2
  python -m modal run colombia_tax/modal/run_colombia.py::entrenar
  python -m modal run colombia_tax/modal/run_colombia.py::evaluar --tag lora --adapter /mnt/halo/checkpoints/<run>/checkpoint-N --seeds 0,1,2
Cada función tiene timeout, y Modal apaga la GPU al terminar.
"""
from pathlib import Path

import modal

HALO_IMAGE = "public.ecr.aws/whitecircle/halo:hopper-1.3.0"
CT = Path(__file__).resolve().parent.parent
CONFIG = "examples/sft/inkling2/inkling2-mini-colombia-lora.yaml"
VOLUMEN = "/mnt/halo"
SALIDA = f"{VOLUMEN}/checkpoints/inkling2-mini-colombia-lora"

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
    .add_local_file(CT / "modal" / "inkling2-mini-colombia-lora.yaml", f"/workspace/{CONFIG}")
    .add_local_file(CT / "sft" / "train.jsonl", "/workspace/colombia_tax/sft/train.jsonl")
    .add_local_file(CT / "eval" / "evaluar.py", "/workspace/colombia_tax/eval/evaluar.py")
    .add_local_file(CT / "eval" / "preguntas_eval.jsonl", "/workspace/colombia_tax/eval/preguntas_eval.jsonl")
)
volume = modal.Volume.from_name("halo-runs", create_if_missing=True, version=2)
hf_secret = modal.Secret.from_name("huggingface-secret")


@app.function(image=image, gpu="H200", volumes={VOLUMEN: volume}, secrets=[hf_secret], timeout=75 * 60)
def entrenar_remoto() -> int:
    import os
    import time

    import whitehalo as wh

    os.chdir("/workspace")
    t0 = time.time()
    result = wh.sft(wh.example(CONFIG), overrides=[wh.override("output_dir", SALIDA)])
    print(f"SFT terminó con código {result.returncode} en {time.time() - t0:.0f} s", flush=True)
    volume.commit()
    for p in sorted(Path(SALIDA).glob("checkpoint-*")):
        print(p.name, sorted(x.name for x in p.iterdir()))
    return result.returncode


@app.function(image=image, gpu="H200", volumes={VOLUMEN: volume}, secrets=[hf_secret], timeout=110 * 60)
def evaluar_remoto(tag: str, adapter: str, seeds: str, limit: int) -> list:
    import json
    import subprocess

    resultados = []
    for seed in [int(s) for s in seeds.split(",")]:
        out = f"{VOLUMEN}/eval/{tag}-seed{seed}"
        cmd = ["python", "/workspace/colombia_tax/eval/evaluar.py", "--seed", str(seed), "--output_dir", out]
        if adapter:
            cmd += ["--adapter", adapter]
        if limit:
            cmd += ["--limit", str(limit)]
        print("$", " ".join(cmd), flush=True)
        subprocess.run(cmd, check=True)
        volume.commit()
        resultados.append(json.loads(Path(out, "resultado.json").read_text(encoding="utf-8")))
    return resultados


@app.local_entrypoint()
def entrenar() -> None:
    print("código de salida:", entrenar_remoto.remote())


@app.local_entrypoint()
def evaluar(tag: str, seeds: str = "0,1,2", adapter: str = "", limit: int = 0) -> None:
    import json

    for r in evaluar_remoto.remote(tag, adapter, seeds, limit):
        print(json.dumps(r, ensure_ascii=False))
