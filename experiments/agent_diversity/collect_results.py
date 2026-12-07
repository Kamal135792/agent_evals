"""Collect Harbor trial results into a stable experiment CSV."""

import argparse
import csv
import json
from datetime import datetime
from pathlib import Path
from typing import Any

FIELDS = (
    "job",
    "benchmark",
    "split",
    "task_name",
    "agent",
    "condition",
    "role_profile",
    "pair",
    "model",
    "stage_models",
    "reward",
    "input_tokens",
    "output_tokens",
    "cached_tokens",
    "total_tokens",
    "duration_seconds",
    "exception_type",
)


def _cases(experiment: Path) -> dict[str, tuple[str, str]]:
    sources = (
        (experiment / "course_cases.csv", "course"),
        (experiment.parent / "swebench_verified" / "cases.csv", "swebench_verified"),
        (experiment / "expanded_50" / "cases.csv", "swebench_verified"),
    )
    index: dict[str, tuple[str, str]] = {}
    for path, benchmark in sources:
        with path.open(newline="", encoding="utf-8") as stream:
            for row in csv.DictReader(stream):
                index[row["task_name"]] = (benchmark, row["split"])
    return index


def _duration_seconds(started: str | None, finished: str | None) -> str:
    if not started or not finished:
        return ""
    start = datetime.fromisoformat(started.replace("Z", "+00:00"))
    finish = datetime.fromisoformat(finished.replace("Z", "+00:00"))
    return f"{(finish - start).total_seconds():.3f}"


def _trial_row(path: Path, cases: dict[str, tuple[str, str]]) -> dict[str, object]:
    data: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    task = str(data["task_name"])
    if task.startswith("local/"):
        task = task.removeprefix("local/")
    benchmark, split = cases.get(task, ("unknown", "unknown"))
    agent_config = data.get("config", {}).get("agent", {})
    agent_result = data.get("agent_result") or {}
    verifier_result = data.get("verifier_result") or {}
    rewards = verifier_result.get("rewards") or {}
    exception = data.get("exception_info") or {}
    agent_env = agent_config.get("env") or {}
    trajectory_path = path.parent / "agent" / "trajectory.json"
    stage_models = ""
    trajectory_metrics: dict[str, int] = {}
    try:
        trajectory = json.loads(trajectory_path.read_text(encoding="utf-8"))
        stage_models = ",".join(
            dict.fromkeys(
                str(step["model_name"])
                for step in trajectory.get("steps", [])
                if step.get("model_name")
            )
        )
        trajectory_metrics = trajectory.get("final_metrics", {})
    except (OSError, UnicodeError, ValueError):
        pass
    input_tokens = int(
        agent_result.get("n_input_tokens") or trajectory_metrics.get("total_prompt_tokens") or 0
    )
    output_tokens = int(
        agent_result.get("n_output_tokens")
        or trajectory_metrics.get("total_completion_tokens")
        or 0
    )
    cached_tokens = int(
        agent_result.get("n_cache_tokens") or trajectory_metrics.get("total_cached_tokens") or 0
    )
    execution = data.get("agent_execution") or {}
    duration = _duration_seconds(
        execution.get("started_at") or data.get("started_at"),
        execution.get("finished_at") or data.get("finished_at"),
    )
    return {
        "job": path.parents[1].name,
        "benchmark": benchmark,
        "split": split,
        "task_name": task,
        "agent": agent_config.get("kwargs", {}).get("agent", agent_config.get("name", "")),
        "condition": agent_env.get("AGENTS590_DIVERSITY_CONDITION", ""),
        "role_profile": agent_env.get("AGENTS590_ROLE_PROFILE", ""),
        "pair": agent_env.get("AGENTS590_DIVERSITY_PAIR", ""),
        "model": agent_config.get("model_name") or "",
        "stage_models": stage_models,
        "reward": rewards.get("reward", ""),
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "cached_tokens": cached_tokens,
        "total_tokens": input_tokens + output_tokens,
        "duration_seconds": duration,
        "exception_type": exception.get("exception_type", ""),
    }


def collect(job_dirs: list[Path], experiment: Path) -> list[dict[str, object]]:
    """Return one normalized row for every completed trial in the given jobs."""
    cases = _cases(experiment)
    rows: list[dict[str, object]] = []
    for job_dir in job_dirs:
        for result_path in sorted(job_dir.glob("*/result.json")):
            rows.append(_trial_row(result_path, cases))
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--job", type=Path, action="append", required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    experiment = Path(__file__).resolve().parent
    rows = collect(args.job, experiment)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} trial rows to {args.out}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
