# SWE-bench Verified development diversity pilot

Run date: 2026-12-01. Dataset: frozen five-task SWE-bench Verified development split.
Each condition/order has one attempt per task (40 completed trials total). Each trial used the two-stage workflow; the cumulative reported token cap was 50,000.

| Condition | Pair | Model order | Passes | Median total tokens | Median agent seconds | Exceptions |
|---|---:|---|---:|---:|---:|---:|
| combined | 0 | A/B | 1/5 (20%) | 45031 | 27.4 | 0 |
| combined | 1 | B/A | 2/5 (40%) | 44184 | 33.8 | 0 |
| homogeneous | 0 | A/A | 1/5 (20%) | 41801 | 26.9 | 0 |
| homogeneous | 1 | B/B | 1/5 (20%) | 45115 | 24.3 | 0 |
| model_diverse | 0 | A/B | 2/5 (40%) | 44744 | 26.2 | 0 |
| model_diverse | 1 | B/A | 2/5 (40%) | 36734 | 20.7 | 0 |
| role_diverse | 0 | A/A | 1/5 (20%) | 41053 | 27.4 | 0 |
| role_diverse | 1 | B/B | 1/5 (20%) | 39589 | 22.9 | 0 |

## Condition totals across both pair orders

| Condition | Passes | Rate | Median total tokens/task | Max tokens/task | Exceptions |
|---|---:|---:|---:|---:|---:|
| combined | 3/10 | 30% | 44608 | 47202 | 0 |
| homogeneous | 2/10 | 20% | 42134 | 45784 | 0 |
| model_diverse | 4/10 | 40% | 42973 | 48812 | 0 |
| role_diverse | 2/10 | 20% | 40392 | 46730 | 0 |

## Interpretation

These are development-pilot results used to check orchestration and inform debugging. They are not held-out results and do not establish the research hypothesis. The homogeneous baseline here is the two-agent condition, not the earlier single-agent baseline.

An initial homogeneous A/A attempt was stopped after the first implementer stage consumed nearly the full 50,000-token allowance. The runner was changed to cap the first stage at half the total allowance and reserve the remainder for stage two. That incomplete job is excluded from the 40-trial CSV; the rerun completed both stages on all five tasks.

No Harbor exceptions occurred in the completed matrix. All 40 reported task totals were within 50,000 tokens. The per-task records, including rewards, token counts, timings, condition, pair order, and observed stage models, are in `swebench_development_diversity_results.csv`.
