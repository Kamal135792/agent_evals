"""Validate the frozen SWE-bench experiment without downloading task images."""

import csv
from pathlib import Path

import pytest
from harbor.cli.main import app
from harbor.models.job.config import JobConfig
from typer.testing import CliRunner

ROOT = Path(__file__).resolve().parents[1]
EXPERIMENT = ROOT / "experiments" / "swebench_verified"
MANIFEST = EXPERIMENT / "cases.csv"
CONFIGS = {
    "development": EXPERIMENT / "development.yaml",
    "held_out": EXPERIMENT / "held-out.yaml",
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


def test_manifest_has_frozen_disjoint_splits() -> None:
    rows = read_manifest()
    assert len(rows) == 20
    assert set(rows[0]) == {"task_name", "repository", "split"}
    assert len({row["task_name"] for row in rows}) == len(rows)
    assert {row["split"] for row in rows} == set(CONFIGS)
    assert sum(row["split"] == "development" for row in rows) == 5
    assert sum(row["split"] == "held_out" for row in rows) == 15
    assert len({row["repository"] for row in rows}) == 12


@pytest.mark.parametrize("split", CONFIGS)
def test_config_matches_manifest(split: str) -> None:
    expected = {row["task_name"] for row in read_manifest() if row["split"] == split}
    config = resolved_config(CONFIGS[split])

    assert config.n_attempts == 1
    assert config.n_concurrent_trials == 1
    assert config.retry.max_retries == 0
    assert len(config.datasets) == 1
    dataset = config.datasets[0]
    assert dataset.name == "swebench-verified"
    assert dataset.version == "1.0"
    assert set(dataset.task_names or []) == expected
    assert len(config.agents) == 1
    assert config.agents[0].model_name == "openai/gpt-5.6-luna"


def test_known_adapter_outliers_are_not_selected() -> None:
    selected = {row["task_name"] for row in read_manifest()}
    excluded = {
        "astropy__astropy-8872",
        "astropy__astropy-7606",
        "astropy__astropy-8707",
        "scikit-learn__scikit-learn-14710",
        "sphinx-doc__sphinx-8595",
        "sphinx-doc__sphinx-9711",
    }
    assert selected.isdisjoint(excluded)
