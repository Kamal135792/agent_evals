"""Keep normalized Harbor rows useful for diversity comparisons."""

import json
from pathlib import Path

from experiments.agent_diversity.collect_results import _trial_row


def test_trial_row_reads_diversity_metadata_and_atif_metrics(tmp_path: Path) -> None:
    trial = tmp_path / "pilot" / "example__task__abc123"
    (trial / "agent").mkdir(parents=True)
    result_path = trial / "result.json"
    result_path.write_text(
        json.dumps(
            {
                "task_name": "local/example__task",
                "config": {
                    "agent": {
                        "model_name": "openai/model-a",
                        "kwargs": {"agent": "diversity_agent"},
                        "env": {
                            "AGENTS590_DIVERSITY_CONDITION": "combined",
                            "AGENTS590_DIVERSITY_PAIR": "1",
                            "AGENTS590_ROLE_PROFILE": "implementer_test_engineer",
                        },
                    }
                },
                "agent_result": {},
                "verifier_result": {"rewards": {"reward": 1.0}},
                "started_at": "2026-12-01T00:00:00Z",
                "finished_at": "2026-12-01T00:00:20Z",
                "agent_execution": {
                    "started_at": "2026-12-01T00:00:02Z",
                    "finished_at": "2026-12-01T00:00:10Z",
                },
            }
        ),
        encoding="utf-8",
    )
    (trial / "agent" / "trajectory.json").write_text(
        json.dumps(
            {
                "steps": [
                    {"model_name": "model-b"},
                    {"model_name": "model-a"},
                ],
                "final_metrics": {
                    "total_prompt_tokens": 1200,
                    "total_completion_tokens": 300,
                    "total_cached_tokens": 400,
                },
            }
        ),
        encoding="utf-8",
    )

    row = _trial_row(
        result_path,
        {"example__task": ("swebench_verified", "development")},
    )

    assert row["condition"] == "combined"
    assert row["pair"] == "1"
    assert row["role_profile"] == "implementer_test_engineer"
    assert row["stage_models"] == "model-b,model-a"
    assert row["reward"] == 1.0
    assert row["input_tokens"] == 1200
    assert row["output_tokens"] == 300
    assert row["cached_tokens"] == 400
    assert row["total_tokens"] == 1500
    assert row["duration_seconds"] == "8.000"
