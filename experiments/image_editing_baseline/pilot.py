import argparse
import csv
import statistics
import sys
from pathlib import Path

CASES = (
    "case_id",
    "image_path",
    "edit_type",
    "instruction",
    "roi_x_min",
    "roi_y_min",
    "roi_x_max",
    "roi_y_max",
)
SCORES = (
    "case_id",
    "run_id",
    "image_path",
    "instruction",
    "output_path",
    "edit_success",
    "collateral_changes",
    "collateral_severity",
    "reviewer_id",
    "notes",
)


class PilotError(ValueError):
    pass


def read_csv(path, fields):
    try:
        with path.open(newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames is None or any(k not in reader.fieldnames for k in fields):
                raise PilotError("CSV header is missing required columns")
            rows = list(reader)
    except OSError as exc:
        raise PilotError("Cannot read CSV file") from exc
    if not rows:
        raise PilotError("CSV file has no data rows")
    return rows


def manifest(path):
    rows = read_csv(path, CASES)
    if not 10 <= len(rows) <= 15:
        raise PilotError("Manifest must have 10-15 cases")
    ids = set()
    for row in rows:
        case = row["case_id"].strip()
        if not case or case in ids:
            raise PilotError("case_id must be unique and non-empty")
        ids.add(case)
        if any(not row[k].strip() for k in ("image_path", "edit_type", "instruction")):
            raise PilotError("image_path, edit_type, and instruction are required")
        roi_values = [row[k].strip() for k in CASES[4:]]
        if any(roi_values):
            if not all(roi_values):
                raise PilotError("Fill all four ROI coordinates or leave all four blank")
            try:
                x0, y0, x1, y1 = (float(value) for value in roi_values)
            except ValueError as exc:
                raise PilotError("ROI coordinates must be numbers") from exc
            if not (0 <= x0 < x1 <= 1 and 0 <= y0 < y1 <= 1):
                raise PilotError("ROI must be ordered and within [0, 1]")
    return rows


def prepare(source, destination):
    rows = manifest(source)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=SCORES)
        writer.writeheader()
        for row in rows:
            writer.writerow(
                dict(
                    case_id=row["case_id"],
                    run_id="run1",
                    image_path=row["image_path"],
                    instruction=row["instruction"],
                    output_path="",
                    edit_success="",
                    collateral_changes="",
                    collateral_severity="",
                    reviewer_id="",
                    notes="",
                )
            )
    print(f"Created {destination} with {len(rows)} score rows.")


def rating(row, key, line):
    try:
        value = int(row[key])
    except ValueError as exc:
        raise PilotError("Rating must be an integer from 1 to 5") from exc
    if value not in range(1, 6):
        raise PilotError("Rating must be from 1 to 5")
    return value


def summarize(source, score_path):
    cases = manifest(source)
    scores = read_csv(score_path, SCORES)
    known = {r["case_id"].strip() for r in cases}
    seen, success, severity = set(), [], []
    collateral = 0
    for line, row in enumerate(scores, 2):
        case, run = row["case_id"].strip(), row["run_id"].strip()
        if case not in known or not run or (case, run) in seen:
            raise PilotError("Invalid or duplicate case_id/run_id")
        seen.add((case, run))
        for key in ("output_path", "edit_success", "collateral_changes", "collateral_severity"):
            if not row[key].strip():
                raise PilotError("Missing required score field")
        success.append(rating(row, "edit_success", line))
        change = row["collateral_changes"].strip().lower()
        if change not in ("yes", "no"):
            raise PilotError("collateral_changes must be yes or no")
        sev = rating(row, "collateral_severity", line)
        if change == "no" and sev != 1:
            raise PilotError("Use severity 1 when no collateral changes occurred")
        collateral += change == "yes"
        severity.append(sev)
    missing = known - {case for case, _ in seen}
    if missing:
        raise PilotError("One or more cases have no rated attempt")
    n = len(scores)
    print("Baseline image-editing pilot (descriptive; exploratory only)")
    print(f"Unique images: {len(known)}")
    print(f"Rated attempts: {n}")
    print(f"Mean edit-success rating (1â€“5): {statistics.mean(success):.2f}")
    print(f"Attempts with collateral changes: {collateral}/{n} ({100 * collateral / n:.1f}%)")
    print(f"Mean collateral-severity rating (1â€“5): {statistics.mean(severity):.2f}")
    print("Repeated runs are attempts, not additional independent images.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command", required=True)
    p = subs.add_parser("prepare")
    p.add_argument("--manifest", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    s = subs.add_parser("summarize")
    s.add_argument("--manifest", type=Path, required=True)
    s.add_argument("--scores", type=Path, required=True)
    args = parser.parse_args()
    try:
        prepare(args.manifest, args.out) if args.command == "prepare" else summarize(
            args.manifest, args.scores
        )
    except PilotError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
