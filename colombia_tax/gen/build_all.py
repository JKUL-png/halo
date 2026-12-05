# -*- coding: utf-8 -*-
"""Ensambla, valida y escribe los lotes.

Uso:
    python3 gen/build_all.py            # valida y escribe
    python3 gen/build_all.py --dry      # solo valida, no escribe
"""
import importlib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import common  # noqa: E402
from common import validate, money, SRC  # noqa: E402

ROOT = common.ROOT
LOTES = os.path.join(ROOT, "lotes")

BATCHES = [
    "b01_iva_hecho",
    "b02_iva_base",
    "b03_iva_tarifas",
    "b04_iva_retencion",
    "b05_retencion_agentes",
    "b06_retencion_tarifas",
    "b07_renta_pn_1",
    "b08_renta_pn_2",
    "b09_uvt",
    "b10_import_export",
    "b11_depende",
    "b12_renta_exenciones",
    "b13_renta_cedulas",
    "b14_retencion_tarifas",
    "b15_retencion_agentes",
    "b16_retencion_calculos",
    "b17_renta_casos",
    "b18_iva_casos",
    "b19_uvt_anios",
    "b20_limites",
]


def main():
    dry = "--dry" in sys.argv
    todos = []
    for name in BATCHES:
        mod = importlib.import_module(name)
        rows = mod.EXAMPLES
        print(f"{name:<24} {len(rows):>3} ejemplos")
        todos.extend((name, r) for r in rows)

    # copia profunda para no mutar los modulos
    rows = [json.loads(json.dumps(r)) for _, r in todos]
    errores, avisos = validate(rows)

    print()
    if errores:
        print(f"ERRORES ({len(errores)}):")
        for e in errores:
            print("  -", e)
    if avisos:
        print(f"AVISOS ({len(avisos)}):")
        for a in avisos:
            print("  -", a)
    if not errores:
        print(f"OK: {len(rows)} ejemplos validos")

    if dry or errores:
        return 1 if errores else 0

    os.makedirs(LOTES, exist_ok=True)
    # un archivo por lote
    for name in BATCHES:
        mod = importlib.import_module(name)
        out = os.path.join(LOTES, name.replace("_", "-") + ".jsonl")
        with open(out, "w", encoding="utf-8") as f:
            for r in mod.EXAMPLES:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")

    # archivo combinado (piloto + lotes)
    pilot = os.path.join(ROOT, "train_raw.jsonl")
    combinado = []
    if os.path.exists(pilot):
        with open(pilot, encoding="utf-8") as f:
            combinado = [json.loads(l) for l in f if l.strip()]
    for r in rows:
        combinado.append(r)
    with open(os.path.join(ROOT, "train_all.jsonl"), "w", encoding="utf-8") as f:
        for r in combinado:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"escrito: {len(rows)} en {LOTES}")
    print(f"combinado con piloto: {len(combinado)} en train_all.jsonl")
    return 0


if __name__ == "__main__":
    sys.exit(main())
