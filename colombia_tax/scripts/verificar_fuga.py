"""Busca fuga de la evaluación hacia los datos de entrenamiento y revisa cada ejemplo.

Uso: python -I verificar_fuga.py <train.jsonl> <preguntas_eval.jsonl> <carpeta_salida>

Para cada ejemplo de entrenamiento calcula su parecido con las 150 preguntas de evaluación:
  - igual: la pregunta normalizada es idéntica, o una contiene a la otra;
  - jaccard de palabras (sin palabras vacías) y jaccard de trigramas de letras;
  - cifras: si el ejemplo contiene todas las cifras de una pregunta de cálculo de la evaluación
    (mismo caso con los mismos números) y además se parece en palabras.
Además revisa: placeholders sin renderizar, roles user/assistant, valores de la UVT mal escritos
y que toda cifra en pesos o UVT tenga un año cerca (regla del proyecto).

Escribe limpios.jsonl, descartados.jsonl (con motivos) y pares_mas_parecidos.txt.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

UMBRAL_PALABRAS = 0.5   # jaccard de palabras de contenido
UMBRAL_TRIGRAMAS = 0.55  # jaccard de trigramas de letras
UVT_OFICIAL = {2024: "47.065", 2025: "49.799", 2026: "52.374"}  # resoluciones DIAN 000187, 000193, 000238
VACIAS = set("""a al ante bajo con contra de del desde durante en entre hacia hasta para por segun sin sobre tras
el la los las lo un una unos unas y o u e ni que se su sus mi mis me te le les es son ser fue
como cual cuales cuanto cuanta cuantos cuantas cuando donde quien quienes este esta estos estas ese esa eso
mas muy ya no si tiene tienen debe deben hay""".split())
PLACEHOLDER = re.compile(r"\$\{|\{(uvt|conv|money|pct)\(|\.raw\)|\.s\}|\.pesos\}|\.unit\}")


def sin_tildes(s):
    s = unicodedata.normalize("NFD", s or "")
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def norm(s):
    s = sin_tildes(s).lower()
    s = re.sub(r"[^\w\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def palabras(s):
    return {w for w in norm(s).split() if w not in VACIAS and len(w) > 1}


def trigramas(s):
    t = norm(s).replace(" ", "_")
    return {t[i:i + 3] for i in range(len(t) - 2)}


def jac(a, b):
    return len(a & b) / len(a | b) if a and b else 0.0


def cifras(s):
    """Números de 4+ dígitos (montos), en formato colombiano, como enteros."""
    return {int(x.replace(".", "")) for x in re.findall(r"\d{1,3}(?:\.\d{3})+|\d{4,}", s or "")}


def texto_eval(q):
    t = q["pregunta"]
    if q.get("opciones"):
        t += " " + " ".join(q["opciones"].values())
    return t


def revisar_ejemplo(r):
    out = []
    msgs = r.get("messages") or []
    if [m.get("role") for m in msgs] != ["user", "assistant"]:
        out.append("roles distintos de user/assistant")
    for m in msgs:
        if not (m.get("content") or "").strip():
            out.append("mensaje vacío")
        if PLACEHOLDER.search(m.get("content") or ""):
            out.append("placeholder sin renderizar")
    resp = msgs[-1]["content"] if msgs else ""
    # UVT de un año escrita con otro valor: "UVT 2025 ... $52.374" en la misma frase
    for frase in re.split(r"(?<=[.;:\n])\s", resp):
        for anio, valor in UVT_OFICIAL.items():
            if re.search(rf"UVT[^.\n]{{0,40}}{anio}|{anio}[^.\n]{{0,40}}UVT", frase):
                otros = [v for a, v in UVT_OFICIAL.items() if a != anio and f"${v}" in frase and f"${valor}" not in frase]
                if otros and not any(str(a) in frase for a in UVT_OFICIAL if a != anio):
                    out.append(f"UVT {anio} escrita con otro valor ({otros[0]})")
    # regla del proyecto: toda respuesta con cifras en pesos o UVT dice el año
    if re.search(r"\$\s?\d|\d\s?UVT", resp) and not re.search(r"\b20[12]\d\b", resp):
        out.append("cifras sin año")
    return out


def main():
    train_path, eval_path, salida = map(Path, sys.argv[1:4])
    train = [json.loads(l) for l in train_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    evals = [json.loads(l) for l in eval_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    ev = [(q["id"], norm(q["pregunta"]), palabras(texto_eval(q)), trigramas(q["pregunta"]), q) for q in evals]
    limpios, descartados, pares = [], [], []
    vistas = {}
    for i, r in enumerate(train):
        motivos = revisar_ejemplo(r)
        preg = r["messages"][0]["content"] if r.get("messages") else ""
        todo = " ".join(m.get("content", "") for m in r.get("messages") or [])
        np_, pw, pt, cf = norm(preg), palabras(preg), trigramas(preg), cifras(todo)
        mejor = (0.0, 0.0, None)
        for qid, qn, qw, qt, q in ev:
            jw, jt = jac(pw, qw), jac(pt, qt)
            if np_ == qn or (len(qn) > 30 and qn in norm(todo)):
                motivos.append(f"copia exacta de {qid}")
            elif jw >= UMBRAL_PALABRAS or jt >= UMBRAL_TRIGRAMAS:
                motivos.append(f"casi igual a {qid} (palabras {jw:.2f}, trigramas {jt:.2f})")
            if q["tipo"] == "calculo":
                cq = cifras(q["pregunta"])
                if cq and cq <= cf and jw >= 0.25:
                    motivos.append(f"mismo cálculo que {qid} (cifras {sorted(cq)})")
            if max(jw, jt) > max(mejor[0], mejor[1]):
                mejor = (jw, jt, qid)
        pares.append((max(mejor[0], mejor[1]), i, mejor[2], preg))
        if np_ in vistas:
            motivos.append(f"pregunta repetida dentro del entrenamiento (fila {vistas[np_]})")
        vistas.setdefault(np_, i)
        (descartados if motivos else limpios).append({**r, "fila": i, "motivos": motivos} if motivos else r)
    salida.mkdir(parents=True, exist_ok=True)
    for nombre, filas in (("limpios.jsonl", limpios), ("descartados.jsonl", descartados)):
        with open(salida / nombre, "w", encoding="utf-8", newline="\n") as f:
            for r in filas:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    pares.sort(reverse=True)
    q_por_id = {q["id"]: q["pregunta"] for q in evals}
    with open(salida / "pares_mas_parecidos.txt", "w", encoding="utf-8", newline="\n") as f:
        for s, i, qid, preg in pares[:40]:
            f.write(f"{s:.2f}  fila {i}  vs {qid}\n  TRAIN: {preg[:200]}\n  EVAL:  {q_por_id.get(qid, '')[:200]}\n\n")
    print(f"total {len(train)} | limpios {len(limpios)} | descartados {len(descartados)}")
    for r in descartados:
        print(f"  fila {r['fila']}: {'; '.join(r['motivos'])}")


if __name__ == "__main__":
    main()
