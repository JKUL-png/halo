# -*- coding: utf-8 -*-
"""Validador independiente de preguntas_eval.jsonl contra el corpus.

Uso: python -I colombia_tax/scripts/eval/validate_eval.py [--drop]
Con --drop reescribe el archivo sin las preguntas que fallan (y renumera los ids).
"""
import ast
import collections
import json
from decimal import Decimal, ROUND_HALF_UP
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CORPUS = os.path.join(ROOT, "fuentes", "articulos_publicable.jsonl")
EVAL = os.path.join(ROOT, "eval", "preguntas_eval.jsonl")

TEMAS = ("iva", "retencion", "renta_pn", "uvt")
FIELDS = ["id", "tema", "tipo", "pregunta", "opciones", "respuesta", "respuesta_normalizada", "fuente_id",
          "articulo", "fuente", "url", "fecha_consulta", "fragmento", "anio_cifra", "nota_anio"]


CALC_FIELDS = FIELDS + ["fragmentos_extra", "calculo"]


def safe_eval(formula, variables):
    """Evalua con Decimal; solo numeros, nombres de variables, + - * /, parentesis y round()."""
    env = {}
    for k, v in variables.items():
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            raise ValueError("variable no numerica: %s" % k)
        env[k] = Decimal(repr(v))

    def ev(n):
        if isinstance(n, ast.Expression):
            return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool):
            return Decimal(repr(n.value))
        if isinstance(n, ast.Name) and n.id in env:
            return env[n.id]
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.USub, ast.UAdd)):
            return -ev(n.operand) if isinstance(n.op, ast.USub) else ev(n.operand)
        if isinstance(n, ast.BinOp):
            l, r = ev(n.left), ev(n.right)
            if isinstance(n.op, ast.Add):
                return l + r
            if isinstance(n.op, ast.Sub):
                return l - r
            if isinstance(n.op, ast.Mult):
                return l * r
            if isinstance(n.op, ast.Div):
                return l / r
        if (isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "round"
                and len(n.args) == 1 and not n.keywords):
            return ev(n.args[0]).quantize(Decimal(1), rounding=ROUND_HALF_UP)
        raise ValueError("expresion no permitida: %s" % type(n).__name__)

    return ev(ast.parse(formula, mode="eval"))


def fmt_cop(d):
    if d != d.to_integral_value():
        raise ValueError("resultado no entero")
    return "$" + format(int(d), ",").replace(",", ".")


def lit_value(lit):
    """Valor numerico de un literal legal: '19%' -> 0.19, '$52.374' -> 52374, '3.500 UVT' -> 3500."""
    s = lit.strip()
    pct = s.endswith("%")
    s = s.replace("$", "").replace("%", "").replace("UVT", "").strip()
    if re.fullmatch(r"\d{1,3}(\.\d{3})+", s):
        d = Decimal(s.replace(".", ""))
    elif re.fullmatch(r"\d+([.,]\d+)?", s):
        d = Decimal(s.replace(",", "."))
    else:
        raise ValueError("literal no parseable: %r" % lit)
    return d / 100 if pct else d


def in_text_num(n, text):
    """El monto n aparece escrito en formato colombiano (miles con punto) en el texto."""
    s = format(int(n), ",").replace(",", ".")
    return re.search(r"(?<![\d.,])" + re.escape(s) + r"(?!\d)(?!\.\d)", text) is not None


def lit_in(lit, frag):
    return re.search(r"(?<![\d.,])" + re.escape(lit) + r"(?![\d])", frag) is not None


def norm(s):
    return re.sub(r"\s+", " ", s).strip().lower()


def digits_norm(ans):
    s = ans.replace("$", "").replace("%", "").replace("UVT", "").strip()
    if re.fullmatch(r"\d{1,3}(\.\d{3})+(\.\d{2})?", s):
        s = s.replace(".", "")
        if re.fullmatch(r"\d+", s) and ans.endswith(".00"):
            s = s[:-2]
    return s.lstrip("0") or "0"


def check_calculo(q, rec, fail):
    if q["opciones"] is not None:
        fail(q, "calculo con opciones")
    c = q.get("calculo")
    ex = q.get("fragmentos_extra")
    if not isinstance(c, dict) or list(c.keys()) != ["formula", "variables", "literal_de"]:
        fail(q, "calculo mal formado"); return
    if not isinstance(ex, list):
        fail(q, "fragmentos_extra no es lista"); return
    frags = [q["fragmento"]]
    for e in ex:
        if not isinstance(e, dict) or list(e.keys()) != ["fuente_id", "url", "fragmento"]:
            fail(q, "fragmento_extra mal formado"); return
        er = rec.get(e["fuente_id"])
        if not er:
            fail(q, "extra: fuente_id inexistente"); return
        if er["url"] != e["url"]:
            fail(q, "extra: url != corpus")
        if e["fragmento"] not in er["texto"]:
            fail(q, "extra: fragmento no es subcadena exacta")
        if not (1 <= len(e["fragmento"]) <= 430):
            fail(q, "extra: longitud %d" % len(e["fragmento"]))
        frags.append(e["fragmento"])
    if len(ex) > 1:
        fail(q, "mas de 1 fragmento extra")
    var, lit = c["variables"], c["literal_de"]
    if not isinstance(var, dict) or not isinstance(lit, dict) or not var:
        fail(q, "variables/literal_de mal formados"); return
    for k, l in lit.items():
        if k not in var:
            fail(q, "literal_de: variable %s inexistente" % k); continue
        if not any(lit_in(l, f) for f in frags):
            fail(q, "literal_de[%s]=%r no aparece literal en los fragmentos" % (k, l))
        try:
            if lit_value(l) != Decimal(repr(var[k])):
                fail(q, "literal_de[%s]=%r no coincide con el valor %s" % (k, l, var[k]))
        except ValueError as e:
            fail(q, str(e))
    for k, v in var.items():
        if k in lit:
            continue
        if isinstance(v, bool) or not isinstance(v, int):
            fail(q, "variable de pregunta %s no entera" % k); continue
        if not in_text_num(v, q["pregunta"]):
            fail(q, "variable %s=%s no aparece en la pregunta" % (k, v))
    try:
        val = safe_eval(c["formula"], var)
    except (ValueError, SyntaxError, ZeroDivisionError) as e:
        fail(q, "formula: %s" % e); return
    used = {n.id for n in ast.walk(ast.parse(c["formula"], mode="eval")) if isinstance(n, ast.Name)}
    if used != set(var):
        fail(q, "variables sin usar o formula con nombres no declarados")
    if str(q["respuesta_normalizada"]) != (str(int(val)) if val == val.to_integral_value() else format(val.normalize(), "f")):
        fail(q, "respuesta_normalizada %s != formula %s" % (q["respuesta_normalizada"], val))
    try:
        if q["respuesta"] != fmt_cop(val):
            fail(q, "respuesta %r != %s" % (q["respuesta"], fmt_cop(val)))
    except ValueError:
        fail(q, "resultado no entero: respuesta debe redondearse")
    if "Responda en pesos" not in q["pregunta"] or "redonde" not in q["pregunta"]:
        fail(q, "pregunta sin instruccion de pesos/redondeo")
    if q["anio_cifra"] is None or str(q["anio_cifra"]) not in q["pregunta"]:
        fail(q, "anio_cifra ausente o no mencionado en la pregunta")
    if not q["nota_anio"]:
        fail(q, "sin nota_anio")
    if q["tema"] != rec[q["fuente_id"]]["tema"]:
        fail(q, "tema != corpus")


def main():
    rec = {}
    for line in open(CORPUS, encoding="utf-8"):
        if line.strip():
            r = json.loads(line)
            rec[r["id"]] = r
    qs = [json.loads(l) for l in open(EVAL, encoding="utf-8") if l.strip()]
    bad = {}

    def fail(q, msg):
        bad.setdefault(q["id"], []).append(msg)

    seen_q = collections.Counter(norm(q["pregunta"]) for q in qs)
    for q in qs:
        if list(q.keys()) != (CALC_FIELDS if q.get("tipo") == "calculo" else FIELDS):
            fail(q, "campos distintos")
        r = rec.get(q["fuente_id"])
        if not r:
            fail(q, "fuente_id inexistente"); continue
        if r["tema"] != q["tema"]:
            fail(q, "tema != corpus")
        if r["tema"] not in TEMAS or q["tema"] not in TEMAS:
            fail(q, "tema no permitido en la evaluacion publica")
        if r.get("uso_publico") != "permitido":
            fail(q, "fuente con uso_publico distinto de 'permitido'")
        if str(r["articulo"]) != str(q["articulo"]) or r["url"] != q["url"] or r["fuente"] != q["fuente"]:
            fail(q, "metadatos != corpus")
        fr = q["fragmento"]
        if norm(fr) not in norm(r["texto"]):
            fail(q, "fragmento no es subcadena del texto")
        if fr not in r["texto"]:
            fail(q, "fragmento no es subcadena exacta")
        if not (1 <= len(fr) <= 430):
            fail(q, "longitud fragmento %d" % len(fr))
        if seen_q[norm(q["pregunta"])] > 1:
            fail(q, "pregunta duplicada")
        t = q["tipo"]
        nf = norm(fr)
        if t == "opcion_multiple":
            o = q["opciones"]
            if not isinstance(o, dict) or list(o) != ["A", "B", "C", "D"]:
                fail(q, "opciones mal formadas"); continue
            if q["respuesta"] not in o:
                fail(q, "respuesta no es letra"); continue
            if len({norm(v) for v in o.values()}) != 4:
                fail(q, "opciones repetidas")
            if norm(o[q["respuesta"]]) not in nf:
                fail(q, "opcion correcta no aparece en fragmento")
            for k, v in o.items():
                if k != q["respuesta"] and norm(v) in nf:
                    fail(q, "distractor %s aparece en fragmento" % k)
            if q["respuesta_normalizada"] != q["respuesta"]:
                fail(q, "norm != letra")
        elif t == "cifra":
            if q["opciones"] is not None:
                fail(q, "cifra con opciones")
            if norm(q["respuesta"]) not in nf:
                fail(q, "respuesta no aparece en fragmento")
            rn = q["respuesta_normalizada"]
            if not re.fullmatch(r"\d+(\.\d+)?", rn):
                fail(q, "respuesta_normalizada no numerica")
            else:
                exp = digits_norm(q["respuesta"])
                if exp != rn:
                    fail(q, "norm esperada %s != %s" % (exp, rn))
        elif t == "articulo":
            if q["opciones"] is not None:
                fail(q, "articulo con opciones")
            if str(r["articulo"]) != q["respuesta"] or q["respuesta"] != q["respuesta_normalizada"]:
                fail(q, "respuesta != articulo del registro")
            if not q["fuente_id"].startswith("ET-"):
                fail(q, "articulo fuera del ET")
        elif t == "calculo":
            check_calculo(q, rec, fail)
        else:
            fail(q, "tipo invalido")
        # anio
        txt = q["pregunta"] + " " + fr
        needs = bool(re.search(r"\d[\d.,]*\s*(UVT|%)|\$\s*\d|por ciento", q["pregunta"])) or t == "cifra"
        if needs and q["anio_cifra"] is None:
            fail(q, "falta anio_cifra")
        if q["anio_cifra"] is not None and not q["nota_anio"]:
            fail(q, "anio sin nota_anio")

    ok = [q for q in qs if q["id"] not in bad]
    cnt = collections.Counter((q["tema"], q["tipo"]) for q in ok)
    tot = collections.Counter(q["tema"] for q in ok)
    print("total leidas:", len(qs), "| validas:", len(ok), "| fallan:", len(bad))
    for k, v in sorted(bad.items()):
        print("  FALLA", k, v)
    print("por tema:", dict(tot))
    print("por tema/tipo:", {"%s/%s" % k: v for k, v in sorted(cnt.items())})
    print("total validas:", sum(tot.values()))
    let = collections.Counter(q["respuesta"] for q in ok if q["tipo"] == "opcion_multiple")
    print("distribucion letras MC:", dict(sorted(let.items())))
    print("longitud fragmento max/media:", max(len(q["fragmento"]) for q in ok),
          sum(len(q["fragmento"]) for q in ok) // max(1, len(ok)))
    if "--drop" in sys.argv and bad:
        with open(EVAL, "w", encoding="utf-8", newline="\n") as f:
            for n, q in enumerate(ok, 1):
                q["id"] = "EVAL-%03d" % n
                f.write(json.dumps(q, ensure_ascii=False) + "\n")
        print("reescrito sin las que fallan:", len(ok))


if __name__ == "__main__":
    main()
