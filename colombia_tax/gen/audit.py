# -*- coding: utf-8 -*-
"""Auditoria independiente del dataset: recalcula la aritmetica y cruza citas."""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import SRC, UVT, money, r868  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "train_all.jsonl")


def num(s):
    return int(s.replace(".", "").replace(",", ""))


# --- 1. aritmetica explicita: "A × B = C", "A * B", "A ÷ B = C" -----------
PAT_MUL = re.compile(
    r"\$?\s*(\d{1,3}(?:\.\d{3})+|\d{3,})\s*[×x]\s*"
    r"(\d{1,3}(?:\.\d{3})+|\d{1,3}(?:,\d+)?|\d+)\s*"
    r"(?:=\s*\$?\s*(\d{1,3}(?:\.\d{3})+|\d{3,}))?"
)
PAT_PCT = re.compile(
    r"\$?\s*(\d{1,3}(?:\.\d{3})+|\d{3,})\s*[×x]\s*"
    r"(\d{1,2}(?:,\d+)?)\s*%\s*=\s*\$?\s*(\d{1,3}(?:\.\d{3})+|\d{3,})"
)
PAT_DIV = re.compile(
    r"\$?\s*(\d{1,3}(?:\.\d{3})+|\d{3,})\s*[÷/]\s*(\d{1,3}(?:\.\d{3})+|\d{1,3})\s*=\s*\$?\s*(\d{1,3}(?:\.\d{3})+|\d{3,})"
)


def check_mul(a, b, c, tol=1):
    """a * b debe dar c (b puede ser porcentaje)."""
    return abs(a * b - c) <= tol


def main():
    rows = [json.loads(l) for l in open(PATH, encoding="utf-8") if l.strip()]
    print(f"filas: {len(rows)}")

    errores = []
    arit = 0

    # --- 0. placeholders sin renderizar -----------------------------------
    print("\n--- placeholders sin renderizar ---")
    RESTOS = (
        "${", "{uvt(", "{conv(", "{money(", "{pct(", "{f(",
        ".raw)", ".s}", ".pesos}", ".unit}", "{n}", "{year}",
    )
    ph = 0
    for n, r in enumerate(rows, 1):
        for msg in r["messages"]:
            for resto in RESTOS:
                if resto in msg["content"]:
                    ph += 1
                    errores.append(f"fila {n}: placeholder {resto!r} sin renderizar")
                    break
    if ph:
        print(f"respuestas con placeholders: {ph}  <-- FALLA")
        for e in [x for x in errores if "placeholder" in x][:20]:
            print("  -", e)
    else:
        print("respuestas con placeholders: 0  OK")

    for n, r in enumerate(rows, 1):
        a = r["messages"][1]["content"]

        # multiplicaciones con porcentaje explicito
        for m in PAT_PCT.finditer(a):
            base, pctv, res = num(m.group(1)), float(m.group(2).replace(",", ".")), num(m.group(3))
            esperado = base * pctv / 100.0
            arit += 1
            if abs(esperado - res) > 1:
                errores.append(f"fila {n}: {m.group(0)} -> esperado {money(esperado)}")

        # multiplicaciones UVT: "3.500 × $52.374 = 183.309.000"
        for m in PAT_MUL.finditer(a):
            a1, b1 = num(m.group(1)), num(m.group(2))
            c1 = num(m.group(3)) if m.group(3) else None
            if c1 is None:
                continue
            # descartar si el segundo factor parece un ano
            if b1 in (2024, 2025, 2026):
                continue
            arit += 1
            if not check_mul(a1, b1, c1, tol=max(1, c1 * 0.0002)):
                errores.append(f"fila {n}: {m.group(0)} -> {money(a1 * b1)}")

        # divisiones
        for m in PAT_DIV.finditer(a):
            x, y, z = num(m.group(1)), num(m.group(2)), num(m.group(3))
            arit += 1
            if abs(x / y - z) > 1:
                errores.append(f"fila {n}: {m.group(0)} -> {money(x / y)}")

    print(f"operaciones verificadas: {arit}")
    arit_errores = [e for e in errores if "placeholder" not in e]
    if arit_errores:
        print(f"\nERRORES ARITMETICOS ({len(arit_errores)}):")
        for e in arit_errores[:40]:
            print("  -", e)
    else:
        print("aritmetica: OK")

    # --- 2. conversiones UVT: "N UVT × $X = Y" y "N UVT" con resultado ------
    print("\n--- conversiones UVT ---")
    conv_ok = conv_bad = 0
    for n, r in enumerate(rows, 1):
        a = r["messages"][1]["content"]
        for m in re.finditer(r"(\d{1,3}(?:\.\d{3})*|\d+)\s*(?:UVT de \d{4}\s*)?[×x]\s*\$(47\.065|49\.799|52\.374)\s*=\s*\$?\s*(\d{1,3}(?:\.\d{3})+|\d{3,})", a):
            nuvt, unit, res = num(m.group(1)), num(m.group(2)), num(m.group(3))
            raw = nuvt * unit
            conv_ok += 1
            if abs(raw - res) > 0.5:
                conv_bad += 1
                print(f"  fila {n}: {m.group(0)} -> crudo {money(raw)}")
    print(f"conversiones UVT verificadas: {conv_ok}, con error: {conv_bad}")

    # --- 3. redondeo del art. 868 declarado en el texto --------------------
    print("\n--- coherencia del redondeo (art. 868) ---")
    mal = 0
    for n, r in enumerate(rows, 1):
        a = r["messages"][1]["content"]
        # buscar "crudo -> aproximado" en negrita
        for m in re.finditer(r"=\s*\$?(\d{1,3}(?:\.\d{3})+)\s*→[^\n]{0,40}?\$(\d{1,3}(?:\.\d{3})+)", a):
            crudo, aprox = num(m.group(1)), num(m.group(2))
            if abs(r868(crudo) - aprox) > 0:
                mal += 1
                print(f"  fila {n}: {money(crudo)} -> declarado {money(aprox)}, art.868 = {money(r868(crudo))}")
    print(f"incoherencias de redondeo: {mal}")

    # --- 4. citas: todo 'art. N' debe existir en la fuente -----------------
    print("\n--- citas de articulos ---")
    existentes = {r_["articulo"] for r_ in SRC.values() if r_["id"].startswith("ET-")}
    faltantes = {}
    for n, r in enumerate(rows, 1):
        a = r["messages"][1]["content"]
        for m in re.finditer(r"arts?\.\s*(\d+(?:-\d+)?)", a):
            for tok in re.findall(r"\d+(?:-\d+)?", m.group(1)):
                if tok not in existentes:
                    faltantes.setdefault(tok, []).append(n)
    if faltantes:
        for tok, filas in sorted(faltantes.items()):
            print(f"  art. {tok}: citado en filas {filas[:6]}{'...' if len(filas) > 6 else ''} — NO esta en la fuente")
    else:
        print("todas las citas existen en la fuente")

    # --- 5. distribucion y duplicados -------------------------------------
    print("\n--- distribucion ---")
    import collections
    temas = collections.Counter()
    for r in rows:
        t = r["source_article"]
        if "UVT" in t or "Resoluciones" in t:
            temas["uvt"] += 1
        elif t.startswith("ET art"):
            # clasificar por articulo
            temas["et"] += 1
        else:
            temas["otro"] += 1
    print(dict(temas))

    preguntas = [r["messages"][0]["content"].lower().strip() for r in rows]
    dup = [p for p, c in collections.Counter(preguntas).items() if c > 1]
    print(f"preguntas duplicadas exactas: {len(dup)}")

    # similitud aproximada entre preguntas (Jaccard de palabras)
    def toks(s):
        return set(re.findall(r"\w{4,}", s))

    parecidas = []
    for i in range(len(preguntas)):
        for j in range(i + 1, len(preguntas)):
            A, B = toks(preguntas[i]), toks(preguntas[j])
            if not A or not B:
                continue
            jac = len(A & B) / len(A | B)
            if jac > 0.72:
                parecidas.append((round(jac, 2), i + 1, j + 1))
    parecidas.sort(reverse=True)
    print(f"pares de preguntas muy parecidas (>0.72): {len(parecidas)}")
    for jac, i, j in parecidas[:10]:
        print(f"   {jac} | {i}: {preguntas[i-1][:60]} || {j}: {preguntas[j-1][:60]}")

    # --- 6. longitudes -----------------------------------------------------
    lens = [len(r["messages"][1]["content"]) for r in rows]
    chars = sum(len(r["messages"][0]["content"]) + len(r["messages"][1]["content"]) for r in rows)
    print(f"\nrespuestas: min {min(lens)}, max {max(lens)}, promedio {sum(lens)//len(lens)} chars")
    print(f"tokens aprox totales (chars/4): {chars//4}")

    # --- 7. toda respuesta cierra con la nota -----------------------------
    sin_nota = [n for n, r in enumerate(rows, 1) if "contador" not in r["messages"][1]["content"]]
    print(f"respuestas sin nota de contador: {len(sin_nota)} {sin_nota[:10]}")

    # --- 8. veredicto ------------------------------------------------------
    total = len(errores)
    print()
    if total:
        print(f"VEREDICTO: FALLA ({total} error(es))")
        return 1
    print("VEREDICTO: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
