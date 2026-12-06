"""Copia las sesiones de Claude Code de este proyecto, borra secretos y datos personales, y las comprime.

Uso:  python colombia_tax/scripts/preparar_trayectorias.py --origen <carpeta de ~/.claude/projects/...> --salida <carpeta>

- Copia cada sesión (*.jsonl) y las carpetas de cada sesión (subagentes, resultados de herramientas). No copia memory/.
- Reemplaza patrones de claves conocidos por [REDACTADO:<tipo>] y cuenta cuántos hubo (nunca imprime el valor).
- Reemplaza los correos por jkul@redacted y el usuario de Windows, los nombres y las rutas por JKUL (C:/Users/JKUL/...).
- Deja <salida>/trajectories.tar.gz y <salida>/informe.json. Con --trufflehog <exe> pasa trufflehog sobre la copia limpia, borra lo que encuentre y vuelve a escanear (debe dar 0).
"""
import argparse
import json
import re
import shutil
import subprocess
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


ALIAS, CORREO_ALIAS = "JKUL", "jkul@redacted"


def personales(usuario: str, correos: list[str], nombres: list[str]) -> list[tuple[str, str]]:
    """Todo lo personal pasa a un solo alias: correos -> jkul@redacted; usuario, nombres y rutas -> JKUL."""
    pares = [(r"[\w.+*${}-]*@users\.noreply\.github\.com", CORREO_ALIAS)]
    for correo in correos:
        pares.append((re.escape(correo), CORREO_ALIAS))
    for correo in correos:
        pares.append((rf"(?i)\b{re.escape(correo.split('@')[0])}\b", ALIAS))
    # La ruta conserva su separador: \\ (JSON), \ (texto) o /.
    for sep in (r"\\\\", r"\\", "/"):
        pares.append((rf"(?i)C:{sep}Users{sep}{re.escape(usuario)}\b", f"C:{sep}Users{sep}{ALIAS}"))
    pares.append((rf"(?i)/c/Users/{re.escape(usuario)}\b", f"/c/Users/{ALIAS}"))
    pares.append((rf"(?i)C--Users-{re.escape(usuario)}\b", f"C--Users-{ALIAS}"))
    for n in [usuario, *nombres]:
        pares.append((rf"(?i)\b{re.escape(n)}\b", ALIAS))
    return pares


def limpiar(texto: str, pares, cuenta: dict) -> str:
    for tipo, pat in SECRETOS.items():
        texto, n = re.subn(pat, f"[REDACTADO:{tipo}]", texto)
        cuenta[tipo] = cuenta.get(tipo, 0) + n
    for pat, rep in pares:
        texto, n = re.subn(pat, rep, texto)
        cuenta["personal"] = cuenta.get("personal", 0) + n
    return texto


def escanear(exe: str, carpeta: Path) -> list[dict]:
    """Corre trufflehog sobre la carpeta y devuelve sus hallazgos (sin imprimir los valores)."""
    r = subprocess.run([exe, "filesystem", str(carpeta), "--json", "--no-update", "--no-verification"],
                       capture_output=True, text=True, encoding="utf-8", check=True)
    return [json.loads(l) for l in r.stdout.splitlines() if l.strip().startswith("{")]


def borrar_hallazgos(hallazgos: list[dict], cuenta: dict) -> None:
    """Reemplaza en su archivo cada valor que encontró trufflehog por [REDACTADO:trufflehog-<detector>]."""
    for h in hallazgos:
        raw = h.get("Raw") or ""
        f = Path(h["SourceMetadata"]["Data"]["Filesystem"]["file"])
        if len(raw) < 8 or not f.is_file():
            continue
        texto = f.read_text(encoding="utf-8")
        n = texto.count(raw)
        if n:
            f.write_text(texto.replace(raw, f"[REDACTADO:trufflehog-{h['DetectorName']}]"), encoding="utf-8", newline="")
            cuenta["trufflehog"] = cuenta.get("trufflehog", 0) + n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--origen", required=True)
    ap.add_argument("--salida", required=True)
    ap.add_argument("--usuario", required=True, help="usuario de Windows a borrar de las rutas")
    ap.add_argument("--correo", action="append", default=[])
    ap.add_argument("--nombre", action="append", default=[], help="otros nombres a reemplazar por JKUL")
    ap.add_argument("--trufflehog", default="", help="ruta del ejecutable de trufflehog para la segunda revisión")
    args = ap.parse_args()

    origen, salida = Path(args.origen), Path(args.salida)
    limpio = salida / "trajectories"
    if limpio.exists():
        shutil.rmtree(limpio)
    limpio.mkdir(parents=True)
    pares = personales(args.usuario, args.correo, args.nombre)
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
    informe_th = None
    if args.trufflehog:
        # Borrar un valor cambia el texto vecino y trufflehog puede ver otro; se repite hasta que no quede nada.
        pasadas, detectores = [], set()
        for _ in range(5):
            hallazgos = escanear(args.trufflehog, limpio)
            pasadas.append(len(hallazgos))
            if not hallazgos:
                break
            detectores |= {h["DetectorName"] for h in hallazgos}
            borrar_hallazgos(hallazgos, cuenta)
        r = subprocess.run([args.trufflehog, "--version"], capture_output=True, text=True)
        informe_th = {"version": (r.stdout + r.stderr).strip(), "hallazgos_por_pasada": pasadas,
                      "detectores": sorted(detectores)}
        if pasadas[-1]:
            raise SystemExit(f"trufflehog todavía encuentra {pasadas[-1]} hallazgos; no se comprime")
    tgz = salida / "trajectories.tar.gz"
    with tarfile.open(tgz, "w:gz") as t:
        t.add(limpio, arcname="trajectories")
    informe = {"archivos": archivos, "reemplazos": cuenta, "trufflehog": informe_th,
               "tar_gz_mb": round(tgz.stat().st_size / 2**20, 2)}
    (salida / "informe.json").write_text(json.dumps(informe, indent=2), encoding="utf-8")
    print(json.dumps(informe))


if __name__ == "__main__":
    main()
