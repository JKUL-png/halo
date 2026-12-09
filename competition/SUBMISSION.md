# Submission

<!-- One page at most. This file says in words what submission.yaml says in fields, so keep the two in step:
update this file in the same commit as the manifest, and state no number here that the manifest does not hold. -->

## Track

- Track: ft-inkling
- Model: thinkingmachines/Inkling-2-Mini
- Category (optimization tracks): <!-- data-processing | tokenization | sft-step-time | async-rl | weight-sync | other -->
- Reference row (optimization tracks): <!-- the row ID, the same value as extra.reference_row in submission.yaml -->
- Best-use tracks: modal
- Team lead: @JKUL-png
- Branch of the public fork that holds the final code: work
- Write-up: https://huggingface.co/spaces/JKU7/colombia-tax-halo-writeup
- Post on X: https://x.com/JKUL_/status/2130494823178395972
- Trajectories: https://huggingface.co/datasets/JKU7/colombia-tax-halo-trajectories

## What changed and why

LoRA SFT of Inkling-2-Mini with Halo so it explains Colombian tax rules (IVA, retención en la fuente, renta de personas naturales, UVT 2024-2026) in Spanish and cites the Estatuto Tributario article. The 618 training rows come from `colombia_tax/gen`, which builds them from the public ET text and the DIAN UVT resolutions and computes every derived figure in code; rows that duplicate or nearly duplicate the 150 eval questions are removed. The final model trains Halo's native grouped LoRA on the MoE experts (`gate_up_proj`, `down_proj`) plus `o_proj`, r16, 4 epochs (`colombia_tax/modal/inkling2-mini-colombia-expertos.yaml`). Attention-only LoRA (r16 for 3 epochs, r64 for 4) did not move the score; expert LoRA did. The gain is in recalling figures, article numbers and UVT values; calculations got worse than the base and IVA ended slightly below it.

## Result

Accuracy on 150 Colombian tax questions (fraction correct): **0.3267 → 0.4044**, mean of 3 eval seeds, one H200,
thinkingmachines/Inkling-2-Mini at revision fcd43a42, training seed 42, sampled decoding (temperature 0.7, top_p 0.95,
1,024 new tokens), answers without a thinking block. The final model is scored as the eval command runs it (adapter folded in memory). An answer whose Respuesta final lines contradict each other counts as wrong, for every model.

- Final model, seeds 0 / 1 / 2: 0.3333 → 0.3867, 0.3133 → 0.42, 0.3333 → 0.4067
- Same adapter through the checkpoint merged at save time: 0.3267 → 0.4022
- Final model with the previous rule (last final line only): 0.3267 → 0.4244
- Run 0, attention LoRA r16, 3 epochs: 0.3267 → 0.3333
- Run 1, attention LoRA r64, 4 epochs, final-answer line in the data: 0.3267 → 0.2933 (worse)
- Final model by topic: IVA 0.3472 → 0.3403 (worse), retención 0.246 → 0.3175, renta PN 0.4031 → 0.5039, UVT 0.2745 → 0.549
- Final model by type: figure 0.1144 → 0.2537, calculation 0.2593 → 0.2222 (worse), multiple choice 0.8333 → 0.825 (worse), article 0.0625 → 0.2917
- Answers with the final answer line: 0.9556 → 1.0

## How to reproduce

```bash
python colombia_tax/eval/evaluar.py --with_base --expert_adapter JKU7/Inkling-2-Mini-colombia-tax-expert-lora --expert_adapter_revision 43a121d9ddd8e4f427f787a820b61a22fe56cab4 --output_dir /tmp/ct_eval
```

It scores the base model and ours with eval seeds 0, 1, 2 and writes `resumen.json` with baseline and value (`SEED`/`SEEDS` in the environment or `--seeds` pick other seeds; without `--expert_adapter` it scores the base only). Training:
`halo launch sft colombia_tax/modal/inkling2-mini-colombia-expertos.yaml -n 1 --report_to=none --output_dir=/tmp/ct_run/expertos`.

One H200 (peak 56.9 GiB of GPU memory). About 16 minutes for one seed of our model from a cold start (`run.command`). A cold rerun of the full eval command on 2026-12-08, with no token and an empty cache, took 67 minutes for base and ours with 3 seeds each and reproduced every per-seed score (0.3333 / 0.3133 / 0.3333 and 0.3867 / 0.42 / 0.4067).

## What it builds on

Nothing beyond Halo and the base model. Third-party materials: the Estatuto Tributario text (Secretaría del Senado) and the DIAN UVT resolutions; training text written by deepseek-v4.1-flash-fast (MIT) on Refuseless.

## Limits

The final run changes two things against the attention-only runs (expert LoRA added, attention LoRA on `o_proj` only), so the gain is not the experts' alone. Calculations and IVA got worse and multiple choice did not improve. The grading rule was made stricter after reviewing the answers. The grader first read only the last `Respuesta final` line, and 9 answers of the final model (3 per seed, all calculations, none from the base model) opened with a wrong final answer and closed with the right one. Since 2026-12-06 an answer whose final lines contradict each other counts as wrong, for every model alike; colombia_tax/eval/recalificar.py regraded the saved answers with no new generation. Under the previous rule the final model scored 0.4244 (0.4067 / 0.44 / 0.4267); the base model did not change. PEFT cannot load the expert adapter; the eval command adds its deltas to the base in memory with Halo's fold arithmetic; this is not bit-identical to the checkpoint merged at save time (0.4044 against 0.4022). Answers are measured without a thinking block. Only the topics above; not professional tax advice. No general regression benchmark was run.

## Acknowledgment

<!-- Filled once per participant, after reading the Competition Terms and the README of this branch. -->

- Rules read and accepted by: @JKUL-png, 2026-12-02
