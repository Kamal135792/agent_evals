"""Validate the frozen course-task split and its baseline configurations."""

import csv
from pathlib import Path

import pytest
from harbor.cli.main import app
from harbor.models.job.config import JobConfig
from typer.testing import CliRunner

ROOT = Path(__file__).resolve().parents[1]
EXPERIMENT = ROOT / "experiments" / "agent_diversity"
MANIFEST = EXPERIMENT / "course_cases.csv"
CONFIGS = {
    "development": EXPERIMENT / "baseline-course-development.yaml",
    "held_out": EXPERIMENT / "baseline-course-held-out.yaml",
}


@pytest.fixture(autouse=True)
def disable_telemetry(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("HARBOR_TELEMETRY", "0")


def read_manifest() -> list[dict[str, str]]:
    with MANIFEST.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def resolved_config(path: Path) -> JobConfig:
    result = CliRunner().invoke(app, ["run", "--config", str(path), "--print-config"])
    assert result.exit_code == 0, result.output
    return JobConfig.model_validate_json(result.stdout)


def test_course_manifest_has_frozen_disjoint_splits() -> None:
    rows = read_manifest()
    task_directories = {path.name for path in (ROOT / "tasks").iterdir() if path.is_dir()}

    assert len(rows) == 29
    assert set(rows[0]) == {"task_name", "category", "split"}
    assert {row["task_name"] for row in rows} == task_directories
    assert {row["split"] for row in rows} == set(CONFIGS)
    assert sum(row["split"] == "development" for row in rows) == 8
    assert sum(row["split"] == "held_out" for row in rows) == 21


@pytest.mark.parametrize("split", CONFIGS)
def test_course_baseline_config_matches_manifest(split: str) -> None:
    expected = {row["task_name"] for row in read_manifest() if row["split"] == split}
    config = resolved_config(CONFIGS[split])

    assert config.n_attempts == 1
    assert config.n_concurrent_trials == 1
    assert config.retry.max_retries == 0
    assert len(config.datasets) == 1
    assert config.datasets[0].path == Path("tasks")
    assert set(config.datasets[0].task_names or []) == expected
    assert len(config.agents) == 1
    assert config.agents[0].model_name == "openai/gpt-5.6-luna"


def test_protocol_freezes_budget_and_primary_target() -> None:
    protocol = (EXPERIMENT / "protocol.md").read_text(encoding="utf-8")
    assert "50,000 cumulative" in protocol
    assert "4,096 output tokens" in protocol
    assert "at least 10 percentage points" in protocol
    assert "at most 110%" in protocol
