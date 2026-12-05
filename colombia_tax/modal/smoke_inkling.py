"""Prueba pequeña de Inkling-2-Mini + LoRA en Modal, basada en human-docs/modal.md de Halo.

Dos pasos, para no pagar GPU mientras se descarga el modelo:
  1. descargar   (solo CPU) baja thinkingmachines/Inkling-2-Mini (revisión fijada) al Volume "halo-runs".
  2. entrenar    (una H200) corre 4 pasos de SFT con nuestro dataset y luego una mini evaluación
                 (16 preguntas) del modelo base y del adaptador recién guardado, para probar todo el camino.

Uso, desde la carpeta colombia_tax (privada) o halo/ (copia pública):
  python -m modal run colombia_tax/modal/smoke_inkling.py::descargar
  python -m modal run colombia_tax/modal/smoke_inkling.py::entrenar
"""
from pathlib import Path

import modal

HALO_IMAGE = "public.ecr.aws/whitecircle/halo:hopper-1.3.0"  # H200 = Hopper
MODELO = "thinkingmachines/Inkling-2-Mini"
REVISION = "fcd43a4241eb71e9f56f5f4d4bb125438cc613d9"
CT = Path(__file__).resolve().parent.parent  # carpeta colombia_tax
CONFIG_EJEMPLO = "examples/sft/inkling2/inkling2-mini-smoke.yaml"
VOLUMEN = "/mnt/halo"
SALIDA = f"{VOLUMEN}/checkpoints/inkling2-mini-smoke"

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
    .add_local_file(CT / "modal" / "inkling2-mini-smoke.yaml", f"/workspace/{CONFIG_EJEMPLO}")
    .add_local_file(CT / "sft" / "train.jsonl", "/workspace/colombia_tax/sft/train.jsonl")
    .add_local_file(CT / "eval" / "evaluar.py", "/workspace/colombia_tax/eval/evaluar.py")
    .add_local_file(CT / "eval" / "preguntas_eval.jsonl", "/workspace/colombia_tax/eval/preguntas_eval.jsonl")
)

volume = modal.Volume.from_name("halo-runs", create_if_missing=True, version=2)
hf_secret = modal.Secret.from_name("huggingface-secret")


def _preparar_carpetas() -> None:
    for sub in ("hf", "hf/datasets", "tmp", "checkpoints", "eval"):
        (Path(VOLUMEN) / sub).mkdir(parents=True, exist_ok=True)


@app.function(image=image, cpu=4, memory=16384, volumes={VOLUMEN: volume}, secrets=[hf_secret], timeout=60 * 60)
def descargar() -> None:
    import os

    from huggingface_hub import snapshot_download

    _preparar_carpetas()
    print("HF_TOKEN presente:", bool(os.environ.get("HF_TOKEN")))  # solo sí/no, nunca el valor
    ruta = snapshot_download(MODELO, revision=REVISION)
    print("Modelo en:", ruta)
    volume.commit()


@app.function(image=image, gpu="H200", volumes={VOLUMEN: volume}, secrets=[hf_secret], timeout=45 * 60)
def entrenar() -> int:
    import os
    import subprocess
    import time

    import whitehalo as wh

    _preparar_carpetas()
    subprocess.run(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv"], check=False)
    os.chdir("/workspace")
    t0 = time.time()
    result = wh.sft(wh.example(CONFIG_EJEMPLO), overrides=[wh.override("output_dir", SALIDA)])
    print(f"SFT terminó con código {result.returncode} en {time.time() - t0:.0f} s", flush=True)
    volume.commit()
    if result.returncode != 0:
        return result.returncode
    ckpts = sorted(Path(SALIDA).glob("checkpoint-*"), key=lambda p: int(p.name.split("-")[1]))
    print("checkpoints:", [p.name for p in ckpts], "archivos:", sorted(x.name for x in ckpts[-1].iterdir()), flush=True)
    codigos = []
    for nombre, extra in (("lora", ["--adapter", str(ckpts[-1])]), ("base", [])):
        cmd = ["python", "/workspace/colombia_tax/eval/evaluar.py", "--seed", "0", "--limit", "16",
               "--output_dir", f"{VOLUMEN}/eval/smoke-{nombre}", *extra]
        print("$", " ".join(cmd), flush=True)
        codigos.append(subprocess.run(cmd, check=False).returncode)
        volume.commit()
    print("códigos de la evaluación (lora, base):", codigos)
    return max(codigos)


@app.local_entrypoint()
def main() -> None:
    print("Corre cada paso por separado: ::descargar y luego ::entrenar")
