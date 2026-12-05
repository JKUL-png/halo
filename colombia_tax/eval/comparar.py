"""Compara dos evaluaciones (por ejemplo, el modelo base y el entrenado) a partir de sus respuestas.jsonl.

Uso: python colombia_tax/eval/comparar.py --base <dir_seed0> <dir_seed1> ... --lora <dir_seed0> <dir_seed1> ...
     [--preguntas colombia_tax/eval/preguntas_eval.jsonl] [--salida comparacion.json]

Imprime, para cada modelo, la exactitud media y la de cada semilla, por tema y por tipo, y el porcentaje
de respuestas que traen la línea "Respuesta final:". También la exactitud solo sobre respuestas que sí la traen,
para separar "no sabe" de "no siguió el formato". Lista las preguntas donde el entrenado mejoró o empeoró
(aciertos sumados sobre las semillas) con un ejemplo de cada respuesta.
"""
import argparse
import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # también con python -I
from evaluar import tiene_linea_final  # noqa: E402

TEMAS = ["iva", "retencion", "renta_pn", "uvt"]
TIPOS = ["cifra", "calculo", "opcion_multiple", "articulo"]


def cargar(dirs):
    corridas = []
    for d in dirs:
        filas = [json.loads(l) for l in Path(d, "respuestas.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        for r in filas:
            r.setdefault("linea_final", tiene_linea_final(r["respuesta"]))
        corridas.append({r["id"]: r for r in filas})
    return corridas


def exactitud(corrida, filtro=lambda r: True):
    sel = [r for r in corrida.values() if filtro(r)]
    return sum(r["correcta"] for r in sel) / len(sel) if sel else None


def resumen(corridas):
    def media(f):
        vals = [exactitud(c, f) for c in corridas]
        vals = [v for v in vals if v is not None]
        return {"media": round(statistics.mean(vals), 4), "semillas": [round(v, 4) for v in vals],
                "desv": round(statistics.pstdev(vals), 4)} if vals else None
    return {
        "total": media(lambda r: True),
        "por_tema": {t: media(lambda r, t=t: r["tema"] == t) for t in TEMAS},
        "por_tipo": {t: media(lambda r, t=t: r["tipo"] == t) for t in TIPOS},
        "con_linea_final": round(statistics.mean(
            sum(r["linea_final"] for r in c.values()) / len(c) for c in corridas), 4),
        "exactitud_si_trae_linea": media(lambda r: r["linea_final"]),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", nargs="+", required=True)
    ap.add_argument("--lora", nargs="+", required=True)
    ap.add_argument("--preguntas", default=str(Path(__file__).resolve().parent / "preguntas_eval.jsonl"))
    ap.add_argument("--salida", default=None)
    ap.add_argument("--ejemplos", type=int, default=3)
    args = ap.parse_args()
    preguntas = {json.loads(l)["id"]: json.loads(l) for l in open(args.preguntas, encoding="utf-8") if l.strip()}
    base, lora = cargar(args.base), cargar(args.lora)
    out = {"base": resumen(base), "lora": resumen(lora)}

    aciertos = defaultdict(lambda: [0, 0])
    for qid in preguntas:
        aciertos[qid][0] = sum(c[qid]["correcta"] for c in base if qid in c)
        aciertos[qid][1] = sum(c[qid]["correcta"] for c in lora if qid in c)
    diffs = sorted(((l - b, qid) for qid, (b, l) in aciertos.items()), reverse=True)

    def ejemplo(qid):
        q = preguntas[qid]
        return {"id": qid, "tema": q["tema"], "tipo": q["tipo"], "pregunta": q["pregunta"], "esperada": q["respuesta"],
                "aciertos_base": aciertos[qid][0], "aciertos_lora": aciertos[qid][1], "de": len(base),
                "respuesta_base": base[0][qid]["respuesta"], "respuesta_lora": lora[0][qid]["respuesta"]}

    out["mejoro"] = [ejemplo(q) for d, q in diffs if d > 0][: args.ejemplos]
    out["empeoro"] = [ejemplo(q) for d, q in reversed(diffs) if d < 0][: args.ejemplos]
    out["conteo"] = {"mejoro": sum(d > 0 for d, _ in diffs), "empeoro": sum(d < 0 for d, _ in diffs),
                     "igual": sum(d == 0 for d, _ in diffs)}
    texto = json.dumps(out, ensure_ascii=False, indent=1)
    if args.salida:
        Path(args.salida).write_text(texto, encoding="utf-8")
    print(texto)


if __name__ == "__main__":
    main()
