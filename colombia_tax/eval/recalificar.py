"""Vuelve a calificar respuestas guardadas con la regla actual de evaluar.py (sin GPU: no genera nada).

Uso:  python colombia_tax/eval/recalificar.py colombia_tax/resultados/*-seed*

En cada carpeta reescribe "correcta" en respuestas.jsonl y actualiza resultado.json (accuracy, aciertos, por_tipo,
por_tema, contradictorias). La primera vez guarda la precisión anterior en accuracy_regla_anterior, para que el
cambio de regla quede a la vista. Correrlo otra vez no cambia nada.
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # también con python -I
from evaluar import calificar, contradictoria  # noqa: E402

PREGUNTAS = Path(__file__).resolve().parent / "preguntas_eval.jsonl"


def recalificar(carpeta: Path, preguntas: dict) -> dict:
    filas = [json.loads(l) for l in (carpeta / "respuestas.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    cambios = 0
    for r in filas:
        nueva = calificar(preguntas[r["id"]], r["respuesta"])
        cambios += nueva != r["correcta"]
        r["correcta"] = nueva
    with open(carpeta / "respuestas.jsonl", "w", encoding="utf-8", newline="\n") as f:
        for r in filas:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    res = json.loads((carpeta / "resultado.json").read_text(encoding="utf-8"))
    res.setdefault("accuracy_regla_anterior", res["accuracy"])
    grupos = lambda clave: {k: round(sum(v) / len(v), 4) for k, v in _agrupar(filas, clave).items()}  # noqa: E731
    res.update({"accuracy": round(sum(r["correcta"] for r in filas) / len(filas), 4),
                "aciertos": sum(r["correcta"] for r in filas),
                "contradictorias": sum(contradictoria(preguntas[r["id"]], r["respuesta"]) for r in filas),
                "por_tipo": grupos("tipo"), "por_tema": grupos("tema"),
                "regla": "estricta: líneas finales contradictorias cuentan como incorrectas (evaluar.py)"})
    (carpeta / "resultado.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    return {"carpeta": carpeta.name, "antes": res["accuracy_regla_anterior"], "ahora": res["accuracy"],
            "cambios": cambios, "contradictorias": res["contradictorias"]}


def _agrupar(filas, clave):
    g = defaultdict(list)
    for r in filas:
        g[r[clave]].append(r["correcta"])
    return g


def main():
    preguntas = {q["id"]: q for q in (json.loads(l) for l in PREGUNTAS.read_text(encoding="utf-8").splitlines() if l.strip())}
    for c in sys.argv[1:]:
        print(json.dumps(recalificar(Path(c), preguntas), ensure_ascii=False))


if __name__ == "__main__":
    main()
