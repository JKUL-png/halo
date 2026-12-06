"""Evalúa un modelo en las 150 preguntas de impuestos de Colombia. Califica solo, sin APIs ni claves.

Uso. El comando de los jueces puntúa el modelo base y el nuestro, 3 semillas cada uno, y escribe resumen.json
(baseline, value y cada semilla); cada modelo se carga una sola vez:
  python colombia_tax/eval/evaluar.py --with_base --expert_adapter JKU7/Inkling-2-Mini-colombia-tax-expert-lora --output_dir /tmp/ct_eval
Semillas: SEED=1 (una) o SEEDS=0,1,2 en el entorno, o --seeds; sin --with_base, solo el modelo nuestro; sin adaptador,
solo el base. Con --seed N se corre una sola semilla con la salida directa en --output_dir:
  python colombia_tax/eval/evaluar.py --seed 0 --output_dir /tmp/ct_eval/base
  python colombia_tax/eval/evaluar.py --adapter <repo HF o carpeta del adaptador> --seed 0 --output_dir /tmp/ct_eval/lora
  python colombia_tax/eval/evaluar.py --expert_adapter <repo HF o carpeta> --seed 0 --output_dir /tmp/ct_eval/expertos
  python colombia_tax/eval/evaluar.py --weights <checkpoint fusionado> --seed 0 --output_dir /tmp/ct_eval/expertos

Genera con transformers (model.generate) dentro de la imagen de Halo. Ningún motor de inferencia ha
servido adaptadores de Inkling-2-Mini, y from_pretrained pasa sus expertos a bf16, así que el adaptador
LoRA de atención se carga con PEFT sobre el modelo base, por el mismo camino que usa Halo en
convert_to_bf16.py --check_inference (load_model: repara los buffers que transformers deja sin inicializar).
Un LoRA sobre los expertos no se carga con PEFT (Halo los guarda como adaptadores agrupados); su corrida guarda el
checkpoint ya fusionado (merge_expert_lora_on_save) y se evalúa con --weights, con el tokenizer del modelo base.
--expert_adapter aplica ese adaptador en memoria dentro del mismo comando (fusionar_expertos.py, con la aritmética del
pliegue de Halo), sobre el modelo base cargado como siempre: no hace falta descargar nada más que el adaptador.
Todo es público: modelo base fijado por revisión, adaptador en HF.

El chat se arma con reasoning_effort "none", como el entrenamiento, y la respuesta se abre con
<|message_model|><|content_text|> (sin bloque de pensamiento), igual para el modelo base y para el nuestro.
Cada pregunta pide terminar con "Respuesta final: ...". Se califica:
  - opcion_multiple: la letra (A-D) de la respuesta final; si no hay letra, la única opción cuyo texto aparece;
  - cifra y calculo: algún número de la respuesta final igual a la respuesta normalizada (formato
    colombiano 1.234.567,89 o inglés 1,234,567.89);
  - articulo: el número de artículo exacto (437-1 no vale por 437-12).
Si el modelo no escribe la línea "Respuesta final", se usan la primera y la última línea de su respuesta
(la misma regla para los dos modelos).
Regla estricta (desde el 2026-12-06, igual para todos los modelos): si la respuesta trae varias líneas
"Respuesta final" que se contradicen (calificada sola, una daría correcta y otra incorrecta), cuenta como
incorrecta. Antes se calificaba solo la última línea; recalificar.py aplica la regla a las respuestas guardadas.
Escribe respuestas.jsonl (texto completo y nota de cada pregunta) y resultado.json (exactitud total,
por tipo y por tema).
"""
import argparse
import json
import os
import re
import sys
import time
import unicodedata
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

AQUI = Path(__file__).resolve().parent
MODELO = "thinkingmachines/Inkling-2-Mini"
REVISION = "fcd43a4241eb71e9f56f5f4d4bb125438cc613d9"  # fijada el 2026-12-04
INICIO_RESPUESTA = "<|message_model|><|content_text|>"  # el turno del asistente sin bloque de pensamiento

INSTRUCCION = {
    "opcion_multiple": "Responde en español. Explica brevemente con base en el Estatuto Tributario y termina con una "
                       "última línea exactamente así: \"Respuesta final: <letra>\" (A, B, C o D).",
    "cifra": "Responde en español. Explica brevemente citando el artículo del Estatuto Tributario y termina con una "
             "última línea exactamente así: \"Respuesta final: <cifra>\".",
    "calculo": "Responde en español. Muestra el cálculo paso a paso y termina con una última línea exactamente así: "
               "\"Respuesta final: <valor en pesos>\".",
    "articulo": "Responde en español y termina con una última línea exactamente así: "
                "\"Respuesta final: <número del artículo>\".",
}


# ----------------------------------------------------------------------------------------- calificación
def _norm(s):
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
    return re.sub(r"\s+", " ", re.sub(r"[*_`]", "", s)).strip()


def tiene_linea_final(texto):
    return any(re.search(r"respuesta\s+final", _norm(l)) for l in (texto or "").splitlines())


def lineas_finales(texto):
    """Lo que sigue a "Respuesta final" en cada línea que la trae, en orden."""
    lineas = [l.strip() for l in (texto or "").splitlines() if l.strip()]
    return [re.split(r"(?i)respuesta\s+final\s*:?", l.replace("*", ""), maxsplit=1)[-1]
            for l in lineas if re.search(r"respuesta\s+final", _norm(l))]


def lineas_a_calificar(texto):
    lineas = [l.strip() for l in (texto or "").splitlines() if l.strip()]
    finales = [l for l in lineas if re.search(r"respuesta\s+final", _norm(l))]
    if finales:
        ultima = finales[-1]
        return [re.split(r"(?i)respuesta\s+final\s*:?", ultima.replace("*", ""), maxsplit=1)[-1]]
    return [lineas[0], lineas[-1]] if lineas else []


def numeros(texto):
    out = set()
    for m in re.finditer(r"\d[\d.,]*\d|\d", texto):
        t = m.group(0)
        if re.fullmatch(r"\d{1,3}(\.\d{3})+(,\d+)?", t):      # 1.234.567,89
            t = t.replace(".", "").replace(",", ".")
        elif re.fullmatch(r"\d{1,3}(\.\d{3})+\.\d{2}", t):    # 20.000.00 (centavos con punto, como en el art. 868)
            t = t[:-3].replace(".", "") + t[-3:]
        elif re.fullmatch(r"\d{1,3}(,\d{3})+(\.\d+)?", t):    # 1,234,567.89
            t = t.replace(",", "")
        else:
            t = t.replace(",", ".")
            if t.count(".") > 1:
                t = t.replace(".", "")
        try:
            out.add(Decimal(t))
        except InvalidOperation:
            pass
    return out


def veredicto_linea(q, contenido):
    """La nota de una sola línea final; None si no trae letra, cifra o número de artículo."""
    if q["tipo"] == "opcion_multiple":
        trae = re.search(r"(?<![A-Za-z])[ABCD](?![A-Za-z])", contenido)
    elif q["tipo"] in ("cifra", "calculo"):
        trae = numeros(contenido)
    else:
        trae = re.search(r"\d", contenido)
    return _calificar(q, [contenido], contenido) if trae else None


def contradictoria(q, texto):
    """Dos o más líneas finales en las que, calificada sola, una daría correcta y otra incorrecta."""
    return len({veredicto_linea(q, c) for c in lineas_finales(texto)} - {None}) > 1


def calificar(q, texto):
    if contradictoria(q, texto):
        return False
    return _calificar(q, lineas_a_calificar(texto), texto)


def _calificar(q, cand, texto):
    junto = " ".join(cand)
    tipo = q["tipo"]
    if tipo == "opcion_multiple":
        m = re.findall(r"(?<![A-Za-z])([ABCD])(?![A-Za-z])", junto.replace("*", ""))
        if m:
            return m[-1] == q["respuesta"]
        presentes = [k for k, v in q["opciones"].items() if _norm(v) in _norm(texto)]
        return presentes == [q["respuesta"]]
    if tipo in ("cifra", "calculo"):
        return Decimal(q["respuesta_normalizada"]) in numeros(junto)
    if tipo == "articulo":
        art = re.escape(q["respuesta_normalizada"])
        return re.search(rf"(?<![\d-]){art}(?![\d-]|\.\d)", junto) is not None
    raise ValueError(f"tipo desconocido {tipo}")


def prompt_de(q):
    texto = q["pregunta"]
    if q["tipo"] == "opcion_multiple":
        texto += "\n\n" + "\n".join(f"{k}) {v}" for k, v in sorted(q["opciones"].items()))
    return f"{texto}\n\n{INSTRUCCION[q['tipo']]}"


def texto_respuesta(crudo):
    """Del texto generado (con tokens especiales) se queda con el último bloque <|content_text|>."""
    partes = crudo.split("<|content_text|>")
    t = partes[-1] if len(partes) > 1 else crudo
    t = re.split(r"<\|(?:end_message|content_model_end_sampling|message_\w+)\|>", t)[0]
    return re.sub(r"<\|[^|]*\|>", "", t).strip()


# ----------------------------------------------------------------------------------------- generación
def semillas(args):
    """--seed N (una, salida directa en --output_dir) o, sin --seed, la lista de SEED / SEEDS / --seeds (por defecto
    0,1,2), con una carpeta por modelo y semilla dentro de --output_dir."""
    if args.seed is not None:
        return [args.seed], True
    texto = os.environ.get("SEED") or os.environ.get("SEEDS") or args.seeds
    return [int(x) for x in str(texto).replace(" ", "").split(",") if x != ""], False


def cargar(args, cual):
    import torch
    from halo.checkpoint.tools.bf16_conversion import load_model  # carga oficial de Halo: repara buffers, aplica PEFT

    # El adaptador guarda el modelo base y su revisión en adapter_config.json; Halo carga ese base y le aplica PEFT.
    if cual == "base":
        model = load_model(args.model, "causal_lm", revision=args.revision, device_map="cuda", dtype=torch.bfloat16)
    elif args.weights:
        model = load_model(args.weights, "causal_lm", device_map="cuda", dtype=torch.bfloat16)
    elif args.adapter:
        model = load_model(args.adapter, "causal_lm", is_peft=True, device_map="cuda", dtype=torch.bfloat16)
    else:
        model = load_model(args.model, "causal_lm", revision=args.revision, device_map="cuda", dtype=torch.bfloat16)
        if args.expert_adapter:
            sys.path.insert(0, str(AQUI))
            from fusionar_expertos import aplicar
            aplicar(model, args.expert_adapter, args.expert_adapter_revision, args.revision)
    return model.eval()


def generar(args, model, tok, preguntas, seed, out, cual):
    import torch

    out.mkdir(parents=True, exist_ok=True)
    torch.cuda.reset_peak_memory_stats()
    # Aun con "Thinking effort level: 0", Inkling-2-Mini abre un bloque <|content_thinking|> (en inglés) que se
    # come los tokens antes de responder. La respuesta se abre como en el entrenamiento, donde cada turno del
    # asistente empieza con <|message_model|><|content_text|>, y así se hace para los dos modelos.
    textos = [tok.apply_chat_template([{"role": "user", "content": prompt_de(q)}], tokenize=False,
                                      reasoning_effort="none") + INICIO_RESPUESTA for q in preguntas]
    print(f"[{cual} semilla {seed}] prompt de ejemplo:", repr(textos[0][-400:]), flush=True)
    t0 = time.time()
    filas = []
    for i in range(0, len(preguntas), args.batch_size):
        lote = preguntas[i:i + args.batch_size]
        enc = tok(textos[i:i + args.batch_size], return_tensors="pt", padding=True, add_special_tokens=False).to("cuda")
        torch.manual_seed(seed * 100003 + i)  # reproducible por semilla y por lote
        with torch.no_grad():
            gen = model.generate(**enc, max_new_tokens=args.max_new_tokens, do_sample=True,
                                 temperature=args.temperature, top_p=args.top_p, pad_token_id=tok.pad_token_id)
        for q, g in zip(lote, gen[:, enc["input_ids"].shape[1]:]):
            crudo = tok.decode(g, skip_special_tokens=False)
            resp = texto_respuesta(crudo)
            filas.append({"id": q["id"], "tema": q["tema"], "tipo": q["tipo"], "correcta": calificar(q, resp),
                          "linea_final": tiene_linea_final(resp),
                          "esperada": q["respuesta"], "respuesta": resp, "crudo": crudo})
        print(f"[{cual} semilla {seed}] {len(filas)}/{len(preguntas)} preguntas, {time.time() - t0:.0f} s", flush=True)

    with open(out / "respuestas.jsonl", "w", encoding="utf-8", newline="\n") as f:
        for r in filas:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    por = lambda clave: {k: round(sum(v) / len(v), 4) for k, v in agrupar(filas, clave).items()}  # noqa: E731
    base = cual == "base"
    resultado = {
        "metric": "exactitud en 150 preguntas de impuestos de Colombia",
        "accuracy": round(sum(r["correcta"] for r in filas) / len(filas), 4),
        "aciertos": sum(r["correcta"] for r in filas),
        "contradictorias": sum(contradictoria(q, r["respuesta"]) for q, r in zip(preguntas, filas)),
        "n": len(filas), "por_tipo": por("tipo"), "por_tema": por("tema"),
        "con_linea_final": round(sum(r["linea_final"] for r in filas) / len(filas), 4),
        "model": args.model, "revision": args.revision,
        "adapter": None if base else args.adapter, "weights": None if base else args.weights,
        "expert_adapter": None if base else args.expert_adapter,
        "expert_adapter_revision": None if base else args.expert_adapter_revision, "seed": seed,
        "sampling": {"temperature": args.temperature, "top_p": args.top_p, "max_new_tokens": args.max_new_tokens,
                     "reasoning_effort": "none"},
        "segundos": round(time.time() - t0),
        "gpu_pico_gib": round(torch.cuda.max_memory_allocated() / 2**30, 1),
    }
    (out / "resultado.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(resultado, ensure_ascii=False), flush=True)
    return resultado


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default=MODELO)
    ap.add_argument("--revision", default=REVISION)
    ap.add_argument("--adapter", default=None, help="adaptador LoRA (repo de HF o carpeta); sin él, el modelo base")
    ap.add_argument("--weights", default=None, help="checkpoint completo ya fusionado (p. ej. LoRA de expertos)")
    ap.add_argument("--expert_adapter", default=None, help="adaptador de expertos (repo de HF o carpeta): se aplica en memoria al modelo base")
    ap.add_argument("--expert_adapter_revision", default=None)
    ap.add_argument("--with_base", action="store_true",
                    help="puntúa también el modelo base, con las mismas semillas, y escribe resumen.json (baseline/value)")
    ap.add_argument("--seed", type=int, default=None, help="una sola semilla, con la salida directa en --output_dir")
    ap.add_argument("--seeds", default="0,1,2", help="semillas sin --seed; las variables SEED o SEEDS mandan sobre esta")
    ap.add_argument("--output_dir", required=True)
    ap.add_argument("--questions", default=str(AQUI / "preguntas_eval.jsonl"))
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--batch_size", type=int, default=16)
    ap.add_argument("--max_new_tokens", type=int, default=1024)
    ap.add_argument("--temperature", type=float, default=0.7)
    ap.add_argument("--top_p", type=float, default=0.95)
    args = ap.parse_args()
    if sum(bool(x) for x in (args.adapter, args.weights, args.expert_adapter)) > 1:
        raise SystemExit("--adapter, --weights y --expert_adapter son excluyentes")
    lista, directa = semillas(args)
    if directa and args.with_base:
        raise SystemExit("--with_base usa varias carpetas: quite --seed (use --seeds o SEED/SEEDS)")

    import torch
    from transformers import AutoTokenizer

    t_total = time.time()
    preguntas = [json.loads(l) for l in open(args.questions, encoding="utf-8") if l.strip()][: args.limit]
    out = Path(args.output_dir)
    tok = AutoTokenizer.from_pretrained(args.model, revision=args.revision)
    tok.padding_side = "left"
    if tok.pad_token is None:
        tok.pad_token = "<|endoftext|>"
    entrenado = bool(args.adapter or args.weights or args.expert_adapter)
    modelos = (["base"] if args.with_base or not entrenado else []) + (["modelo"] if entrenado else [])
    resultados = {}
    for cual in modelos:
        model = cargar(args, cual)
        for seed in lista:
            destino = out if directa else out / f"{cual}-seed{seed}"
            resultados.setdefault(cual, []).append(generar(args, model, tok, preguntas, seed, destino, cual))
        del model
        torch.cuda.empty_cache()
    if directa:
        return
    # media exacta (aciertos / respuestas), no la de las precisiones ya redondeadas
    media = lambda cual: round(sum(r["aciertos"] for r in resultados[cual]) / sum(r["n"] for r in resultados[cual]), 4)  # noqa: E731
    resumen = {"metric": "accuracy on 150 Colombian tax questions", "seeds": lista,
               "por_semilla": {c: [r["accuracy"] for r in rs] for c, rs in resultados.items()},
               "minutos": round((time.time() - t_total) / 60, 1)}
    if "base" in resultados:
        resumen["baseline"] = media("base")
    if "modelo" in resultados:
        resumen["value"] = media("modelo")
    (out / "resumen.json").write_text(json.dumps(resumen, ensure_ascii=False, indent=1), encoding="utf-8")
    print("RESUMEN", json.dumps(resumen, ensure_ascii=False), flush=True)


def agrupar(filas, clave):
    g = defaultdict(list)
    for r in filas:
        g[r[clave]].append(r["correcta"])
    return g


if __name__ == "__main__":
    main()
