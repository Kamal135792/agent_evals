# GPT-6 Luna follow-up results

Completed: 2026-12-03. Benchmark: the same 50 SWE-bench Verified tasks in each run. Score is the number of tasks with reward 1.0; agent process errors count as unsuccessful trials for the pass rate and are also reported separately.

| Condition | Model order | Passed | Rate | Agent errors |
|---|---|---:|---:|---:|
| Single-agent baseline | GPT-6 Luna | 20/50 | 40% | 0 |
| Model-diverse Pair 0 | GPT-6 Luna implementer → GPT-5.6 Luna reviewer | 19/50 | 38% | 2 |
| Model-diverse Pair 1 | GPT-5.6 Luna implementer → GPT-6 Luna reviewer | 20/50 | 40% | 2 |
| Homogeneous role pair | GPT-6 Luna implementer → GPT-6 Luna reviewer | 18/50 | 36% | 1 |
| Homogeneous four-stage pipeline | GPT-6 Luna planner → implementer → tester → fixer | 15/50 | 30% | 0 |

Pair 1 is complete (50/50, 0 running, 0 pending). Its final score matches the GPT-6 Luna single-agent baseline and is one task / two percentage points above Pair 0. This small one-run comparison does not establish a reliable benefit from reversing model order.

Pair 0 agent exceptions occurred on `matplotlib__matplotlib-25332` and `matplotlib__matplotlib-26291`. Pair 1 exceptions occurred on `matplotlib__matplotlib-20826` and `pylint-dev__pylint-4551`; both were `NonZeroAgentExitError` from the local agent process. In the first Pair 1 exception, the agent stopped after a model response failed JSON parsing (`Unterminated string`). These are agent execution errors, distinct from test-reward failures; no trial was left running at completion.

Configuration direction was verified from the saved trial configs: Pair 0 used GPT-6 Luna as model A and GPT-5.6 Luna as model B; Pair 1 reversed that order. Both conditions used the `model_diverse` condition and the `implementer_reviewer` profile.

Interpretation: Pair 1 did not exceed the single-agent pass rate, and both paired runs had two agent errors versus none for the baseline. Keep the result descriptive; repeated runs and a controlled token-use comparison would be needed for stronger claims.

## GPT-6-only workflow comparison

Completed 2026-12-03. Both added runs used the same 50 SWE-bench Verified task IDs, GPT-6 Luna for every agent role, one attempt, no retries, one concurrent Docker trial, and the same configured 50,000 reported-token cap. The homogeneous pair used the `implementer_reviewer` profile. The four-stage run used the `planner_pipeline` condition, executing planner → implementer → tester → fixer when the tester found issues. Scores count reward-1 trials over all 50; an agent exception is also counted as an unsuccessful trial.

| Condition | Passed | Rate | Agent exceptions | Median last reported token count* |
|---|---:|---:|---:|---:|
| GPT-6 Luna single-agent baseline | 20/50 | 40% | 0 | not recorded in this summary |
| Homogeneous implementer → reviewer | 18/50 | 36% | 1 | 43,092 (49 task logs contained a count) |
| Homogeneous planner → implementer → tester → fixer | 15/50 | 30% | 0 | 45,403 (50 task logs contained a count) |

*The token figures are the median of the last “reported tokens” count present in each trial's agent stdout, not authoritative API billing totals. Both multi-agent conditions shared the same 50,000-token cap; these observed counts suggest the four-stage pipeline generally spent more of its allowance. Harbor's aggregate result files do not contain token totals or cost fields.

The implementer/reviewer condition scored 2/50 (4 percentage points) below the single-agent baseline. The four-stage workflow scored 5/50 (10 points) below baseline and 3/50 (6 points) below the two-agent condition. The four-stage workflow had no agent-process exceptions, while one two-agent trial (`astropy__astropy-13236`) raised `NonZeroAgentExitError`. These single runs do not establish that role diversity caused the score differences; task-level randomness, implementation details, and the higher observed token use in the four-stage workflow are relevant limitations. Results are descriptive pending repeated runs.

Task-level comparison: of the two-agent condition's 18 solved tasks and the four-stage condition's 15 solved tasks, 12 tasks were solved by both, 6 only by the two-agent condition, and 3 only by the four-stage condition. Against the single-agent baseline's 20 solved tasks, the pair shared 14 solves (6 pair-only, 4 baseline-only), while the four-stage workflow shared 12 (3 pipeline-only, 8 baseline-only). Thus the score difference reflects both regressions and task-specific gains, not a strict subset relationship.

## GPT-6 Luna implementer/reviewer repeat

Repeat 2 completed on the same 50 SWE-bench Verified task IDs with GPT-6 Luna for both roles, one attempt, no retries, one concurrent trial, and a 50,000 reported-token cap. It passed 17/50 (34%) and had two `NonZeroAgentExitCodeError` exceptions, on `sympy__sympy-18211` and `pallets__flask-5014`. Compared with the first GPT-6-only implementer/reviewer run (18/50, 36%, one exception), the repeat was one pass lower; two runs are not enough to support a reliable difference.

## GPT-6 Luna four-role pipeline repeat

Repeat 2 completed on the same 50 SWE-bench Verified task IDs with GPT-6 Luna in all roles, one attempt, no retries, one concurrent trial, and a 50,000 reported-token cap. The planner → implementer → tester → fixer pipeline passed 11/50 (22%), with two `NonZeroAgentExitCodeError` exceptions on `pydata__xarray-4356` and `pytest-dev__pytest-5631`. The other 37 trials completed but did not pass the benchmark tests. Compared with the first four-role run (15/50, 30%, no agent exceptions), repeat 2 passed four fewer tasks. Across the two runs, the pipeline passed 26/100 trials (26%) and had two agent exceptions. The single-agent GPT-6 Luna baseline scored 20/50 (40%); the GPT-6 Luna implementer/reviewer runs scored 18/50 (36%) and 17/50 (34%). These descriptive repeats do not show an improvement from adding the four-stage workflow; task-level randomness and the pipeline's extra model calls remain relevant limitations.

## Token-log coverage for GPT-6 follow-ups

The figures below are medians of the final `reported tokens` value found in each task's agent stdout. They are included as rough logged usage indicators only; they are not complete cumulative input/output totals, provider-reported usage, or billing costs. Logs without a reported count are omitted from the median.

| Run | Median last reported count | Logs with a count |
|---|---:|---:|
| Single-agent GPT-6 Luna baseline | 43,550 | 34/50 |
| Model-diverse Pair 0 | 42,693 | 48/50 |
| Model-diverse Pair 1 | 44,351 | 48/50 |
| Homogeneous implementer/reviewer, run 1 | 43,092 | 49/50 |
| Homogeneous implementer/reviewer, repeat 2 | 42,812 | 48/50 |
| Four-role pipeline, run 1 | 45,403 | 50/50 |
| Four-role pipeline, repeat 2 | 45,636 | 48/50 |

The GPT-6 follow-up result summaries do not contain authoritative cumulative API input/output token counts or cost totals. These log medians must not be used as exact spend or as proof that runs consumed an equal token budget.
