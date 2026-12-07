# Final GPT-6 SWE-bench Verified matrix (1M per-task token ceiling)

All conditions used the same fixed 50-task SWE-bench Verified subset. Scores are verifier pass counts; tokens are aggregate input + output and cached tokens are included in input, not added again. Multi-agent conditions used the same per-task ceiling; the aggregate token totals naturally exceed 1M because the ceiling applies per task, not per run.

| Condition | Passed / 50 | Input + output tokens | Cap stops |
|---|---:|---:|---:|
| Single-agent GPT-6 Luna baseline | 30 (60%) | 4,998,485 | 0 |
| Two homogeneous GPT-6 Luna agents | 33 (66%) | 10,092,532 | 0 |
| Model-diverse GPT-6 → GPT-5.6 Luna | 35 (70%) | 10,035,763 | 0 |
| Model-diverse GPT-5.6 Luna → GPT-6 | 37 (74%) | 10,613,839 | 0 |
| Same-model implementer → reviewer (GPT-6) | 37 (74%) | 13,528,351 | 0 |
| Four-role planner/implementer/tester/fixer (GPT-6) | 34 (68%) | 15,890,797 | 1 |
| Combined roles + models, GPT-6 → GPT-5.6 Luna | 35 (70%) | 10,809,569 | 0 |
| Combined roles + models, GPT-5.6 Luna → GPT-6 | 36 (72%) | 13,357,048 | 0 |

The one explicit cap stop was `django__django-12708` in the four-role pipeline. The single-agent baseline had one provider rate-limit exception on `mwaskom__seaborn-3187`; its later one-task retry completed without an API exception, used 186,916 input + output tokens, and still failed verifier tests. That retry is reported separately and does not replace the original 50-task baseline score.

Per-task CSVs are saved alongside this summary: `gpt6_1m_baseline_trials.csv`, `gpt6_1m_homogeneous_c4_pilot_trials.csv`, `gpt6_1m_model_diverse_gpt6_to_gpt56_c4_trials.csv`, `gpt6_1m_model_diverse_gpt56_to_gpt6_c4_trials.csv`, `gpt6_1m_role_diverse_implementer_reviewer_c4_trials.csv`, `gpt6_1m_four_role_pipeline_c4_trials.csv`, `gpt6_1m_combined_gpt6_to_gpt56_c4_trials.csv`, and `gpt6_1m_combined_gpt56_to_gpt6_c4_trials.csv`.
