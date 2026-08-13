#!/usr/bin/env python3
"""Validate the mandatory short-video cover QA report."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


EXPECTED_IDS = [f"C{index:02d}" for index in range(1, 15)]
PLACEHOLDERS = {"", "todo", "tbd", "pending", "none", "...", "checked", "done", "looks good"}
REQUIRED_METADATA = (
    "project", "cover_file", "governing_cover_fields", "source_frame",
    "source_frame_provenance", "verified_font", "mobile_proof",
    "qa_operator", "qa_completed_at", "delivery_status",
)


def metadata_value(text: str, key: str) -> str | None:
    match = re.search(rf"(?m)^{re.escape(key)}:\s*(.*?)\s*$", text)
    return match.group(1).strip() if match else None


def meaningful(value: str) -> bool:
    normalized = value.strip().strip("`*").lower()
    return len(normalized) >= 4 and normalized not in PLACEHOLDERS


def parse_rows(text: str) -> dict[str, tuple[str, str, str]]:
    rows: dict[str, tuple[str, str, str]] = {}
    for line in text.splitlines():
        if not re.match(r"^\|\s*C\d{2}\s*\|", line):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) == 5:
            row_id, _check, status, evidence, rationale = cells
            rows[row_id] = (status.upper(), evidence, rationale)
    return rows


def validate(report: Path) -> list[str]:
    if not report.is_file():
        return [f"Cover QA report does not exist: {report}"]
    errors: list[str] = []
    text = report.read_text(encoding="utf-8")
    if metadata_value(text, "cover_qa_version") != "1":
        errors.append("cover_qa_version must be 1")
    for key in REQUIRED_METADATA:
        value = metadata_value(text, key)
        if value is None or not meaningful(value):
            errors.append(f"metadata {key} is missing or still a placeholder")
    if metadata_value(text, "delivery_status") not in {"REVIEW_READY", "CANONICAL_READY"}:
        errors.append("delivery_status must be REVIEW_READY or CANONICAL_READY")
    for key in ("cover_file", "mobile_proof"):
        value = metadata_value(text, key)
        if value and meaningful(value):
            path = Path(value).expanduser()
            if not path.is_absolute():
                errors.append(f"{key} must be an absolute path")
            elif not path.is_file():
                errors.append(f"{key} does not exist: {path}")
    rows = parse_rows(text)
    missing = [row_id for row_id in EXPECTED_IDS if row_id not in rows]
    if missing:
        errors.append(f"missing cover QA rows: {', '.join(missing)}")
    for row_id in EXPECTED_IDS:
        if row_id not in rows:
            continue
        status, evidence, rationale = rows[row_id]
        if status not in {"PASS", "N/A"}:
            errors.append(f"{row_id} status is {status or 'blank'}; expected PASS or N/A")
        if not meaningful(evidence):
            errors.append(f"{row_id} requires specific evidence or measurement")
        if status == "N/A" and not meaningful(rationale):
            errors.append(f"{row_id} marked N/A requires a rationale")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path, help="Path to the completed cover QA Markdown report")
    args = parser.parse_args()
    errors = validate(args.report)
    if errors:
        print("COVER QA GATE BLOCKED", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print(f"COVER QA GATE PASSED: 14/14 rows validated ({args.report})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
