"""Escribe una muestra aleatoria (semilla fija) de las preguntas de evaluación en Markdown para revisión humana.

Uso: python -I muestra_eval.py <preguntas.jsonl> <salida.md> [n] [semilla]
"""
import json
import random
import sys

ruta, salida = sys.argv[1], sys.argv[2]
n = int(sys.argv[3]) if len(sys.argv) > 3 else 20
semilla = int(sys.argv[4]) if len(sys.argv) > 4 else 2026
preguntas = [json.loads(l) for l in open(ruta, encoding="utf-8") if l.strip()]
muestra = sorted(random.Random(semilla).sample(preguntas, n), key=lambda q: q["id"])
with open(salida, "w", encoding="utf-8") as f:
    f.write(f"# Muestra de {n} preguntas de evaluación (semilla {semilla})\n\n")
    for i, q in enumerate(muestra, 1):
        f.write(f"## {i}. {q['id']} · {q['tema']} · {q['tipo']}\n\n**Pregunta:** {q['pregunta']}\n\n")
        if q.get("opciones"):
            for k in "ABCD":
                f.write(f"- {k}) {q['opciones'][k]}\n")
            f.write("\n")
        f.write(f"**Respuesta:** {q['respuesta']}\n\n")
        anio = q.get("anio_cifra")
        f.write(f"**Fuente:** {q['fuente']}, artículo/cuenta {q['articulo']} · año de la cifra: {anio if anio else 'no aplica'}\n\n")
        f.write(f"**Fragmento:** «{' '.join(q['fragmento'].split())}»\n\n{q['url']}\n\n---\n\n")
print("ok", salida)
