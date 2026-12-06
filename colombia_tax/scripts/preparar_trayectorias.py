"""Copia las sesiones de Claude Code de este proyecto, borra secretos y datos personales, y las comprime.

Uso:  python colombia_tax/scripts/preparar_trayectorias.py --origen <carpeta de ~/.claude/projects/...> --salida <carpeta>

- Copia cada sesión (*.jsonl) y las carpetas de cada sesión (subagentes, resultados de herramientas). No copia memory/.
- Reemplaza patrones de claves conocidos por [REDACTADO:<tipo>] y cuenta cuántos hubo (nunca imprime el valor).
- Reemplaza el correo, el usuario de Windows y las rutas personales por marcadores genéricos.
- Deja <salida>/trajectories.tar.gz y <salida>/informe.json. Después hay que pasar trufflehog sobre la copia limpia.
"""
import argparse
import json
import re
import shutil
import tarfile
from pathlib import Path

SECRETOS = {
    "huggingface": r"hf_[A-Za-z0-9]{30,}",
    "modal": r"\b(?:ak|as)-[A-Za-z0-9]{20,}",
    "github": r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,})",
    "openai_like": r"\bsk-(?:proj-|or-v1-|ant-)?[A-Za-z0-9_\-]{24,}",
    "aws": r"\bAKIA[0-9A-Z]{16}\b",
    "google_api": r"\bAIza[0-9A-Za-z_\-]{35}\b",
    "slack": r"\bxox[abposr]-[A-Za-z0-9\-]{10,}",
    "jwt": r"\beyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}",
    "bearer": r"(?i)bearer\s+[A-Za-z0-9_\-\.=]{24,}",
    "llave_privada": r"-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z ]*PRIVATE KEY-----",
    "asignacion": r"(?i)\b(?:HF_TOKEN|MODAL_TOKEN_(?:ID|SECRET)|[A-Z_]*API_KEY|[A-Z_]*SECRET)\s*[=:]\s*['\"]?(?!\[REDACTADO)[A-Za-z0-9_\-]{16,}",
}


def personales(usuario: str, correos: list[str]) -> list[tuple[str, str]]:
    pares = []
    for correo in correos:
        pares.append((re.escape(correo), "[correo]"))
        pares.append((re.escape(correo.split("@")[0]), "[usuario]"))
    for sep in (r"\\\\", r"\\", "/"):
        pares.append((rf"(?i)C:{sep}Users{sep}{re.escape(usuario)}", "~"))
    pares.append((rf"(?i)/c/Users/{re.escape(usuario)}", "~"))
    pares.append((rf"(?i)C--Users-{re.escape(usuario)}", "C--Users-usuario"))
    pares.append((rf"(?i)\b{re.escape(usuario)}\b", "usuario"))
    return pares


def limpiar(texto: str, pares, cuenta: dict) -> str:
    for tipo, pat in SECRETOS.items():
        texto, n = re.subn(pat, f"[REDACTADO:{tipo}]", texto)
        cuenta[tipo] = cuenta.get(tipo, 0) + n
    for pat, rep in pares:
        texto, n = re.subn(pat, rep, texto)
        cuenta["personal"] = cuenta.get("personal", 0) + n
    return texto


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--origen", required=True)
    ap.add_argument("--salida", required=True)
    ap.add_argument("--usuario", required=True, help="usuario de Windows a borrar de las rutas")
    ap.add_argument("--correo", action="append", default=[])
    args = ap.parse_args()

    origen, salida = Path(args.origen), Path(args.salida)
    limpio = salida / "trajectories"
    if limpio.exists():
        shutil.rmtree(limpio)
    limpio.mkdir(parents=True)
    pares = personales(args.usuario, args.correo)
    cuenta, archivos = {}, 0
    for f in sorted(origen.rglob("*")):
        rel = f.relative_to(origen)
        if not f.is_file() or rel.parts[0] == "memory":
            continue
        destino = limpio / Path(*[limpiar(p, pares, {}) for p in rel.parts])
        destino.parent.mkdir(parents=True, exist_ok=True)
        try:
            texto = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            print(f"binario omitido: {rel}")
            continue
        destino.write_text(limpiar(texto, pares, cuenta), encoding="utf-8", newline="")
        archivos += 1
    tgz = salida / "trajectories.tar.gz"
    with tarfile.open(tgz, "w:gz") as t:
        t.add(limpio, arcname="trajectories")
    informe = {"archivos": archivos, "reemplazos": cuenta, "tar_gz_mb": round(tgz.stat().st_size / 2**20, 2)}
    (salida / "informe.json").write_text(json.dumps(informe, indent=2), encoding="utf-8")
    print(json.dumps(informe))


if __name__ == "__main__":
    main()
