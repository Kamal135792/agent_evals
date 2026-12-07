## Expanded study setup (2026-12-02)

The original 15-task result remains unchanged. The expanded held-out list has
50 SWE-bench Verified instances: the 15 previously evaluated cases plus 35 new
cases. Oracle validation found four invalid new cases: three `requests` tasks
that repeatedly failed on external-service rate limits/TLS and one `sympy` task
whose reference patch did not apply. Those four were replaced with tasks that
all passed oracle validation. The exclusions and replacements are recorded in
`dataset_manifest.json`. Report the 15 known cases separately from the 35 new
cases; do not present the aggregate as a wholly untouched held-out sample.

The full comparison uses the existing four factorial conditions and both model
orders (eight configs under `configs/`). The single-agent Luna baseline and all
eight matrix jobs are complete. Each config used one attempt, no retries, one
concurrent trial, and the diversity agent's shared 50,000-token run cap. The
baseline and matrix together represent 450 task runs.

Three two-agent role profiles are available: implementer/reviewer (used in the
matrix), implementer/test engineer, and implementer/edge-case reviewer. Their
pilot configs are under `role_pilot_configs/`. The four-role planner →
implementer → tester → fixer experiment has also completed for both Luna/Terra
model orders. A higher planner allowance rerun also completed both pairs: the
planner ran on all six previously blocked long-prompt tasks, but overall pass
rates were lower than the initial pipeline run. Results, task overlap, and
token use are recorded in [`planner_pipeline_results.md`](planner_pipeline_results.md).

The deployment API does not expose a model catalog at `/openai/v1/models` (HTTP
404). GPT-6 Luna has since passed provider and benchmark runs in the
[`gpt6_luna_followup_results.md`](gpt6_luna_followup_results.md) comparison;
other aliases such as Sol or a weaker model still need a provider smoke test.

Oracle validation is complete for the current 50-task list: all 50 reference
solutions passed, including 4/4 replacement tasks. The original validation job
scored 46/50; the four exclusions were retried or diagnosed before replacement.
The result CSVs are `results_all_conditions.csv` (all 550 trials) and the paired
pipeline files linked from `planner_pipeline_results.md`.

The GPT-6 Luna implementer→reviewer repeat 2 has completed (17/50, 34%, two agent exceptions), close to the first GPT-6-only pair run (18/50, 36%, one exception). The second GPT-6-only four-role pipeline repeat has also completed (11/50, 22%, two agent exceptions), compared with 15/50 (30%) on its first run. Both repeats and their task/error details are recorded in `gpt6_luna_followup_results.md`.
