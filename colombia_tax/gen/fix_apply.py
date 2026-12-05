#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aplica correcciones a TODOS los lotes de una sola vez.

Uso:
    # una correccion directa
    python3 gen/fix_apply.py --replace "texto viejo=>texto nuevo"

    # varias, desde un archivo JSON: [{"old": "...", "new": "..."}, ...]
    python3 gen/fix_apply.py --file correcciones.json

    # solo mostrar donde aparece, sin cambiar nada
    python3 gen/fix_apply.py --find "texto a buscar"

Despues de aplicar, reconstruye y audita automaticamente.
"""
import glob
import json
import os
import subprocess
import sys

GEN = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(GEN)


def lotes():
    return sorted(glob.glob(os.path.join(GEN, "b*.py")))


def buscar(texto):
    hits = []
    for fn in lotes():
        with open(fn, encoding="utf-8") as f:
            for n, line in enumerate(f, 1):
                if texto in line:
                    hits.append((os.path.basename(fn), n, line.strip()[:160]))
    return hits


def aplicar(pares, dry=False):
    total = 0
    for old, new in pares:
        n_archivos = 0
        n_ocurrencias = 0
        for fn in lotes():
            with open(fn, encoding="utf-8") as f:
                s = f.read()
            c = s.count(old)
            if c:
                n_archivos += 1
                n_ocurrencias += c
                if not dry:
                    with open(fn, "w", encoding="utf-8") as f:
                        f.write(s.replace(old, new))
        estado = "encontrado" if dry else "aplicado"
        print(f"[{estado}] {n_ocurrencias:>2} vez/veces en {n_archivos} archivo(s): {old[:60]!r}")
        if n_ocurrencias == 0:
            print("   AVISO: no se encontro ese texto. Revise tildes, comillas y saltos de linea.")
        total += n_ocurrencias
    return total


def rebuild():
    print("\n--- reconstruyendo ---")
    r = subprocess.run([sys.executable, os.path.join(GEN, "build_all.py")], cwd=ROOT)
    print("\n--- auditando ---")
    subprocess.run([sys.executable, os.path.join(GEN, "audit.py")], cwd=ROOT)
    return r.returncode


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 1

    if args[0] == "--find":
        hits = buscar(args[1])
        for fn, n, line in hits:
            print(f"{fn}:{n}: {line}")
        print(f"\n{len(hits)} coincidencia(s)")
        return 0

    pares = []
    dry = "--dry" in args
    if "--file" in args:
        path = args[args.index("--file") + 1]
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        pares = [(d["old"], d["new"]) for d in data]
    for i, a in enumerate(args):
        if a == "--replace":
            old, _, new = args[i + 1].partition("=>")
            pares.append((old, new))

    if not pares:
        print("No hay correcciones que aplicar.")
        return 1

    n = aplicar(pares, dry=dry)
    if dry:
        print(f"\n{dry and 'Simulacion'}: {n} ocurrencia(s). Nada se escribio.")
        return 0
    if n == 0:
        print("\nNinguna correccion se aplico: no se reconstruye.")
        return 1
    return rebuild()


if __name__ == "__main__":
    sys.exit(main())
