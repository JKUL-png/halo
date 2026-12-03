"""Verifica las preguntas de evaluación contra el corpus y separa las que no se sostienen.

Uso: python -I verificar_eval.py <articulos.jsonl> <preguntas_eval.jsonl> <carpeta_salida>
Escribe preguntas_verificadas.jsonl y descartadas.jsonl (con el motivo) en la carpeta de salida.
"""
import ast
import json
import operator
import re
import sys
import unicodedata
from collections import Counter
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}


def norm(s):
    s = unicodedata.normalize("NFC", s or "")
    return re.sub(r"\s+", " ", s).strip().lower()


def digits(s):
    return re.sub(r"[^\d]", "", s or "")


def valor_literal(texto):
    """'19%' -> 0.19, '$52.374' -> 52374, '3.500 UVT' -> 3500 (formato colombiano)."""
    t = texto.replace("$", "").replace("UVT", "").strip()
    pct = t.endswith("%")
    t = t.rstrip("%").strip().replace(".", "").replace(",", ".")
    v = Decimal(t)
    return v / 100 if pct else v


def evaluar(expr, variables):
    def ev(n):
        if isinstance(n, ast.Expression):
            return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return Decimal(str(n.value))
        if isinstance(n, ast.Name) and n.id in variables:
            return Decimal(str(variables[n.id]))
        if isinstance(n, ast.BinOp) and type(n.op) in OPS:
            return OPS[type(n.op)](ev(n.left), ev(n.right))
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "round" and len(n.args) == 1:
            return ev(n.args[0]).quantize(Decimal(1), rounding=ROUND_HALF_UP)
        raise ValueError(f"expresión no permitida: {ast.dump(n)[:60]}")

    return ev(ast.parse(expr, mode="eval"))


def motivos_calculo(q, corpus, frag):
    out = []
    frags = [frag]
    for extra in q.get("fragmentos_extra") or []:
        rec = corpus.get(extra.get("fuente_id"))
        f = norm(extra.get("fragmento"))
        if rec is None or not f or f not in norm(rec["texto"]):
            out.append(f"fragmento extra de {extra.get('fuente_id')} no aparece literal en su fuente")
        frags.append(f)
    calc = q.get("calculo") or {}
    variables, literal_de = calc.get("variables") or {}, calc.get("literal_de") or {}
    for nombre, lit in literal_de.items():
        if not any(norm(lit) in f for f in frags):
            out.append(f"la cifra legal {lit!r} no aparece literal en los fragmentos")
        elif valor_literal(lit) != Decimal(str(variables.get(nombre))):
            out.append(f"la cifra legal {lit!r} no vale lo mismo que la variable {nombre}")
    pregunta = q.get("pregunta", "")
    for nombre, valor in variables.items():
        if nombre in literal_de:
            continue
        v = Decimal(str(valor))
        escrito = f"{int(v):,}".replace(",", ".") if v == v.to_integral() else None
        if not escrito or escrito not in pregunta:
            out.append(f"el dato {nombre}={valor} no está escrito en la pregunta")
    try:
        resultado = evaluar(calc.get("formula", ""), variables)
        if resultado != Decimal(digits(q.get("respuesta_normalizada")) or "NaN"):
            out.append(f"la fórmula da {resultado}, no {q.get('respuesta_normalizada')}")
    except Exception as e:  # noqa: BLE001 — cualquier fallo de la fórmula descarta la pregunta
        out.append(f"fórmula inválida: {e}")
    return out


def motivos(q, corpus):
    out = []
    rec = corpus.get(q.get("fuente_id"))
    if rec is None:
        return [f"fuente_id {q.get('fuente_id')!r} no existe en el corpus"]
    frag = norm(q.get("fragmento"))
    if not frag:
        return ["fragmento vacío"]
    fuentes_usadas = [rec] + [corpus.get(e.get("fuente_id")) or {} for e in q.get("fragmentos_extra") or []]
    if any(r.get("uso_publico") != "permitido" for r in fuentes_usadas):
        out.append("usa una fuente que no se puede publicar (uso_publico distinto de 'permitido')")
    if frag not in norm(rec["texto"]):
        out.append("el fragmento no aparece literal en el texto de la fuente")
    tipo = q.get("tipo")
    if tipo == "opcion_multiple":
        ops = q.get("opciones") or {}
        if set(ops) != {"A", "B", "C", "D"}:
            out.append("opción múltiple sin exactamente A-D")
        correcta = ops.get(q.get("respuesta"))
        if not correcta or norm(correcta) not in frag:
            out.append("el texto de la opción correcta no aparece literal en el fragmento")
        otras = [norm(v) for k, v in ops.items() if k != q.get("respuesta")]
        if correcta and norm(correcta) in otras:
            out.append("opción correcta repetida")
    elif tipo == "cifra":
        resp = q.get("respuesta") or ""
        if norm(resp) not in frag:
            out.append("la cifra no aparece literal en el fragmento")
        if not digits(q.get("respuesta_normalizada")):
            out.append("respuesta_normalizada sin dígitos")
    elif tipo == "calculo":
        out += motivos_calculo(q, corpus, frag)
    elif tipo == "articulo":
        if norm(q.get("respuesta")) != norm(str(rec.get("articulo"))):
            out.append("el número de artículo no coincide con el de la fuente")
    else:
        out.append(f"tipo desconocido {tipo!r}")
    # Regla del proyecto: toda cifra tributaria (UVT, tarifas, topes, valores) indica su año.
    # Los códigos de cuenta del PUC no son cifras que cambien con el año.
    respuesta_texto = (q.get("opciones") or {}).get(q.get("respuesta")) or str(q.get("respuesta"))
    cifra_tributaria = tipo != "articulo" and q.get("tema") in {"iva", "retencion", "renta_pn", "uvt"} and (
        tipo == "cifra" or re.search(r"\d|%|UVT|\$", respuesta_texto)
    )
    if cifra_tributaria and not q.get("anio_cifra"):
        out.append("cifra tributaria sin anio_cifra")
    if rec.get("tema") != q.get("tema"):
        out.append(f"tema {q.get('tema')!r} distinto al de la fuente {rec.get('tema')!r}")
    return out


def main():
    corpus_path, preguntas_path, salida = map(Path, sys.argv[1:4])
    corpus = {}
    for line in corpus_path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            r = json.loads(line)
            corpus[r["id"]] = r
    preguntas = [json.loads(l) for l in preguntas_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    vistas, buenas, malas = set(), [], []
    for q in preguntas:
        m = motivos(q, corpus)
        clave = norm(q.get("pregunta"))
        if clave in vistas:
            m.append("pregunta duplicada")
        vistas.add(clave)
        (malas if m else buenas).append({**q, "motivos_descarte": m} if m else q)
    salida.mkdir(parents=True, exist_ok=True)
    for nombre, filas in (("preguntas_verificadas.jsonl", buenas), ("descartadas.jsonl", malas)):
        with open(salida / nombre, "w", encoding="utf-8") as f:
            for q in filas:
                f.write(json.dumps(q, ensure_ascii=False) + "\n")
    print(f"total {len(preguntas)} | verificadas {len(buenas)} | descartadas {len(malas)}")
    print("verificadas por tema:", dict(Counter(q["tema"] for q in buenas)))
    print("verificadas por tipo:", dict(Counter(q["tipo"] for q in buenas)))
    print("motivos de descarte:", dict(Counter(m for q in malas for m in q["motivos_descarte"])))


if __name__ == "__main__":
    main()
