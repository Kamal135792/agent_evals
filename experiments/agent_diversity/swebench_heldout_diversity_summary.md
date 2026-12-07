# SWE-bench Verified held-out diversity results

Run date: 2026-12-02. Frozen split: 15 held-out tasks. Each of four conditions ran once per task, sequentially, with no automatic retries and a 50,000-token per-run cap. The four conditions used pair 0 only: homogeneous and role-diverse A/A; model-diverse and combined A/B. Model A was `openai/gpt-5.6-luna`; model B was `openai/gpt-5.6-terra`.

## Results

| System / condition | Passed | Exceptions | Median total tokens/task | Median agent-execution seconds |
|---|---:|---:|---:|---:|
| Single-agent baseline | 6/15 (40.0%) | 0 | 35,694 | — |
| homogeneous | 4/15 (26.7%) | 1 | 41,026 | 24.6 |
| role diverse | 6/15 (40.0%) | 1 | 40,678 | 24.2 |
| model diverse | 7/15 (46.7%) | 1 | 40,725 | 27.9 |
| combined | 6/15 (40.0%) | 1 | 41,200 | 32.9 |

Every condition had one agent exception. The homogeneous, role-diverse, and combined conditions each had one `NonZeroAgentExitCodeError`; model-diverse had one `UnicodeEncodeError`. Exceptions count as unsuccessful tasks in the 15-task denominator. The model-diverse run therefore had 7 passes, 7 verifier failures, and 1 exception.

## Interpretation against the pre-set target

The frozen protocol target was met in this first-pass sample: combined scored 6/15 (40.0%) versus homogeneous 4/15 (26.7%), a +13.3 percentage-point difference. Combined median usage was 41,200 tokens/task, 100.42% of homogeneous, below the 110% ceiling (45,129 tokens). Against the earlier single-agent baseline, however, combined had the same 40.0% success rate and used 15.4% more median tokens (41,200 vs 35,694), so it did not meet the original goal of improving success while staying within 10% of that single-agent token baseline.

Model-diverse had the highest observed pass rate at 7/15 (46.7%); this is +6.7 points versus the single-agent baseline (6/15, 40.0%). Role-diverse scored 6/15 (40.0%), and combined scored 6/15 (40.0%). These results do not establish that model diversity is a reliable winner: each condition has only one attempt per task.

## Limits and run notes

- This is one attempt per condition and task, so pass-rate differences are descriptive and uncertainty is high. There is no repeated-run estimate of reliability or correlated error rates.
- Only pair 0 was evaluated in the held-out first pass. The model assignment position was therefore not counterbalanced (A/A for same-model conditions; A/B for mixed-model conditions).
- Median agent-execution seconds for the four diversity conditions are from the trial records and exclude much of Docker setup and verifier time. The baseline duration uses the older baseline record, so it is omitted from the same-condition comparison. Full Harbor job runtimes were 25m06s (homogeneous), 21m42s (role-diverse), 21m54s (model-diverse), and 1h13m32s (combined).
- The results are held-out and must not be used to tune the prompts or workflow before reporting this comparison.

Detailed rows, including task rewards, exception types, stage models, tokens, and durations: [`swebench_heldout_diversity_results.csv`](swebench_heldout_diversity_results.csv). The exact job configs are in [`heldout_configs/`](heldout_configs/).
