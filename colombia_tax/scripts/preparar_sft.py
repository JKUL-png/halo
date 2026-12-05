"""Prepara el dataset de SFT de Halo a partir de train_all.jsonl (lo que escribe gen/build_all.py).

Uso: python -I preparar_sft.py <train_all.jsonl> <preguntas_eval.jsonl> <salida.jsonl>

1. Descarta lo que verificar_fuga.py marca (copias o casi copias de la evaluación, placeholders,
   roles raros, UVT mal escrita), salvo "cifras sin año", que se corrige en el paso 3.
2. Descarta las filas de excluidos_por_fuga.json: preguntas que piden lo mismo que una de la
   evaluación con otras palabras (revisadas a mano).
3. Regla del proyecto: toda cifra dice su año. A las respuestas con cifras en pesos o en UVT que no
   nombran un año les agrega, antes de la nota final, una línea con el año del texto consultado (2026).
4. Escribe una fila por ejemplo con `messages` (lo que lee Halo, conversation_field: messages),
   `reasoning_effort: "none"` (reasoning_effort_field) y los campos de procedencia
   (id, source_article, source_url, year, meta).
"""
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import verificar_fuga as vf  # noqa: E402

NOTA = "Para su caso concreto, consulte a un contador."
LINEA_ANIO = "Las tarifas, topes y cifras de esta respuesta son las del Estatuto Tributario vigente en 2026."
CORREGIBLE = "cifras sin año"


def poner_anio(texto):
    if NOTA in texto:
        return texto.replace(NOTA, f"{LINEA_ANIO}\n\n{NOTA}", 1)
    return f"{texto.rstrip()}\n\n{LINEA_ANIO}"


def main():
    train_path, eval_path, salida = map(Path, sys.argv[1:4])
    filas = [json.loads(l) for l in train_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    evals = [json.loads(l) for l in eval_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    manuales = {int(k): v for k, v in json.loads((AQUI / "excluidos_por_fuga.json").read_text(encoding="utf-8"))["excluidas"].items()}

    # 1. verificador automático, con las mismas reglas que verificar_fuga.py
    with_tmp = salida.parent / "_verificacion"
    sys.argv = ["verificar_fuga.py", str(train_path), str(eval_path), str(with_tmp)]
    vf.main()
    malos = {}
    for l in (with_tmp / "descartados.jsonl").read_text(encoding="utf-8").splitlines():
        r = json.loads(l)
        motivos = [m for m in r["motivos"] if m != CORREGIBLE]
        if motivos:
            malos[r["fila"]] = motivos

    salida.parent.mkdir(parents=True, exist_ok=True)
    escritos = corregidos = 0
    descartes = []
    with open(salida, "w", encoding="utf-8", newline="\n") as f:
        for i, r in enumerate(filas):
            if i in malos or i in manuales:
                descartes.append((i, malos.get(i) or [manuales[i]]))
                continue
            msgs = [dict(m) for m in r["messages"]]
            if CORREGIBLE in vf.revisar_ejemplo({"messages": msgs}):
                msgs[-1]["content"] = poner_anio(msgs[-1]["content"])
                corregidos += 1
            assert not vf.revisar_ejemplo({"messages": msgs}), (i, vf.revisar_ejemplo({"messages": msgs}))
            # reasoning_effort: el chat de Inkling escribe "Thinking effort level: <n>". Las respuestas no traen
            # razonamiento, así que se entrena (reasoning_effort_field) y se evalúa con el nivel "none".
            fila = {"id": f"CT-{i:04d}", "messages": msgs, "reasoning_effort": "none", "source_article": r["source_article"],
                    "source_url": r["source_url"], "year": r["year"], "meta": r["meta"]}
            f.write(json.dumps(fila, ensure_ascii=False) + "\n")
            escritos += 1
    print(f"\nentrada {len(filas)} | descartados {len(descartes)} | quedan {escritos} | con línea de año agregada {corregidos}")
    for i, m in descartes:
        print(f"  fila {i}: {'; '.join(m)}")
    assert len(evals) == 150


if __name__ == "__main__":
    main()
