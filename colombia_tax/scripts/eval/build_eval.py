# -*- coding: utf-8 -*-
"""Construye colombia_tax/eval/preguntas_eval.jsonl a partir de spec_preguntas.py y del corpus.

Uso (desde cualquier carpeta):
    python -I colombia_tax/scripts/eval/build_eval.py

Escribe eval/preguntas_eval.jsonl (publico: solo impuestos) y, si existe eval_privado/spec_privado.py,
el archivo privado que ese modulo declare (uso interno; no se publica).

Los fragmentos se extraen del campo `texto` del corpus por offsets (nunca se escriben a mano).
La posicion de la opcion correcta se baraja con una semilla fija (reproducible).
"""
import ast
import json
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import spec_preguntas as S  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))  # .../colombia_tax
CORPUS = os.path.join(ROOT, "fuentes", "articulos_publicable.jsonl")
OUTDIR = os.path.join(ROOT, "eval")
OUT = os.path.join(OUTDIR, "preguntas_eval.jsonl")
LOG = os.path.join(OUTDIR, "build_log.txt")
PRIV_DIR = os.path.join(ROOT, "eval_privado")
PUBLIC_TEMAS = ("iva", "retencion", "renta_pn", "uvt")

MAXLEN = 400
SHORT = 150
SEED = 20261202

BOUND = re.compile(r"\n+|(?<=[A-Za-záéíóúñÁÉÍÓÚÑ0-9\)]{2}\.)[ \t]+(?=[A-ZÁÉÍÓÚÑ¿\"“(])")


def pieces(text):
    """Lista de (inicio, fin) de 'oraciones/lineas' sobre el texto original."""
    out, pos = [], 0
    for m in BOUND.finditer(text):
        if m.start() > pos:
            out.append((pos, m.start()))
        pos = m.end()
    if pos < len(text):
        out.append((pos, len(text)))
    return [(s, e) for s, e in out if text[s:e].strip()]


def frag(text, key, expand=True, start_key=None):
    idx = text.find(key)
    if idx < 0:
        raise ValueError("key no encontrada: %r" % key)
    ps = pieces(text)
    i = next(n for n, (s, e) in enumerate(ps) if s <= idx < e)
    s, e = ps[i]
    if start_key:
        sidx = text.rfind(start_key, 0, idx)
        if sidx < 0:
            raise ValueError("start_key no encontrada: %r" % start_key)
        s = min(s, sidx)
        if e - s > MAXLEN:
            raise ValueError("fragmento con start_key > %d" % MAXLEN)
        return text[s:e].strip()
    if e - s > MAXLEN:
        s2 = max(s, idx - 150)
        if s2 > s:
            sp = text.find(" ", s2)
            s2 = sp + 1 if sp != -1 else s2
        e2 = min(e, s2 + MAXLEN)
        if e2 < e:
            sp = text.rfind(" ", s2, e2)
            e2 = sp if sp > idx + len(key) else e2
        if e2 < idx + len(key):
            raise ValueError("ventana no cubre key")
        return text[s2:e2].strip()
    n = 0
    while expand and (e - s) < SHORT and i + 1 < len(ps) and n < 2:
        if ps[i + 1][1] - s > MAXLEN:
            break
        i += 1
        e = ps[i][1]
        n += 1
    return text[s:e].strip()


def load_corpus():
    rec = {}
    with open(CORPUS, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                r = json.loads(line)
                rec[r["id"]] = r
    return rec


def mc(rng, correct, distractors):
    letters = ["A", "B", "C", "D"]
    items = [correct] + list(distractors)
    order = list(range(4))
    rng.shuffle(order)
    opts = {letters[p]: items[order[p]] for p in range(4)}
    ans = letters[order.index(0)]
    return opts, ans


def balancear_letras(preguntas, seed):
    """Reparte la letra correcta de forma pareja (A, B, C y D casi igual de veces) con semilla fija.

    El azar puro dejo 16 de 40 respuestas en la A; un modelo que prefiera la A ganaria puntos sin saber.
    Solo cambia el orden de las opciones: la opcion correcta y los distractores son los mismos textos.
    """
    letters = ["A", "B", "C", "D"]
    mcq = [q for q in preguntas if q["tipo"] == "opcion_multiple"]
    destino = [letters[i % 4] for i in range(len(mcq))]
    random.Random(seed).shuffle(destino)
    for q, letra in zip(mcq, destino):
        ops = q["opciones"]
        correcta = ops[q["respuesta"]]
        otras = [ops[l] for l in letters if l != q["respuesta"]]
        nuevas = {}
        for l in letters:
            nuevas[l] = correcta if l == letra else otras.pop(0)
        q["opciones"], q["respuesta"], q["respuesta_normalizada"] = nuevas, letra, letra


def span(text, ini, fin):
    """Fragmento contiguo texto[ini : fin+len(fin)] (offsets sobre el texto original del corpus)."""
    i = text.find(ini)
    if i < 0:
        raise ValueError("ini no encontrada: %r" % ini)
    j = text.find(fin, i)
    if j < 0:
        raise ValueError("fin no encontrada: %r" % fin)
    out = text[i:j + len(fin)]
    if len(out) > MAXLEN:
        raise ValueError("fragmento de calculo > %d (%d)" % (MAXLEN, len(out)))
    return out


def safe_eval(formula, variables):
    """Evalua con Decimal una formula aritmetica (numeros, nombres, + - * /, parentesis, round)."""
    from decimal import Decimal
    env = {k: Decimal(repr(v)) for k, v in variables.items()}

    def ev(n):
        if isinstance(n, ast.Expression):
            return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool):
            return Decimal(repr(n.value))
        if isinstance(n, ast.Name) and n.id in env:
            return env[n.id]
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.USub, ast.UAdd)):
            v = ev(n.operand)
            return -v if isinstance(n.op, ast.USub) else v
        if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
            l, r = ev(n.left), ev(n.right)
            return {ast.Add: l + r, ast.Sub: l - r, ast.Mult: l * r}.get(type(n.op)) if not isinstance(n.op, ast.Div) else l / r
        if (isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "round"
                and len(n.args) == 1 and not n.keywords):
            from decimal import ROUND_HALF_UP
            return ev(n.args[0]).quantize(Decimal(1), rounding=ROUND_HALF_UP)
        raise ValueError("expresion no permitida: %s" % ast.dump(n))

    return ev(ast.parse(formula, mode="eval"))


def cop(n):
    return "$" + format(int(n), ",").replace(",", ".")


def base(rec, qid, tema, tipo, pregunta, opciones, resp, norm, fr, yr, nota):
    return {
        "id": qid, "tema": tema, "tipo": tipo, "pregunta": pregunta, "opciones": opciones,
        "respuesta": resp, "respuesta_normalizada": norm,
        "fuente_id": rec["id"], "articulo": rec["articulo"], "fuente": rec["fuente"],
        "url": rec["url"], "fecha_consulta": rec["fecha_consulta"],
        "fragmento": fr, "anio_cifra": yr, "nota_anio": nota,
    }


def main():
    rec = load_corpus()
    rng = random.Random(SEED)
    log, items = [], []

    def add(r, tema, tipo, preg, opc, resp, norm, fr, yr, nota):
        items.append((tema, base(r, None, tema, tipo, preg, opc, resp, norm, fr, yr, nota)))

    # ---- impuestos
    for (tipo, fid, key, preg, ans, norm, yr, nota) in S.TAX:
        r = rec[fid]
        try:
            fr = frag(r["texto"], key)
        except ValueError as ex:
            log.append("DROP %s %r: %s" % (fid, key, ex))
            continue
        if yr is not None and "20" in str(yr) and str(yr) not in preg and yr == 2026 and tipo == "cifra":
            preg = preg + " (según el texto vigente en 2026)"
        if tipo == "cifra":
            add(r, r["tema"], tipo, preg, None, ans, norm, fr, yr, nota)
        elif tipo == "articulo":
            add(r, r["tema"], tipo, preg, None, ans, ans, fr, yr, nota)
        else:
            opts, letter = mc(rng, ans[0], ans[1:])
            add(r, r["tema"], tipo, preg, opts, letter, letter, fr, yr, nota)

    # ---- items privados (solo si existe la carpeta eval_privado/; nunca van al archivo publico)
    priv_items = []
    priv_log, priv_out = [], None
    if os.path.exists(os.path.join(PRIV_DIR, "spec_privado.py")):
        sys.path.insert(0, PRIV_DIR)
        import spec_privado as P  # noqa: E402
        priv_items = P.construir(rec, rng, frag, mc, base, priv_log)
        priv_out = os.path.join(PRIV_DIR, P.SALIDA)

    # ---- calculo (ids a partir de EVAL-151; los demas no se renumeran)
    calc_items = []
    for c in S.CALCULO:
        r = rec[c["fuente_id"]]
        try:
            fr = span(r["texto"], c["ini"], c["fin"])
            extras = []
            for (fid, ini, fin) in c["extras"]:
                e = rec[fid]
                extras.append({"fuente_id": fid, "url": e["url"], "fragmento": span(e["texto"], ini, fin)})
        except ValueError as ex:
            log.append("DROP calculo %s: %s" % (c["fuente_id"], ex))
            continue
        val = safe_eval(c["formula"], c["variables"])
        if val != val.to_integral_value():
            log.append("DROP calculo %s: resultado no entero %s" % (c["fuente_id"], val))
            continue
        norm = str(int(val))
        q = base(r, None, r["tema"], "calculo", c["pregunta"], None, cop(val), norm, fr, c["anio"], c["nota"])
        q["fragmentos_extra"] = extras
        q["calculo"] = {"formula": c["formula"], "variables": c["variables"], "literal_de": c["literal_de"]}
        calc_items.append(q)

    # ---- preguntas nuevas (ids EVAL-172 en adelante; generador aleatorio propio para no alterar las anteriores)
    rng2 = random.Random(SEED + 1)
    nuevas = []
    for d in S.NUEVAS:
        r = rec[d["fid"]]
        try:
            fr = span(r["texto"], d["ini"], d["fin"])
        except ValueError as ex:
            log.append("DROP nueva %s: %s" % (d["fid"], ex))
            continue
        if d["tipo"] == "opcion_multiple":
            opts, letter = mc(rng2, d["resp"][0], d["resp"][1:])
            q = base(r, None, r["tema"], d["tipo"], d["pregunta"], opts, letter, letter, fr, d["anio"], d["nota"])
        else:
            q = base(r, None, r["tema"], d["tipo"], d["pregunta"], None, d["resp"], d["norm"], fr, d["anio"], d["nota"])
        nuevas.append(q)
    for c in S.CALCULO_NUEVOS:
        r = rec[c["fuente_id"]]
        try:
            fr = span(r["texto"], c["ini"], c["fin"])
            extras = []
            for (fid, ini, fin) in c["extras"]:
                e = rec[fid]
                extras.append({"fuente_id": fid, "url": e["url"], "fragmento": span(e["texto"], ini, fin)})
        except ValueError as ex:
            log.append("DROP calculo nuevo %s: %s" % (c["fuente_id"], ex))
            continue
        val = safe_eval(c["formula"], c["variables"])
        if val != val.to_integral_value():
            log.append("DROP calculo nuevo %s: resultado no entero %s" % (c["fuente_id"], val))
            continue
        q = base(r, None, r["tema"], "calculo", c["pregunta"], None, cop(val), str(int(val)), fr, c["anio"], c["nota"])
        q["fragmentos_extra"] = extras
        q["calculo"] = {"formula": c["formula"], "variables": c["variables"], "literal_de": c["literal_de"]}
        nuevas.append(q)

    # ---- orden final y ids (los ids de las preguntas anteriores no cambian)
    order = {"iva": 0, "retencion": 1, "renta_pn": 2, "uvt": 3}
    items.sort(key=lambda t: order[t[0]])  # estable: respeta el orden de autoria dentro de cada tema
    assert all(t in PUBLIC_TEMAS for t, _ in items)
    assert all(q["tema"] in PUBLIC_TEMAS for q in calc_items + nuevas)
    os.makedirs(OUTDIR, exist_ok=True)

    def dump(path, rows):
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            for q in rows:
                f.write(json.dumps(q, ensure_ascii=False) + "\n")

    for n, (_, q) in enumerate(items, 1):
        q["id"] = "EVAL-%03d" % n
    for n, q in enumerate(calc_items, 151):
        q["id"] = "EVAL-%03d" % n
    for n, q in enumerate(nuevas, 172):
        q["id"] = "EVAL-%03d" % n
    publicas = [q for _, q in items] + calc_items + nuevas
    balancear_letras(publicas, SEED + 2)
    dump(OUT, publicas)
    if priv_out:
        for n, q in enumerate(priv_items, len(items) + 1):  # ids historicos (EVAL-101 en adelante)
            q["id"] = "EVAL-%03d" % n
        dump(priv_out, priv_items)
        with open(os.path.join(PRIV_DIR, "build_log_privado.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(priv_log) + ("\n" if priv_log else ""))
    with open(LOG, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(log) + ("\n" if log else ""))
    print("preguntas publicas escritas:", len(items) + len(calc_items) + len(nuevas), "| privadas:", len(priv_items),
          "| descartadas en build:", len(log) + len(priv_log))
    for l in log + priv_log:
        print(" ", l)


if __name__ == "__main__":
    main()
