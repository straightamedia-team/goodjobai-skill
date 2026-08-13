# Final Video QA Report

Complete this report from the actual final render. Do not mark a row `PASS` from timeline intent or settings alone.

qa_report_version: 2
project: TODO
final_master: /absolute/path/to/final-master.mp4
cover: N/A
cover_requirement: REQUIRED
cover_opt_out_approval: N/A
governing_script: TODO
approved_blueprint: TODO
reference_film: N/A
dialogue_authority: TODO
audio_stem_manifest: TODO
music_plan: TODO
music_balance_measurements: TODO
subjective_audio_mode: TODO
subjective_audio_approver: TODO
subjective_audio_approved_at: TODO
subjective_audio_pcm_sha256: TODO
subjective_audio_evidence: TODO
codex_credit_plan: TODO
user_reported_timecodes: TODO
qa_operator: TODO
qa_completed_at: TODO
delivery_status: BLOCKED

Allowed row status values are `PASS`, `N/A`, `FAIL`, and `TODO`. `N/A` requires a reason. `subjective_audio_mode` must be `REVIEWER_DIRECT_LISTEN` or `USER_DIRECT_LISTEN`. The approval must identify the approver, timestamp, decoded-audio SHA-256, and specific evidence. Only a report whose 15 rows are all `PASS` or justified `N/A` may set `delivery_status: AWAITING_INDEPENDENT_REVIEW`. This status is not final approval; a distinct sub-agent must still approve the hash-bound independent review report.

| ID | Check | Status | Evidence / measurement | Deviation or N/A rationale |
|---|---|---|---|---|
| QA01 | Record the governing script, actual spoken-dialogue authority, blueprint, reference film, speaking speed, portrait attributes, subtitle style, shot-to-script mapping, and provenance/role of every audio stem. | TODO | TODO | |
| QA02 | Verify exact dialogue speed on video and audio; use source-waveform cut points; finish silence, breath, false-start, retake, glance-away, and head-turn cleanup; preserve subject, action, number, unit, object, word onsets, and word tails before subtitle timing. Cite objective waveform/ASR evidence plus the accepted subjective-audio approval for naturalness and clean word boundaries. | TODO | TODO | |
| QA03 | Confirm each timeline beat fulfills its stated narrative function and uses the approved A-roll/B-roll asset mapping. | TODO | TODO | |
| QA04 | Confirm every retrieved technique passes its library `use_when` and `do_not_use_when` gates. | TODO | TODO | |
| QA05 | Inspect frames around every revised cut; reject ghosting, repeated tails, lingering alpha, double images, and turn-away frames. | TODO | TODO | |
| QA06 | Verify each callout points to the correct target, stays inside platform-safe bounds, and has its approved motion treatment. | TODO | TODO | |
| QA07 | Compare portrait scale and position against approval, keep the full face and both eyes visible, and confirm continuous speaker presence through B-roll and a natural opening handoff unless an intentional absence is approved. | TODO | TODO | |
| QA08 | Compare every subtitle against the locked final spoken audio—not the reference script—and verify font file, visible glyph height, outline, color, line breaks, translation, timing, and shot-specific placement. Cite objective transcript/timing evidence plus the accepted subjective-audio approval where listening judgment is required. | TODO | TODO | |
| QA09 | Confirm the full-duration Codex credit remains legible in the approved top safe area unless opted out. | TODO | TODO | |
| QA10 | Review the opening, ending, representative midpoints, every transition, every callout, and every user-reported timecode or named moment in the actual final render. For sound-dependent moments, cite the accepted subjective-audio approval and the corresponding objective probes. | TODO | TODO | |
| QA11 | Confirm the approved music plan is present throughout the intended sections; solo every music/SFX stem and confirm it comes from a recorded clean source with no intelligible speech; record dialogue LUFS, representative music-only LUFS, their LU difference, final-mix LUFS/true peak, transition duration, music-only coverage duration, full audio decode, stream count, duration, silence scan, ASR, and decoded-audio SHA-256. Use `REVIEWER_DIRECT_LISTEN` or hash-bound `USER_DIRECT_LISTEN` to judge the actual final mix at the opening, representative middle, ending, and every music transition for doubled/residual voice, missing music, unintended silence, bad fades, abrupt level changes, or masked dialogue. For creator-led spoken shorts, start from the approved target of dialogue near -19.7 LUFS, music-only sections -27.7 to -26.9 LUFS (about 7–8 LU below dialogue), final mix near -19.5 LUFS and true peak no higher than -1.5 dBFS; the user's listening approval remains authoritative. | TODO | TODO | |
| QA12 | Verify the cover through its separate `<cover-stem>-qa.md` checklist: exact governing wording, real portrait source, grading, hierarchy, underline, safe margins, output dimensions, and mobile-thumbnail readability; add no unrequested marks or decorations. Cite the validated cover QA report as evidence. | TODO | TODO | |
| QA13 | Obtain approval before replacing the canonical cover or syncing/publishing it, then verify the versioned and canonical finals match. | TODO | TODO | |
| QA14 | Decode the entire final video and audio. Confirm dialogue, subtitle, portrait, video, and audio durations reach the intended ending; record dimensions, frame rate, audio-stream count, sample rate, loudness, and true peak; reject clipping or truncation. | TODO | TODO | |
| QA15 | Preserve sources, place the master and cover in the approved location, and verify delivered files match the validated files. | TODO | TODO | |

## Approved deviations

- None, or list the approving instruction and affected QA row IDs.

## Validator result

- Preflight command: `python3 <skill-directory>/scripts/validate_final_qa.py --preflight /absolute/path/to/<final-master-stem>-qa.md`
- Final gate command: `python3 <skill-directory>/scripts/validate_final_qa.py /absolute/path/to/<final-master-stem>-qa.md /absolute/path/to/<final-master-stem>-independent-review.json`
- Result: PENDING
