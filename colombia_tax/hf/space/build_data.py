"""Builds the write-up's data (data.js) and page (index.html) from measured files only.

Usage (from the repo root):  python colombia_tax/hf/space/build_data.py [--manifest competition/submission.yaml]

Reads:
  - competition/submission.yaml (the manifest)
  - colombia_tax/resultados/<run>-seed<n>/{resultado.json,respuestas.jsonl}
  - colombia_tax/resultados/entrenamiento.json (training time, steps and loss of each run; refreshed from the
    Modal training logs when they are present, which only the private copy has)
  - colombia_tax/eval/preguntas_eval.jsonl and the training configs in colombia_tax/modal/
Writes colombia_tax/hf/space/data.js and colombia_tax/hf/space/index.html (from index.template.html).

No number on the page is typed by hand: each {{key}} in the template is filled from those files, and every
result that also appears in the manifest is checked against it. Any mismatch stops the build.
"""
import argparse
import html
import json
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "eval"))
from comparar import cargar, resumen  # noqa: E402  same code that produced the manifest's numbers
from evaluar import contradictoria, lineas_finales  # noqa: E402  the official grader's strict rule

AQUI = Path(__file__).resolve().parent
CT = AQUI.parents[1]  # colombia_tax/
RES = CT / "resultados"
SEEDS = (0, 1, 2)
TOPICS = [("iva", "IVA"), ("retencion", "Retención"), ("renta_pn", "Renta PN"), ("uvt", "UVT")]
TYPES = [("cifra", "Figure"), ("calculo", "Calculation"), ("opcion_multiple", "Multiple choice"), ("articulo", "Article")]
# label prefixes of the manifest's result.points for each slice
POINT_TOPIC = {"iva": "topic IVA", "retencion": "topic retención", "renta_pn": "topic renta PN", "uvt": "topic UVT"}
POINT_TYPE = {"cifra": "type figure", "calculo": "type calculation", "opcion_multiple": "type multiple choice",
              "articulo": "type article"}
RUNS = [  # key, results folder, config, label, short label
    ("base", "base", None, "Inkling-2-Mini (base)", "Base"),
    ("r16", "lora", "inkling2-mini-colombia-lora.yaml", "Attention LoRA r16", "Attention r16"),
    ("r64", "r64", "inkling2-mini-colombia-r64.yaml", "Attention LoRA r64, final line in data", "Attention r64"),
    ("experts", "expertos-fusion", "inkling2-mini-colombia-expertos.yaml", "Expert LoRA + o_proj r16 (final)", "Experts"),
]
LOGS = {"r16": "log_train.txt", "r64": "log_train_r64.txt", "experts": "log_train_expertos.txt"}
UVT_QUESTION = re.compile(r"valor en pesos de la Unidad de Valor Tributario \(UVT\) para el año (\d{4})")


class Mismatch(SystemExit):
    pass


def check(cond, msg):
    if not cond:
        raise Mismatch(f"build stopped: {msg}")


def d4(x):
    return float(Decimal(str(x)).quantize(Decimal("0.0001"), ROUND_HALF_UP))


def pct(x, nd=1):
    q = Decimal(1).scaleb(-nd)
    return f"{(Decimal(str(x)) * 100).quantize(q, ROUND_HALF_UP)}%"


def num(n):
    return f"{n:,}"


def jsonl(p):
    with open(p, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def find(pattern, text, what):
    m = re.search(pattern, text)
    check(m, f"could not find {what} in the manifest")
    return m


def training_summary():
    """Training time, steps and loss per run. The private copy refreshes them from the Modal logs."""
    dest = RES / "entrenamiento.json"
    logs = CT / "modal"
    if all((logs / f).exists() for f in LOGS.values()):
        out = {}
        for k, f in LOGS.items():
            t = (logs / f).read_text(encoding="utf-8", errors="replace")
            fin = re.search(r"'train_runtime': '([\d.]+)'.*?'train_loss': '([\d.]+)'", t)
            check(fin, f"no train_runtime in {f}")
            out[k] = {"log": f"colombia_tax/modal/{f}", "train_runtime_s": float(fin.group(1)),
                      "steps": len(re.findall(r"\{'loss': '[\d.]+'", t)), "train_loss": float(fin.group(2))}
        dest.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")
    check(dest.exists(), f"missing {dest}")
    return json.loads(dest.read_text(encoding="utf-8"))


def run_scores(folder):
    """Per-seed resultado.json, per-seed answers (with linea_final filled in) and comparar.resumen of the run."""
    dirs = [RES / f"{folder}-seed{s}" for s in SEEDS]
    seeds = [json.loads((d / "resultado.json").read_text(encoding="utf-8")) for d in dirs]
    answers = cargar(dirs)
    for s, (r, a) in enumerate(zip(seeds, answers)):
        check(r["seed"] == s and r["n"] == len(a), f"{folder} seed {s}: seed or n does not match")
    return seeds, answers, resumen(answers)


def final_line(text):
    lines = [l for l in text.splitlines() if "Respuesta final" in l]
    return lines[-1] if lines else ""


def cited_pesos(text):
    m = re.search(r"\$?\s?(\d{2}\.\d{3})(?!\.\d)", final_line(text))
    return m.group(1) if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", default="")
    args = ap.parse_args()
    cands = [Path(args.manifest)] if args.manifest else [CT.parent / "competition" / "submission.yaml",
                                                       CT.parent / "halo" / "competition" / "submission.yaml"]
    mpath = next((p for p in cands if p.exists()), None)
    check(mpath, "manifest not found; pass --manifest")
    M = yaml.safe_load(mpath.read_text(encoding="utf-8"))
    points = M["result"]["points"]

    def point(prefix):
        hits = [p for p in points if p["label"].startswith(prefix)]
        check(len(hits) == 1, f"expected one manifest point starting with {prefix!r}, found {len(hits)}")
        return hits[0]

    Q = jsonl(CT / "eval" / "preguntas_eval.jsonl")
    qid = {q["id"]: q for q in Q}
    train = training_summary()
    V = {}  # template values

    # ---- runs: per-seed accuracy and the share of answers with the final line
    runs, ans, summaries = [], {}, {}
    for key, folder, cfg, label, short in RUNS:
        seeds, answers, summ = run_scores(folder)
        ans[key] = answers
        summaries[key] = summ
        check(summ["total"]["semillas"] == [d4(r["accuracy"]) for r in seeds], f"{folder}: resultado.json disagrees with answers")
        run = {"key": key, "label": label, "short": short, "seeds": summ["total"]["semillas"], "mean": summ["total"]["media"],
               "line": summ["con_linea_final"], "config": f"colombia_tax/modal/{cfg}" if cfg else None}
        if cfg:
            c = yaml.safe_load((CT / "modal" / cfg).read_text(encoding="utf-8"))
            # the r16 config leaves lora_r at Halo's default; the manifest's run label names it
            r_label = {"r16": "run 0: attention LoRA r", "r64": "run 1: attention LoRA r"}.get(key)
            r = c.get("lora_r") or int(re.match(r"run \d: attention LoRA r(\d+)", point(r_label)["label"]).group(1))
            if r_label:
                check(f"LoRA r{r}," in point(r_label)["label"], f"{key}: rank disagrees with the manifest")
            run.update({"r": r, "alpha": c.get("lora_alpha"), "epochs": c["num_train_epochs"],
                        "targets": c["lora_target_modules"], "lr": c["learning_rate"], "max_length": c["max_length"],
                        "grad_acc": c["gradient_accumulation_steps"], "seed": c["seed"], **train[key]})
        runs.append(run)
    R = {r["key"]: r for r in runs}

    # ---- checks against the manifest
    res = M["result"]
    check(R["base"]["mean"] == res["baseline"], f"base mean {R['base']['mean']} != result.baseline {res['baseline']}")
    check(R["experts"]["mean"] == res["value"], f"final mean {R['experts']['mean']} != result.value {res['value']}")
    check(res["repeats"] == len(SEEDS), "result.repeats is not the number of seeds")
    for s in SEEDS:
        p = point(f"final model, seed {s}" if s else "final model (expert LoRA r16 + o_proj, 4 epochs), seed 0")
        check((p["baseline"], p["value"]) == (R["base"]["seeds"][s], R["experts"]["seeds"][s]), f"seed {s} point")
    check(point("run 0: attention LoRA r16")["value"] == R["r16"]["mean"], "r16 mean")
    check(point("run 1: attention LoRA r64")["value"] == R["r64"]["mean"], "r64 mean")
    merged_mean = run_scores("expertos")[2]["total"]["media"]
    check(point("same adapter scored through the checkpoint")["value"] == merged_mean, "merged-at-save mean")
    lp = point("share of answers with the final answer line")
    check((lp["baseline"], lp["value"]) == (R["base"]["line"], R["experts"]["line"]), "final-line share")
    check(R["experts"]["seed"] == res["seed"], "training seed != result.seed")
    check(M["finetune"]["recipe"] == R["experts"]["config"], "finetune.recipe is not the final config")

    # ---- slices
    slices = {"topic": [], "type": []}
    for kind, items, field, plabel in (("topic", TOPICS, "por_tema", POINT_TOPIC), ("type", TYPES, "por_tipo", POINT_TYPE)):
        qfield = "tema" if kind == "topic" else "tipo"
        for k, name in items:
            n = sum(q[qfield] == k for q in Q)
            row = {"key": k, "label": name, "n": n}
            for rk in ("base", "experts"):
                sm = summaries[rk][field][k]
                row[rk] = {"seeds": sm["semillas"], "mean": sm["media"]}
            p = point(f"final model, {plabel[k]} ({n} q)")
            check((p["baseline"], p["value"]) == (row["base"]["mean"], row["experts"]["mean"]), f"slice {k}")
            slices[kind].append(row)
    S = {r["key"]: r for r in slices["topic"] + slices["type"]}

    # ---- question explorer
    questions, delta = [], {}
    for q in Q:
        item = {"id": q["id"], "topic": q["tema"], "type": q["tipo"], "q": q["pregunta"], "opts": q["opciones"],
                "ans": q["respuesta"], "art": q.get("articulo"), "url": q.get("url"), "src": q.get("fuente")}
        for rk in ("base", "experts"):
            item[rk] = [{"ok": bool(a[q["id"]]["correcta"]), "txt": a[q["id"]]["respuesta"],
                         "contra": contradictoria(q, a[q["id"]]["respuesta"])} for a in ans[rk]]
        delta[q["id"]] = sum(x["ok"] for x in item["experts"]) - sum(x["ok"] for x in item["base"])
        item["delta"] = delta[q["id"]]
        questions.append(item)
    qid_items = {i["id"]: i for i in questions}
    better = sum(d > 0 for d in delta.values())
    worse = sum(d < 0 for d in delta.values())
    lim = M["limitations"]
    m = find(r"(\d+) questions got worse while (\d+) got better", lim, "better/worse counts")
    check((int(m.group(1)), int(m.group(2))) == (worse, better), f"better/worse {better}/{worse} != manifest")
    up = sorted((i for i in delta if delta[i] > 0), key=lambda i: (-delta[i], i))
    down = sorted((i for i in delta if delta[i] < 0), key=lambda i: (delta[i], i))
    # an answer whose final lines contradict each other is never shown as an example of improvement
    contra = {i["id"] for i in questions if any(x["contra"] for x in i["base"] + i["experts"])}
    featured = {"better": [i for i in up if i not in contra][:4], "worse": down[:4],
                "asked": [i for i in ("EVAL-171", "EVAL-200") if i not in contra]}

    # ---- UVT values each model cites, against the DIAN values (eval answers)
    years = sorted((int(UVT_QUESTION.search(q["pregunta"]).group(1)), q) for q in Q if UVT_QUESTION.search(q["pregunta"]))
    check(len(years) == 3, "expected three UVT-value questions")
    uvt = {"years": [{"year": y, "real": q["respuesta"].lstrip("$"), "id": q["id"]} for y, q in years], "models": []}
    for key, _, _, label, short in RUNS:
        uvt["models"].append({"key": key, "label": short, "cells": [
            [{"val": cited_pesos(a[q["id"]]["respuesta"]), "ok": bool(a[q["id"]]["correcta"])} for a in ans[key]]
            for _, q in years]})
    # the prose describes the final model's pattern; stop if the data says otherwise
    fin = next(mm for mm in uvt["models"] if mm["key"] == "experts")["cells"]
    real = [y["real"] for y in uvt["years"]]
    check(all(c["ok"] for c in fin[0] + fin[2]), "final model no longer gets the first and last UVT year in every seed")
    check(all(c["val"] == real[2] and not c["ok"] for c in fin[1]), "final model no longer gives the next year's UVT for the middle year")
    base_figs = sum(c["val"] is not None for cell in uvt["models"][0]["cells"] for c in cell)

    # ---- the stricter rule: previous score and contradictory answers, checked against the manifest
    old = {}
    for key, folder in (("base", "base"), ("experts", "expertos-fusion")):
        rs = [json.loads((RES / f"{folder}-seed{s}" / "resultado.json").read_text(encoding="utf-8")) for s in SEEDS]
        check(all("accuracy_regla_anterior" in r for r in rs), f"{folder}: not regraded with recalificar.py")
        old[key] = {"seeds": [r["accuracy_regla_anterior"] for r in rs],
                    "mean": d4(Decimal(sum(int((Decimal(str(r["accuracy_regla_anterior"])) * r["n"]).quantize(Decimal(1), ROUND_HALF_UP))
                                       for r in rs)) / sum(r["n"] for r in rs)),  # back to correct counts, then the exact mean
                    "contra": [r["contradictorias"] for r in rs]}
    check(point("final model scored with the previous rule")["value"] == old["experts"]["mean"], "previous-rule point")
    check(old["base"]["seeds"] == R["base"]["seeds"], "the base model's score changed under the strict rule")
    n_contra = sum(old["experts"]["contra"])
    check(len(set(old["experts"]["contra"])) == 1, "contradictory answers are not the same count on every seed")
    contra_types = {i["type"] for i in questions for x in i["experts"] if x["contra"]}
    check(contra_types == {"calculo"} and sum(old["base"]["contra"]) == 0, "contradictory answers are no longer all calculations of the final model")
    m_r = find(r"(\d+) answers of the final model \((\d+) per seed, all calculations, none from the base model\)", lim, "rule change")
    check((int(m_r.group(1)), int(m_r.group(2))) == (n_contra, old["experts"]["contra"][0]), "contradictory counts disagree with limitations")
    m_o = find(r"Under the previous rule the final model scored ([\d.]+) \(([\d.]+) / ([\d.]+) / ([\d.]+)\)", lim, "previous-rule score")
    check([float(x) for x in m_o.groups()] == [old["experts"]["mean"], *old["experts"]["seeds"]], "previous-rule score in limitations")

    # the example quoted in the text: the first contradictory answer of the final model to EVAL-171
    ex = next(x for x in qid_items["EVAL-171"]["experts"] if x["contra"])
    ex_lines = [l.strip() for l in lineas_finales(ex["txt"])]

    # ---- numbers quoted from the manifest's own text
    desc, notes, cond = M["description"], M["notes"], res["conditions"]
    n_rows = int(find(r"The (\d+) training rows", desc, "row count").group(1))
    m = find(r"(\d+) of (\d+) rows\)", lim, "final-line rows")
    check(int(m.group(2)) == n_rows, "row counts disagree")
    m_t = find(r"(\d+) of ([\d,]+) tensors differ \(max ([\d.]+)\), (\d+) of them", lim, "fold tensors")
    m_s = find(r"in (\d+) of (\d+) smoke-test questions", lim, "smoke test")
    cnt = find(r"(\d+) questions: (\d+) IVA, (\d+) retención, (\d+) renta PN, (\d+) UVT; (\d+) figure, (\d+) multiple choice, "
               r"(\d+) calculation, (\d+) article", cond, "question counts").groups()
    mine = [len(Q)] + [S[k]["n"] for k, _ in TOPICS] + [S[k]["n"] for k in ("cifra", "opcion_multiple", "calculo", "articulo")]
    check([int(x) for x in cnt] == mine, "question counts disagree with result.conditions")
    samp = find(r"temperature ([\d.]+), top_p ([\d.]+), max_new_tokens (\d+)", cond, "sampling")
    usd = find(r"about (\d+) USD", M["partner"]["used"], "Modal spend").group(1)
    mins = find(r"about (\d+) minutes per model and seed", notes, "minutes per seed").group(1)
    excl = find(r"plus (\d+) manual exclusions", desc, "manual exclusions").group(1)
    rebuild = find(r"The training data is rebuilt with (.+)\.$", notes, "rebuild commands").group(1)
    rebuild = [c.strip() for c in re.split(r", (?=python )| and (?=python )", rebuild)]
    rev = find(r"revision ([0-9a-f]{40})", cond, "model revision").group(1)
    check(rev == yaml.safe_load((CT / "modal" / RUNS[3][2]).read_text(encoding="utf-8"))["model_revision"], "model revision")
    adapter_rev = find(r"--expert_adapter_revision ([0-9a-f]{40})", M["finetune"]["eval_command"], "adapter revision").group(1)
    peak = max(r["gpu_pico_gib"] for r in run_scores("expertos-fusion")[0])
    check(peak == max(json.loads((RES / f"expertos-fusion-seed{s}" / "resultado.json").read_text(encoding="utf-8"))["gpu_pico_gib"] for s in SEEDS), "peak")
    gen_model = M["finetune"]["generated_with"][0].split(": ", 1)
    resolutions = []
    for q in Q:
        mm = re.search(r"resolución de la DIAN de (\d{4}) que fijó el valor de la UVT aplicable para el año (\d{4})", q["pregunta"])
        if mm:
            resolutions.append((int(mm.group(1)), q["respuesta"].lstrip("0")))
    resolutions = sorted(set(resolutions))

    E, B = R["experts"], R["base"]
    V.update({
        "n_q": len(Q), "n_rows": num(n_rows), "n_excl": excl, "n_line_rows": m.group(1),
        "acc_base": pct(B["mean"]), "acc_final": pct(E["mean"]), "acc_r16": pct(R["r16"]["mean"]),
        "acc_r64": pct(R["r64"]["mean"]), "acc_merged": pct(merged_mean),
        "acc_base_raw": f"{B['mean']}", "acc_final_raw": f"{E['mean']}", "acc_merged_raw": f"{merged_mean}",
        "seed0": pct(E["seeds"][0]), "seed1": pct(E["seeds"][1]), "seed2": pct(E["seeds"][2]),
        "line_base": pct(B["line"]), "line_r16": pct(R["r16"]["line"]), "line_r64": pct(R["r64"]["line"]),
        "line_final": pct(E["line"], 0),
        "uvt_base": pct(S["uvt"]["base"]["mean"]), "uvt_final": pct(S["uvt"]["experts"]["mean"]),
        "art_base": pct(S["articulo"]["base"]["mean"]), "art_final": pct(S["articulo"]["experts"]["mean"]),
        "fig_base": pct(S["cifra"]["base"]["mean"]), "fig_final": pct(S["cifra"]["experts"]["mean"]),
        "om_base": pct(S["opcion_multiple"]["base"]["mean"]), "om_final": pct(S["opcion_multiple"]["experts"]["mean"]),
        "n_better": better, "n_worse": worse,
        "acc_old": pct(old["experts"]["mean"]), "acc_old_raw": f"{old['experts']['mean']}",
        "old_seeds": " / ".join(str(x) for x in old["experts"]["seeds"]),
        "ex_first": html.escape(ex_lines[0]), "ex_last": html.escape(ex_lines[-1]),
        "n_contra": n_contra, "contra_seed": old["experts"]["contra"][0],
        "calc_base": pct(S["calculo"]["base"]["mean"]), "calc_final": pct(S["calculo"]["experts"]["mean"]),
        "iva_base": pct(S["iva"]["base"]["mean"]), "iva_final": pct(S["iva"]["experts"]["mean"]),
        "train_s": f"{E['train_runtime_s']}", "train_s_r16": f"{R['r16']['train_runtime_s']}",
        "train_s_r64": f"{R['r64']['train_runtime_s']}", "steps": E["steps"], "epochs": int(E["epochs"]),
        "r": E["r"], "alpha": E["alpha"], "lr": f"{E['lr']:g}", "max_len": num(E["max_length"]), "grad_acc": E["grad_acc"],
        "seed_train": E["seed"], "r16_r": R["r16"]["r"], "r16_ep": int(R["r16"]["epochs"]), "r64_r": R["r64"]["r"],
        "r64_ep": int(R["r64"]["epochs"]),
        "temp": samp.group(1), "top_p": samp.group(2), "max_new": num(int(samp.group(3))),
        "smoke_hit": m_s.group(1), "smoke_n": m_s.group(2),
        "t_diff": m_t.group(1), "t_total": m_t.group(2), "t_max": m_t.group(3), "t_out": m_t.group(4),
        "usd": usd, "min_seed": mins, "gpu_peak": f"{peak}", "model_rev": rev, "adapter_rev": adapter_rev,
        "uvt_y0": uvt["years"][0]["year"], "uvt_y1": uvt["years"][1]["year"], "uvt_y2": uvt["years"][2]["year"],
        "uvt_v0": uvt["years"][0]["real"], "uvt_v1": uvt["years"][1]["real"], "uvt_v2": uvt["years"][2]["real"],
        "uvt_base_figs": base_figs, "uvt_cells": len(SEEDS) * 3,
        "resolutions": ", ".join(f"{n}/{y}" for y, n in resolutions),
        "gen_service": gen_model[0], "gen_model": gen_model[1],
        "eval_command": html.escape(M["finetune"]["eval_command"]),
        "train_command": html.escape(M["finetune"]["command"]),
        "rebuild": html.escape("\n".join(rebuild)),
        "adapter": M["finetune"]["checkpoint"], "dataset": M["finetune"]["dataset"],
        "agents": "; ".join(f"{a['name']} ({a['model']})" for a in M["agents"]),
    })
    for kind in ("topic", "type"):
        for r in slices[kind]:
            V[f"n_{r['key']}"] = r["n"]

    # ---- the runs table, rendered in the page so it reads without JavaScript
    rows = []
    for r in runs:
        t = f"{r['train_runtime_s']} s, {r['steps']} steps" if "train_runtime_s" in r else "–"
        rows.append(f"<tr><th scope=\"row\">{html.escape(r['label'])}</th><td>{t}</td>"
                    + "".join(f"<td>{x}</td>" for x in r["seeds"]) + f"<td><strong>{r['mean']}</strong></td><td>{pct(r['line'])}</td></tr>")
    V["runs_rows"] = "\n".join(rows)
    srows = []
    for kind, title in (("topic", "Topic"), ("type", "Type")):
        for r in slices[kind]:
            srows.append(f"<tr><th scope=\"row\">{title}: {r['label']} ({r['n']})</th><td>{r['base']['mean']}</td>"
                         f"<td>{r['experts']['mean']}</td></tr>")
    V["slice_rows"] = "\n".join(srows)

    data = {"runs": runs, "merged_mean": merged_mean, "slices": slices, "questions": questions,
            "featured": featured, "uvt": uvt, "topics": TOPICS, "types": TYPES, "seeds": list(SEEDS),
            "source": {"manifest": str(mpath.relative_to(mpath.parents[1])).replace("\\", "/"),
                       "results": "colombia_tax/resultados"}}
    (AQUI / "data.js").write_text("window.CT=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n",
                                  encoding="utf-8", newline="\n")

    tpl = (AQUI / "index.template.html").read_text(encoding="utf-8")
    used = set(re.findall(r"\{\{(\w+)\}\}", tpl))
    missing = used - set(V)
    check(not missing, f"template keys without a value: {sorted(missing)}")
    page = re.sub(r"\{\{(\w+)\}\}", lambda mm: str(V[mm.group(1)]), tpl)
    check("{{" not in page, "unfilled placeholder left")
    (AQUI / "index.html").write_text(page, encoding="utf-8", newline="\n")
    print(json.dumps({"index.html_kb": round(len(page.encode()) / 1024, 1),
                      "data.js_kb": round((AQUI / "data.js").stat().st_size / 1024, 1),
                      "checked_against": data["source"]["manifest"], "better": better, "worse": worse,
                      "featured": featured, "unused_values": sorted(set(V) - used)}))


if __name__ == "__main__":
    main()
