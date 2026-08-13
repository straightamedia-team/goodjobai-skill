#!/usr/bin/env python3
"""Validate editor QA and the independent sub-agent release review."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Any


EXPECTED_IDS = [f"QA{index:02d}" for index in range(1, 16)]
PLACEHOLDERS = {"", "todo", "tbd", "pending", "none", "...", "checked", "done", "looks good", "abcd"}
REQUIRED_METADATA = (
    "project",
    "final_master",
    "cover_requirement",
    "cover_opt_out_approval",
    "governing_script",
    "approved_blueprint",
    "dialogue_authority",
    "audio_stem_manifest",
    "music_plan",
    "music_balance_measurements",
    "subjective_audio_mode",
    "subjective_audio_approver",
    "subjective_audio_approved_at",
    "subjective_audio_pcm_sha256",
    "subjective_audio_evidence",
    "codex_credit_plan",
    "user_reported_timecodes",
    "qa_operator",
    "qa_completed_at",
    "delivery_status",
)
REVIEW_KEYS = {
    "review_report_version", "project", "candidate_id", "final_master",
    "final_master_realpath", "final_master_sha256", "qa_report",
    "qa_report_sha256", "cover", "cover_sha256", "editor_agent_id",
    "reviewer_agent_id", "reviewer_run_id", "review_started_at",
    "review_completed_at", "audio_acceptance", "full_playback", "checks", "blocking_findings",
    "review_status",
}
PLAYBACK_KEYS = {"audio", "video", "video_mode", "start_seconds", "end_seconds", "evidence"}
AUDIO_ACCEPTANCE_KEYS = {"mode", "approver", "approved_at", "audio_pcm_sha256", "evidence"}
CHECK_KEYS = {"id", "editor_status", "verdict", "evidence", "findings"}
ALLOWED_NA_IDS = {"QA04", "QA06", "QA07", "QA09", "QA11", "QA12", "QA13"}
AUDIO_MODES = {"REVIEWER_DIRECT_LISTEN", "USER_DIRECT_LISTEN"}
VIDEO_MODES = {"CONTINUOUS_PLAYBACK", "FULL_DECODE_FRAME_INSPECTION"}


def metadata_value(text: str, key: str) -> str | None:
    match = re.search(rf"(?m)^{re.escape(key)}:\s*(.*?)\s*$", text)
    return match.group(1).strip() if match else None


def meaningful(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    normalized = value.strip().strip("`*").lower()
    return len(normalized) >= 4 and normalized not in PLACEHOLDERS


def specific_evidence(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    normalized = value.strip().strip("`*").lower()
    return len(normalized) >= 12 and normalized not in PLACEHOLDERS


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def ffmpeg_executable() -> str | None:
    executable = shutil.which("ffmpeg")
    if executable:
        return executable
    try:
        import imageio_ffmpeg  # type: ignore[import-not-found]

        return imageio_ffmpeg.get_ffmpeg_exe()
    except (ImportError, RuntimeError):
        return None


def decoded_audio_sha256(master: Path, errors: list[str]) -> str | None:
    """Hash normalized decoded PCM so visual-only re-renders can retain audio approval."""
    ffmpeg = ffmpeg_executable()
    if not ffmpeg:
        errors.append("an ffmpeg executable is required to hash decoded final audio")
        return None
    decode = subprocess.run(
        [
            ffmpeg, "-v", "error", "-i", str(master), "-map", "0:a:0",
            "-vn", "-acodec", "pcm_s16le", "-ar", "48000", "-ac", "2", "-f", "s16le", "-",
        ],
        capture_output=True, check=False,
    )
    if decode.returncode != 0:
        errors.append(f"decoded audio hash failed: {decode.stderr.decode(errors='replace').strip()}")
        return None
    if not decode.stdout:
        errors.append("decoded audio is empty")
        return None
    return hashlib.sha256(decode.stdout).hexdigest()


def parse_iso(value: str, field: str, errors: list[str]) -> datetime | None:
    if not isinstance(value, str):
        errors.append(f"{field} must be an ISO-8601 timestamp")
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (TypeError, ValueError):
        errors.append(f"{field} must be an ISO-8601 timestamp")
        return None
    if parsed.tzinfo is None:
        errors.append(f"{field} must include a timezone")
        return None
    return parsed


def parse_rows(text: str, errors: list[str]) -> dict[str, tuple[str, str, str]]:
    rows: dict[str, tuple[str, str, str]] = {}
    for line in text.splitlines():
        if not re.match(r"^\|\s*QA\d{2}\s*\|", line):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 5:
            errors.append(f"malformed QA row: {line[:40]}")
            continue
        row_id, _check, status, evidence, rationale = cells
        if row_id in rows:
            errors.append(f"duplicate QA row: {row_id}")
        rows[row_id] = (status.upper(), evidence, rationale)
    return rows


def validate_editor_report(report: Path) -> tuple[list[str], str, dict[str, tuple[str, str, str]]]:
    errors: list[str] = []
    if not report.is_file():
        return [f"QA report does not exist: {report}"], "", {}
    if report.is_symlink():
        errors.append("QA report must not be a symlink")

    text = report.read_text(encoding="utf-8")
    if metadata_value(text, "qa_report_version") != "2":
        errors.append("qa_report_version must be 2")
    for key in REQUIRED_METADATA:
        value = metadata_value(text, key)
        if value is None or not meaningful(value):
            errors.append(f"metadata {key} is missing or still a placeholder")
    if metadata_value(text, "delivery_status") != "AWAITING_INDEPENDENT_REVIEW":
        errors.append("delivery_status must be AWAITING_INDEPENDENT_REVIEW")

    master_value = metadata_value(text, "final_master")
    master: Path | None = None
    if master_value and meaningful(master_value):
        master = Path(master_value).expanduser()
        if not master.is_absolute():
            errors.append("final_master must be an absolute path")
        elif master.is_symlink():
            errors.append("final_master must not be a symlink")
        elif not master.is_file() or master.stat().st_size == 0:
            errors.append(f"final_master is missing or empty: {master}")

    audio_mode = metadata_value(text, "subjective_audio_mode") or ""
    audio_approver = metadata_value(text, "subjective_audio_approver") or ""
    audio_approved_at = metadata_value(text, "subjective_audio_approved_at") or ""
    audio_hash = (metadata_value(text, "subjective_audio_pcm_sha256") or "").lower()
    audio_evidence = metadata_value(text, "subjective_audio_evidence") or ""
    if audio_mode not in AUDIO_MODES:
        errors.append("subjective_audio_mode must be REVIEWER_DIRECT_LISTEN or USER_DIRECT_LISTEN")
    if not meaningful(audio_approver):
        errors.append("subjective_audio_approver is missing or still a placeholder")
    if audio_mode == "USER_DIRECT_LISTEN" and not audio_approver.strip():
        errors.append("USER_DIRECT_LISTEN requires a named subjective_audio_approver")
    parse_iso(audio_approved_at, "subjective_audio_approved_at", errors)
    if not re.fullmatch(r"[0-9a-f]{64}", audio_hash):
        errors.append("subjective_audio_pcm_sha256 must be a 64-character lowercase SHA-256")
    if not specific_evidence(audio_evidence):
        errors.append("subjective_audio_evidence requires a specific approval reference")
    if master and master.is_file():
        actual_audio_hash = decoded_audio_sha256(master, errors)
        if actual_audio_hash and audio_hash != actual_audio_hash:
            errors.append("subjective audio approval does not match the candidate's decoded audio")

    cover_value = metadata_value(text, "cover")
    cover_requirement = (metadata_value(text, "cover_requirement") or "").upper()
    cover_opt_out = metadata_value(text, "cover_opt_out_approval") or ""
    if cover_requirement not in {"REQUIRED", "USER_OPTED_OUT"}:
        errors.append("cover_requirement must be REQUIRED or USER_OPTED_OUT")
    if cover_value and cover_value.upper() == "N/A":
        if cover_requirement != "USER_OPTED_OUT":
            errors.append("cover may be N/A only when cover_requirement is USER_OPTED_OUT")
        if not meaningful(cover_opt_out) or cover_opt_out.upper() == "N/A":
            errors.append("cover opt-out requires the user's approval reference")
    elif cover_value:
        cover = Path(cover_value).expanduser()
        if not cover.is_absolute():
            errors.append("cover must be N/A or an absolute path")
        elif cover.is_symlink():
            errors.append("cover must not be a symlink")
        elif not cover.is_file() or cover.stat().st_size == 0:
            errors.append(f"cover is missing or empty: {cover}")

    rows = parse_rows(text, errors)
    missing = [row_id for row_id in EXPECTED_IDS if row_id not in rows]
    extra = sorted(set(rows) - set(EXPECTED_IDS))
    if missing:
        errors.append(f"missing QA rows: {', '.join(missing)}")
    if extra:
        errors.append(f"unexpected QA rows: {', '.join(extra)}")
    for row_id in EXPECTED_IDS:
        if row_id not in rows:
            continue
        status, evidence, rationale = rows[row_id]
        if status not in {"PASS", "N/A"}:
            errors.append(f"{row_id} status is {status or 'blank'}; expected PASS or N/A")
        if not specific_evidence(evidence):
            errors.append(f"{row_id} requires specific evidence or measurement")
        if status == "N/A" and not meaningful(rationale):
            errors.append(f"{row_id} marked N/A requires a rationale")
        if status == "N/A" and row_id not in ALLOWED_NA_IDS:
            errors.append(f"{row_id} is mandatory and may not be N/A")

    qa11 = rows.get("QA11")
    if qa11 and qa11[0] == "N/A":
        music_plan = (metadata_value(text, "music_plan") or "").lower()
        opt_out_markers = ("explicit opt-out", "user opted out", "不要音樂", "不使用音樂")
        if not any(marker in music_plan for marker in opt_out_markers):
            errors.append("QA11 may be N/A only when music_plan records the user's explicit opt-out")
    qa09 = rows.get("QA09")
    if qa09 and qa09[0] == "N/A":
        credit_plan = (metadata_value(text, "codex_credit_plan") or "").lower()
        opt_out_markers = ("explicit opt-out", "user opted out", "不要片頭字樣", "不顯示 codex")
        if not any(marker in credit_plan for marker in opt_out_markers):
            errors.append("QA09 may be N/A only when codex_credit_plan records the user's explicit opt-out")
    for row_id in ("QA12", "QA13"):
        if rows.get(row_id, ("", "", ""))[0] == "N/A" and cover_requirement != "USER_OPTED_OUT":
            errors.append(f"{row_id} may be N/A only when the user opted out of the cover")
    return errors, text, rows


def probe_and_decode(master: Path, errors: list[str]) -> float | None:
    ffprobe = shutil.which("ffprobe")
    ffmpeg = ffmpeg_executable()
    if not ffmpeg:
        errors.append("an ffmpeg executable is required for the final release gate")
        return None
    streams: list[dict[str, Any]] = []
    if ffprobe:
        probe = subprocess.run(
            [ffprobe, "-v", "error", "-show_entries", "format=duration", "-show_streams", "-of", "json", str(master)],
            capture_output=True, text=True, check=False,
        )
        if probe.returncode != 0:
            errors.append(f"ffprobe failed: {probe.stderr.strip()}")
            return None
        try:
            data = json.loads(probe.stdout)
            duration = float(data.get("format", {}).get("duration", 0))
            streams = data.get("streams", [])
        except (ValueError, TypeError, json.JSONDecodeError):
            errors.append("ffprobe returned invalid duration data")
            return None
    else:
        probe = subprocess.run(
            [ffmpeg, "-hide_banner", "-i", str(master)], capture_output=True, text=True, check=False,
        )
        probe_text = probe.stderr
        match = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", probe_text)
        if not match:
            errors.append("ffmpeg could not determine final_master duration")
            return None
        duration = int(match.group(1)) * 3600 + int(match.group(2)) * 60 + float(match.group(3))
        if re.search(r"Stream .* Video:", probe_text):
            streams.append({"codec_type": "video"})
        if re.search(r"Stream .* Audio:", probe_text):
            streams.append({"codec_type": "audio"})
    if duration <= 0:
        errors.append("final_master duration must be positive")
    if not any(stream.get("codec_type") == "video" for stream in streams):
        errors.append("final_master has no video stream")
    if not any(stream.get("codec_type") == "audio" for stream in streams):
        errors.append("final_master has no audio stream")
    decode = subprocess.run(
        [ffmpeg, "-v", "error", "-i", str(master), "-map", "0:v:0", "-map", "0:a:0", "-f", "null", "-"],
        capture_output=True, text=True, check=False,
    )
    if decode.returncode != 0:
        errors.append(f"full audio/video decode failed: {decode.stderr.strip()}")
    return duration


def validate_review(
    report: Path,
    qa_report: Path,
    qa_text: str,
    qa_rows: dict[str, tuple[str, str, str]],
) -> tuple[list[str], str | None]:
    errors: list[str] = []
    if not report.is_file():
        return [f"independent review report does not exist: {report}"], None
    if report.is_symlink():
        errors.append("independent review report must not be a symlink")
    try:
        data = json.loads(report.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"independent review report is not valid JSON: {exc}"], None
    if not isinstance(data, dict):
        return ["independent review report must be a JSON object"], None
    unknown = sorted(set(data) - REVIEW_KEYS)
    missing = sorted(REVIEW_KEYS - set(data))
    if unknown:
        errors.append(f"unexpected review fields: {', '.join(unknown)}")
    if missing:
        errors.append(f"missing review fields: {', '.join(missing)}")
    if data.get("review_report_version") != 2:
        errors.append("review_report_version must be 2")
    for key in ("project", "candidate_id", "reviewer_agent_id", "reviewer_run_id"):
        if not meaningful(data.get(key)):
            errors.append(f"review field {key} is missing or still a placeholder")
    if data.get("project") != metadata_value(qa_text, "project"):
        errors.append("review project must match the editor QA project")

    editor_id = data.get("editor_agent_id")
    reviewer_id = data.get("reviewer_agent_id")
    if not meaningful(editor_id):
        errors.append("editor_agent_id is missing or still a placeholder")
    if editor_id != metadata_value(qa_text, "qa_operator"):
        errors.append("editor_agent_id must match qa_operator")
    if meaningful(editor_id) and meaningful(reviewer_id) and editor_id == reviewer_id:
        errors.append("editor and independent reviewer must be different agents")

    qa_path_value = data.get("qa_report")
    if not isinstance(qa_path_value, str) or not Path(qa_path_value).is_absolute():
        errors.append("review qa_report must be an absolute path")
    elif Path(qa_path_value).resolve() != qa_report.resolve():
        errors.append("review qa_report path does not match the validated editor report")
    elif data.get("qa_report_sha256") != sha256(qa_report):
        errors.append("editor QA report changed after independent review")

    master_value = metadata_value(qa_text, "final_master") or ""
    master = Path(master_value).expanduser()
    if data.get("final_master") != master_value:
        errors.append("review final_master path does not match editor QA")
    if master.is_file():
        if data.get("final_master_realpath") != str(master.resolve()):
            errors.append("review final_master_realpath does not match current candidate")
        if data.get("final_master_sha256") != sha256(master):
            errors.append("final_master changed after independent review")
    reviewed_master_hash = data.get("final_master_sha256")

    cover_value = metadata_value(qa_text, "cover") or "N/A"
    if data.get("cover") != cover_value:
        errors.append("review cover does not match editor QA")
    if cover_value.upper() == "N/A":
        if data.get("cover_sha256") != "N/A":
            errors.append("cover_sha256 must be N/A when cover is N/A")
    else:
        cover = Path(cover_value).expanduser()
        if cover.is_file() and data.get("cover_sha256") != sha256(cover):
            errors.append("cover changed after independent review")

    qa_completed = parse_iso(metadata_value(qa_text, "qa_completed_at") or "", "qa_completed_at", errors)
    review_started = parse_iso(data.get("review_started_at"), "review_started_at", errors)
    review_completed = parse_iso(data.get("review_completed_at"), "review_completed_at", errors)
    if qa_completed and review_started and qa_completed > review_started:
        errors.append("independent review must start after editor QA completes")
    if review_started and review_completed and review_started > review_completed:
        errors.append("review_completed_at must not precede review_started_at")

    audio_acceptance = data.get("audio_acceptance")
    if not isinstance(audio_acceptance, dict) or set(audio_acceptance) != AUDIO_ACCEPTANCE_KEYS:
        errors.append("audio_acceptance must contain exactly mode, approver, approved_at, audio_pcm_sha256, and evidence")
        audio_acceptance = {}
    audio_mode = audio_acceptance.get("mode")
    if audio_mode not in AUDIO_MODES:
        errors.append("audio_acceptance mode must be REVIEWER_DIRECT_LISTEN or USER_DIRECT_LISTEN")
    for review_key, editor_key in (
        ("mode", "subjective_audio_mode"),
        ("approver", "subjective_audio_approver"),
        ("approved_at", "subjective_audio_approved_at"),
        ("audio_pcm_sha256", "subjective_audio_pcm_sha256"),
    ):
        if audio_acceptance.get(review_key) != metadata_value(qa_text, editor_key):
            errors.append(f"audio_acceptance {review_key} must match editor QA {editor_key}")
    parse_iso(audio_acceptance.get("approved_at"), "audio_acceptance approved_at", errors)
    if not specific_evidence(audio_acceptance.get("evidence")):
        errors.append("audio_acceptance requires specific evidence")
    if audio_mode == "USER_DIRECT_LISTEN" and not str(audio_acceptance.get("approver", "")).strip():
        errors.append("USER_DIRECT_LISTEN requires a named audio approver")

    playback = data.get("full_playback")
    if not isinstance(playback, dict) or set(playback) != PLAYBACK_KEYS:
        errors.append("full_playback must contain exactly audio, video, video_mode, start_seconds, end_seconds, and evidence")
        playback = {}
    video_mode = playback.get("video_mode")
    if video_mode not in VIDEO_MODES:
        errors.append("full_playback video_mode must be CONTINUOUS_PLAYBACK or FULL_DECODE_FRAME_INSPECTION")
    if video_mode == "CONTINUOUS_PLAYBACK" and playback.get("video") is not True:
        errors.append("CONTINUOUS_PLAYBACK requires full video playback")
    if video_mode == "FULL_DECODE_FRAME_INSPECTION" and not isinstance(playback.get("video"), bool):
        errors.append("full_playback video must be a boolean")
    if audio_mode == "REVIEWER_DIRECT_LISTEN":
        if playback.get("audio") is not True:
            errors.append("REVIEWER_DIRECT_LISTEN requires full audio playback")
        if audio_acceptance.get("approver") != reviewer_id:
            errors.append("REVIEWER_DIRECT_LISTEN approver must match reviewer_agent_id")
    elif audio_mode == "USER_DIRECT_LISTEN" and not isinstance(playback.get("audio"), bool):
        errors.append("full_playback audio must be a boolean")
    if playback.get("start_seconds") != 0:
        errors.append("full playback must start at 0 seconds")
    if not specific_evidence(playback.get("evidence")):
        errors.append("full_playback requires specific evidence")

    duration = probe_and_decode(master, errors) if master.is_file() else None
    actual_audio_hash = decoded_audio_sha256(master, errors) if master.is_file() else None
    if actual_audio_hash and audio_acceptance.get("audio_pcm_sha256") != actual_audio_hash:
        errors.append("audio_acceptance does not match the candidate's decoded audio")
    if master.is_file() and reviewed_master_hash != sha256(master):
        errors.append("final_master changed during final validation")
    end_seconds = playback.get("end_seconds")
    if duration is not None:
        if not isinstance(end_seconds, (int, float)) or abs(float(end_seconds) - duration) > 0.5:
            errors.append(f"full playback must end at media duration ({duration:.3f}s)")

    checks = data.get("checks")
    if not isinstance(checks, list):
        errors.append("review checks must be a list")
        checks = []
    seen: set[str] = set()
    for check in checks:
        if not isinstance(check, dict) or set(check) != CHECK_KEYS:
            errors.append("each review check must contain exactly id, verdict, evidence, and findings")
            continue
        row_id = check.get("id")
        if row_id in seen:
            errors.append(f"duplicate independent review row: {row_id}")
        seen.add(row_id)
        editor_status = qa_rows.get(row_id, ("", "", ""))[0]
        if check.get("editor_status") != editor_status:
            errors.append(f"{row_id} reviewer editor_status does not match editor QA")
        if check.get("verdict") != "VERIFIED":
            errors.append(f"{row_id} independent verdict must be VERIFIED")
        if not specific_evidence(check.get("evidence")):
            errors.append(f"{row_id} independent review requires specific evidence")
        if not isinstance(check.get("findings"), list) or check.get("findings"):
            errors.append(f"{row_id} findings must be an empty list for release")
    missing_checks = [row_id for row_id in EXPECTED_IDS if row_id not in seen]
    extra_checks = sorted(seen - set(EXPECTED_IDS))
    if missing_checks:
        errors.append(f"missing independent review rows: {', '.join(missing_checks)}")
    if extra_checks:
        errors.append(f"unexpected independent review rows: {', '.join(extra_checks)}")
    if data.get("blocking_findings") != []:
        errors.append("blocking_findings must be empty for release")
    if data.get("review_status") != "APPROVED":
        errors.append("review_status must be APPROVED")
    return errors, reviewed_master_hash if isinstance(reviewed_master_hash, str) else None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preflight", action="store_true", help="Validate editor QA before requesting independent review")
    parser.add_argument("qa_report", type=Path, help="Completed editor Markdown QA report")
    parser.add_argument("review_report", type=Path, nargs="?", help="Independent sub-agent JSON review report")
    args = parser.parse_args()

    errors, qa_text, qa_rows = validate_editor_report(args.qa_report)
    reviewed_master_hash: str | None = None
    if args.preflight:
        if args.review_report:
            errors.append("do not provide a review report with --preflight")
        if errors:
            print("EDITOR QA PREFLIGHT BLOCKED", file=sys.stderr)
        else:
            print(f"EDITOR QA PREFLIGHT PASSED: ready for independent review ({args.qa_report})")
            return 0
    else:
        if args.review_report is None:
            errors.append("independent review report is required for final release")
        elif not errors:
            review_errors, reviewed_master_hash = validate_review(
                args.review_report, args.qa_report, qa_text, qa_rows
            )
            errors.extend(review_errors)
        master = Path(metadata_value(qa_text, "final_master") or "")
        release_hash: str | None = None
        if not errors and master.is_file():
            release_hash = sha256(master)
            if release_hash != reviewed_master_hash:
                errors.append("final_master changed after independent validation")
        if errors:
            print("INDEPENDENT QA GATE BLOCKED", file=sys.stderr)
        else:
            print(f"INDEPENDENT QA GATE PASSED: 15/15 independently verified; sha256={release_hash}")
            return 0

    for error in errors:
        print(f"- {error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
