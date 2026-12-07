import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPANDED = ROOT / "experiments" / "agent_diversity" / "expanded_50"


def rows() -> list[dict[str, str]]:
    with (EXPANDED / "cases.csv").open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def test_expansion_freezes_50_heldout_and_marks_previously_seen_cases() -> None:
    cases = rows()
    held = [row for row in cases if row["split"] == "held_out"]
    assert len(held) == 50
    assert len({row["task_name"] for row in held}) == 50
    assert sum(row["selection_group"] == "previously_evaluated_heldout" for row in held) == 15
    assert sum(row["selection_group"] == "new_expansion" for row in held) == 35
    ids = {row["task_name"] for row in held}
    assert {
        "psf__requests-1142",
        "psf__requests-5414",
        "django__django-15467",
        "sympy__sympy-12419",
    } <= ids
    assert not ids.intersection(
        {
            "psf__requests-1724",
            "psf__requests-1766",
            "psf__requests-2317",
            "sympy__sympy-12489",
        }
    )
    manifest = json.loads((EXPANDED / "dataset_manifest.json").read_text(encoding="utf-8"))
    exclusions = {row["task_id"]: row["replacement_id"] for row in manifest["oracle_exclusions"]}
    assert exclusions == {
        "psf__requests-1724": "psf__requests-1142",
        "psf__requests-1766": "psf__requests-5414",
        "psf__requests-2317": "django__django-15467",
        "sympy__sympy-12489": "sympy__sympy-12419",
    }
    assert manifest["replacement_oracle_result"] == "4/4 passed"


def test_expanded_configs_cover_factorial_conditions_and_counterbalance() -> None:
    configs = list((EXPANDED / "configs").glob("*.json"))
    assert len(configs) == 9  # eight factorial cells plus the single-agent baseline
    expected_tasks = {row["task_name"] for row in rows() if row["split"] == "held_out"}
    for path in configs:
        config = json.loads(path.read_text(encoding="utf-8"))
        assert set(config["datasets"][0]["task_names"]) == expected_tasks
        assert config["n_attempts"] == 1
        assert config["retry"]["max_retries"] == 0
        if path.stem == "single_agent_baseline":
            assert len(config["agents"]) == 1
            assert "AGENTS590_DIVERSITY_PAIR" not in config["agents"][0].get("env", {})
        else:
            assert config["agents"][0]["env"]["AGENTS590_DIVERSITY_PAIR"] in {"0", "1"}


def test_development_role_pilots_are_separate_from_heldout_tasks() -> None:
    configs = list((EXPANDED / "role_pilot_configs").glob("*.json"))
    assert len(configs) == 12
    development = {row["task_name"] for row in rows() if row["split"] == "development"}
    for path in configs:
        config = json.loads(path.read_text(encoding="utf-8"))
        assert set(config["datasets"][0]["task_names"]) == development
