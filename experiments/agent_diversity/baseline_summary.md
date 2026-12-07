# Frozen current-agent baseline

Run date: 2026-11-28

Agent: `kamalv_agent`
Model: `openai/gpt-5.6-luna`
Attempts per task: 1
Concurrent trials per job: 1
Maximum reported input plus output tokens per trial: 50,000
Maximum output tokens per response: 4,096

The normalized trial data is in [`baseline_results.csv`](baseline_results.csv). All 49 trials
completed without a Harbor exception, and the largest reported total was 46,313 tokens.

| Benchmark | Split | Passed | Success rate | Median tokens | Median duration |
| --- | --- | ---: | ---: | ---: | ---: |
| Course tasks | Development | 8/8 | 100.0% | 2,794 | 69.6 s |
| Course tasks | Held-out | 19/21 | 90.5% | 1,488 | 64.5 s |
| SWE-bench Verified | Development | 2/5 | 40.0% | 39,156 | 144.5 s |
| SWE-bench Verified | Held-out | 6/15 | 40.0% | 35,694 | 84.3 s |

Harbor jobs used for the frozen baseline:

- `course-baseline-development-frozen`
- `course-baseline-held-out-frozen`
- `swebench-baseline-development-frozen`
- `swebench-baseline-held-out-frozen`

## Failed tasks

Course held-out:

- `lucasdmo_rebase_conflicts`
- `mmines_move_file`

SWE-bench development:

- `django__django-14170`
- `django__django-16263`
- `sphinx-doc__sphinx-9461`

SWE-bench held-out:

- `astropy__astropy-12907`
- `django__django-11138`
- `django__django-13810`
- `mwaskom__seaborn-3069`
- `pydata__xarray-7393`
- `pylint-dev__pylint-6903`
- `sphinx-doc__sphinx-10449`
- `sympy__sympy-13852`
- `sympy__sympy-15599`
