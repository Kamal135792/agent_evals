# Four-role pipeline experiment results (2026-12-03)

The planner → implementer → tester → fixer follow-up ran on the same 50 SWE-bench Verified tasks as the expanded factorial matrix. Pair 0 assigned Luna, Terra, Luna, Terra to those roles; Pair 1 reversed the assignment to Terra, Luna, Terra, Luna. Both configurations used one attempt, no retries, one concurrent Docker task, and the shared 50,000 reported-token cap per task. The fixer ran only when the tester did not return `VERDICT: PASS`.

## Results

| Run | Passes | Agent exceptions | Mean reported tokens per task | Mean agent execution time per task |
| --- | ---: | ---: | ---: | ---: |
| Single-agent baseline (Luna) | 12/50 (24%) | 2 | 20,713 | 17 s |
| Homogeneous Pair 0 (Luna/Luna) | 17/50 (34%) | 1 | 42,369 | 28 s |
| Homogeneous Pair 1 (Terra/Terra) | 16/50 (32%) | 2 | 40,958 | 24 s |
| Model-diverse Pair 0 (Luna/Terra) | 18/50 (36%) | 2 | 42,440 | 26 s |
| Model-diverse Pair 1 (Terra/Luna) | 19/50 (38%) | 2 | 42,280 | 26 s |
| Role-diverse Pair 0 (Luna; implementer/reviewer) | 18/50 (36%) | 1 | 42,342 | 25 s |
| Role-diverse Pair 1 (Terra; implementer/reviewer) | 16/50 (32%) | 2 | 40,423 | 26 s |
| Combined Pair 0 (Luna/Terra; implementer/reviewer) | 14/50 (28%) | 4 | 39,229 | 25 s |
| Combined Pair 1 (Terra/Luna; implementer/reviewer) | 17/50 (34%) | 0 | 42,612 | 26 s |
| Four-role Pair 0 (Luna/Terra/Luna/Terra) | 13/50 (26%) | 4 | 39,767 | 33 s |
| Four-role Pair 1 (Terra/Luna/Terra/Luna) | 14/50 (28%) | 0 | 41,156 | 32 s |

Each four-role job took about 1 hour 11 minutes wall-clock. Mean agent execution time excludes environment setup and verifier time. Reported token totals are collected from the agent result or trajectory for all 50 trials.

Pair 0 and Pair 1 both passed 7 tasks; Pair 0 alone passed 6; Pair 1 alone passed 7; neither passed 30. Relative to the baseline, Pair 0 alone passed 8 tasks while the baseline alone passed 7; Pair 1 alone passed 10 while the baseline alone passed 8. Exact paired binomial tests were not significant (Pair 0 vs. Pair 1: p=1.00; Pair 0 vs. baseline: p=1.00; Pair 1 vs. baseline: p≈0.815). These are descriptive results from one attempt per task, not evidence of a reliable improvement.

The four-role pipeline did not beat the best result from the eight-condition matrix: model-diverse Pair 1 scored 19/50 (38%). Four-role Pair 1 scored 14/50 (28%) and Pair 0 scored 13/50 (26%). Against the single-agent baseline, both role pipelines gained only 1–2 passing tasks. Their average realized token usage was about 1.9–2.0 times the baseline average, even though the configured per-task maximum was the same 50,000-token cap. They therefore did not meet the original target of keeping actual token usage within 10% of baseline.

## Implementation and validity notes

The pipeline is implemented in `../../../../590_agents/src/agents590/diversity_agent.py`. The planner writes a plan without editing; the implementer receives it; the tester independently checks the diff and tests; the fixer receives tester findings only when the tester does not return PASS. Pair 1 reverses the model assigned to each role.

The initial planner received a 6,250-token cumulative allowance before later stages. On six long-prompt tasks—Matplotlib-26113, Matplotlib-26291, xarray-4687, Pylint-7080, Pytest-5787, and Sphinx-10449—the estimated planner input did not fit, so the planner made no model request. This happened in both pairs. The downstream stages still ran, but those 12 trials did not receive a model-generated plan. A higher-allowance rerun was completed afterward; results follow.

## Higher planner allowance rerun

The higher-allowance implementation gives the planner a cumulative allowance of half the shared 50,000-token cap (25,000 tokens); the implementer may use up to 40,000 cumulative tokens and the tester up to the full 50,000. The fixer remains conditional on a non-PASS tester verdict and uses any budget left. Both pairs ran on the same 50 tasks, with one attempt, no retries, and one concurrent task.

| Condition | Passes | Agent errors | Mean tokens/trial | Previous passes | Previous mean tokens |
| --- | ---: | ---: | ---: | ---: | ---: |
| Higher allowance Pair 0 (Luna/Terra/Luna/Terra) | 7/50 (14%) | 3 | 42,668 | 13/50 (26%) | 39,767 |
| Higher allowance Pair 1 (Terra/Luna/Terra/Luna) | 9/50 (18%) | 4 | 43,474 | 14/50 (28%) | 41,156 |

The planner ran on all six previously blocked long-prompt tasks in both pairs (12/12), resolving the omitted-planner limitation. However, task success fell versus the first planner-pipeline run: Pair 0 lost seven prior passes and gained one; Pair 1 lost eight and gained three. Mean token use rose by about 7.3% for Pair 0 and 5.6% for Pair 1, while remaining under the 50,000-token cap. Therefore, additional planner headroom fixed planner coverage but did not improve aggregate success in this run. There were seven agent-execution errors across the two pairs; the recorded exception type was `NonZeroAgentExitCodeError`.

The normalized 100-trial data is in `planner_pipeline_higher_allowance_results.csv`, and pair-level aggregates are in `planner_pipeline_higher_allowance_summary.csv`. The new jobs are in `../../../ppha_jobs/ppha-p0/` and `../../../ppha_jobs/ppha-p1/`; the short-path configs used are `planner_pipeline_higher_allowance_configs/pair0-short.json` and `pair1-short.json`. The experiment-wide `results_all_conditions.csv` now includes these 100 additional trials (650 total).

The task list combines 15 previously evaluated instances and 35 additional instances; it is not an entirely untouched held-out set. See `dataset_manifest.json` for exclusions and replacements.

## Artifacts

- `planner_pipeline_configs/`: frozen Pair 0 and Pair 1 configs.
- `planner_pipeline_jobs/`: full Harbor job outputs and per-task trajectories.
- `planner_pipeline_pair0_results.csv`, `planner_pipeline_pair1_results.csv`: normalized trial-level data.
- `planner_pipeline_task_comparison.csv`: task-by-task pass and exception outcomes alongside the baseline.
- `results_all_conditions.csv`: all 11 runs, 550 trial rows.
