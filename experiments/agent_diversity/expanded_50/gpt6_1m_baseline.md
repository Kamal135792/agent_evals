# GPT-6 1M SWE-bench baseline

Job: `gpt6-1m-single-baseline-r1`

- Benchmark: SWE-bench Verified, 50 fixed tasks
- Agent/model: single KamalV agent, `openai/gpt-6-luna`
- Per-task cumulative token ceiling: 1,000,000 reported input + output tokens
- Concurrency: 3 trials
- Harbor runtime: 39m 54s
- Successes: 30/50 (60%); failures: 20/50
- API exceptions: 1, specifically one provider rate-limit error (`mwaskom__seaborn-3187`)
- Explicit cap stops: 0
- Reported input tokens: 4,851,791
- Reported output tokens: 146,694
- Input + output total: 4,998,485
- Cached input tokens (subset of input; do not add again): 4,269,422
- Billing cost: not reported by Harbor
- Agent reported missing local test dependencies in
13
 trials; verifier output was used for score, so those messages are not treated as verifier failures.

Per-task outcomes and token metrics are in `gpt6_1m_baseline_trials.csv`. Full Harbor artifacts: `gpt6_1m_jobs/gpt6-1m-single-baseline-r1`.
