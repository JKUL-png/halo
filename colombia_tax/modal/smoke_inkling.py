"""Prueba pequeña de Inkling-2-Mini + LoRA en Modal, basada en human-docs/modal.md de Halo.

Dos pasos, para no pagar GPU mientras se descarga el modelo:
  1. descargar   (solo CPU) baja thinkingmachines/Inkling-2-Mini al Volume "halo-runs".
  2. entrenar    (una H200) corre 4 pasos de SFT con colombia_tax/modal/inkling2-mini-smoke.yaml.

Uso, desde la carpeta del proyecto:
  .venv\\Scripts\\python.exe -m modal run colombia_tax/modal/smoke_inkling.py::descargar
  .venv\\Scripts\\python.exe -m modal run colombia_tax/modal/smoke_inkling.py::entrenar
"""
from pathlib import Path

import modal

HALO_IMAGE = "public.ecr.aws/whitecircle/halo:hopper-1.3.0"  # H200 = Hopper
MODELO = "thinkingmachines/Inkling-2-Mini"
CONFIG_LOCAL = Path(__file__).parent / "inkling2-mini-smoke.yaml"
CONFIG_EJEMPLO = "examples/sft/inkling2/inkling2-mini-smoke.yaml"
VOLUMEN = "/mnt/halo"

app = modal.App("colombia-tax-smoke")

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
    .add_local_file(CONFIG_LOCAL, f"/workspace/{CONFIG_EJEMPLO}")
)

volume = modal.Volume.from_name("halo-runs", create_if_missing=True, version=2)
hf_secret = modal.Secret.from_name("huggingface-secret")


def _preparar_carpetas() -> None:
    for sub in ("hf", "hf/datasets", "tmp", "checkpoints"):
        (Path(VOLUMEN) / sub).mkdir(parents=True, exist_ok=True)


@app.function(image=image, cpu=4, memory=16384, volumes={VOLUMEN: volume}, secrets=[hf_secret], timeout=60 * 60)
def descargar() -> None:
    import os

    from huggingface_hub import snapshot_download

    _preparar_carpetas()
    print("HF_TOKEN presente:", bool(os.environ.get("HF_TOKEN")))  # solo sí/no, nunca el valor
    ruta = snapshot_download(MODELO)
    print("Modelo en:", ruta)
    volume.commit()


@app.function(image=image, gpu="H200", volumes={VOLUMEN: volume}, secrets=[hf_secret], timeout=45 * 60)
def entrenar() -> int:
    import os
    import subprocess

    import whitehalo as wh

    _preparar_carpetas()
    subprocess.run(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv"], check=False)
    os.chdir("/workspace")
    result = wh.sft(
        wh.example(CONFIG_EJEMPLO),
        overrides=[wh.override("output_dir", f"{VOLUMEN}/checkpoints/inkling2-mini-smoke")],
    )
    volume.commit()
    return result.returncode


@app.local_entrypoint()
def main() -> None:
    print("Corre cada paso por separado: ::descargar y luego ::entrenar")
