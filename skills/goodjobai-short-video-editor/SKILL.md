---
name: goodjobai-short-video-editor
description: Analyze, direct, edit, and verify creator-led vertical short videos from scripts, A-roll, B-roll, screenshots, screen recordings, reference films, subtitles, callouts, cutout portraits, music, and covers. Use when the user asks to 剪短影音、剪口播、編排 A-roll / B-roll、先做剪輯腳本或導演藍圖、人物去背、合成螢幕錄影、燒字幕、加特效、配 2–3 首音樂、修轉場殘影、製作 Reels 封面、依時間碼修改成片、或對完成影片做視聽 QA。
---

# Good jobAI Short Video Editor

## First-run asset setup

Before asset-dependent editing, read `user-assets.local.yaml` in this skill directory. If it is missing, copy `user-assets.example.yaml` to that path and ask the user for absolute local paths to properly licensed music and a font. Validate that every configured path exists and that the matching `license_confirmed` value is `true`. Never copy, upload, commit, or redistribute those external assets.

Do not silently invent or download replacement assets. Proceed without music or with a system font only when the matching `allow_*` setting is `true` or the user explicitly chooses that mode. Read `references/user-style.md` for the complete setup and calibration rules.

Run one complete workflow: **Analyze → Direct → Retrieve → Execute → Editor QA → Independent review → Release**.

Treat content analysis and editing direction as stages of this skill, not separate skills. Treat assets, effects, transitions, captions, sound effects, music, and execution recipes as retrievable libraries, not as the director.

## Governing principle

Direct the complete viewing experience, not only the effects. At every moment decide:

- what the audience sees: A-roll, B-roll, split composition, text, UI detail, cover frame, or intentional visual rest;
- what the audience hears: dialogue, room tone, music, sound effect, or intentional silence;
- what the audience should notice, understand, or feel;
- why a cut, overlay, effect, or transition is needed.

Never begin by choosing effect names. Establish the content function and visual intent first, then retrieve the lightest technique that fulfills them.

## Authority and approval

Use this precedence order:

1. The user's latest explicit instruction or approved timecoded feedback.
2. The current approved script, shot mapping, and cover fields.
3. The current approved editing blueprint or reference film.
4. `references/user-style.md` defaults.

Preserve every approved attribute unless the feedback names it. Treat portrait scale and position, subtitle style and placement, speaking speed, music choice, and cover design as independent attributes.

Before destructive cuts, canonical-file replacement, publishing, or Drive sync, obtain approval. For a normal edit, present the editing blueprint for approval before materially changing the cut. If the user explicitly asks for autonomous execution or provides a sufficiently exact approved blueprint, proceed without another planning pause.

## Phase 1 — Analyze content and inventory assets

Do not choose effects in this phase.

1. Inspect the script, transcript, A-roll, B-roll, screenshots, screen recordings, music, reference films, existing edit, and timecoded feedback.
2. Separate spoken content from visual-direction notes. Never subtitle direction notes.
3. Treat the original spoken A-roll as the dialogue authority. Use the script and ASR transcript as references; never use either to replace, invent, or time final spoken wording.
4. Analyze the goal, audience, content type, hook, structure, key claims, emotional curve, pacing, humor, proof, reveal, CTA, speaker tone, emphasis lines, and removable pauses or retakes. When shortening, preserve each necessary semantic anchor: subject, action, number, unit, and object. Read every concatenated sentence for meaning before accepting the cut.
5. Build an asset inventory. Give each usable item a stable ID and record its description, type, duration, content tags, visual targets, quality limits, and suitable narrative uses. For every audio asset, also record provenance, intended role, whether it is a clean stem or mixed master, and whether it contains intelligible speech.
6. Map transcript or script phrases to candidate A-roll and B-roll assets. Mark missing evidence, visuals, or clean audio stems explicitly; do not invent or reconstruct an asset from a mixed master. Use `short-video-broll-recorder` when a required screen recording or B-roll asset must be produced before editing.

Read `references/editing-blueprint.md` for the required analysis, inventory, and timeline schemas.

## Phase 2 — Direct the viewing experience

Create an editing blueprint before execution. For every beat or shot, specify:

- final-timeline range and spoken phrase;
- narrative function and intended audience response;
- primary visual source and asset ID;
- A-roll/B-roll relationship, crop, layout, and focal target;
- dialogue, music, SFX, and intentional silence;
- the source ID and clean/mixed status of every planned audio layer;
- subtitle/callout requirements;
- pacing and intensity;
- enhancement intent such as attention, clarification, comparison, comedy, realization, reveal, transition, or conversion;
- constraints and acceptance evidence.

The blueprint must answer **what the audience sees, hears, and notices** before it names an effect. Use full-screen B-roll only when it improves comprehension, proof, pacing, or emotion. Otherwise retain A-roll and use supporting material beside or over it. Preserve dialogue continuity under B-roll unless the design intentionally changes the audio. For creator-led spoken videos, keep the user visually present through B-roll with the approved cutout treatment unless the blueprint explicitly calls for an intentional absence.

Present the plan in plain language plus a concise timeline table. Surface uncertain mappings and missing assets. Obtain approval as required by the authority rules.

## Phase 3 — Retrieve assets, techniques, and recipes

Retrieve only after the blueprint establishes intent.

Read `references/technique-library.md` when the blueprint calls for an opening treatment, text animation, callout, transition, or another reusable enhancement. Treat each entry's `use_when` and `do_not_use_when` rules as selection gates, not suggestions.

1. For a visual need, query the asset inventory by meaning, visual target, duration, and quality.
2. For an enhancement need, query the relevant technique library by intent, emotion, intensity, pacing, source type, and constraints.
3. Rank candidates by narrative fit, legibility, continuity, available source quality, production cost, and compatibility with approved style.
4. Select the simplest sufficient technique. Effects must support attention or meaning; do not decorate every beat.
5. Read or create an execution recipe only after selecting a technique. A recipe specifies exact inputs, timing, parameters, safe-area rules, audio treatment, and QA evidence.

If no formal library exists yet, use the schema in `references/editing-blueprint.md` to create a project-local inventory and decision log. Do not pretend a technique or asset was retrieved from an established library.

## Phase 4 — Execute in dependency order

1. Preserve sources and work in the project delivery or `edit/` directory.
2. Before rendering the review master, copy `assets/final-video-qa-checklist.md` beside the planned final master and name it `<final-master-stem>-qa.md`. Fill in its project metadata immediately; do not wait until delivery to create it.
3. Finish dialogue cuts, silence removal, retake cleanup, and approved speed changes first. Set cut boundaries from the clean source waveform and inspected frames, not ASR timestamps alone. Keep short handles so silence removal does not clip word onsets or tails.
4. Lock the final dialogue timing only after confirming that every concatenated sentence preserves its necessary semantic anchors and sounds natural. Create the subtitle transcript from this locked dialogue edit, then remap the approved blueprint to the final timeline.
5. Compose A-roll and B-roll, then portraits, zooms, UI focus moves, callouts, transitions, and other enhancements.
6. Verify duration and frame-rate parity between the locked dialogue, subtitle timeline, B-roll timeline, and cutout portrait before starting another expensive render stage.
7. Burn subtitles only after timing and visual overlays are settled.
8. Build music and SFX only from clean standalone stems around narrative turns while keeping the complete voice track dominant. Include at least one approved background-music track in creator-led spoken videos unless the user explicitly opts out. Never extract or reconstruct a music bed from a master that contains dialogue.
9. Render a review master and inspect it before producing the delivery master.
10. Create the cover from the approved script and reference direction. Before showing it, copy `assets/cover-qa-checklist.md` beside the cover as `<cover-stem>-qa.md`, complete every applicable row from the actual full-resolution cover and mobile proof, and run `scripts/validate_cover_qa.py`. Present only a validated versioned review draft; replace the canonical cover only after approval.

### Subtitles and overlays

- Derive subtitle wording and timing from the locked final dialogue edit. Use the script only to resolve intent or spelling; never subtitle a line that is absent from the final audio.
- Place subtitles per shot. Keep the Chinese-English pair clear of faces, mouths, active callouts, prices, links, buttons, and narrated UI targets.
- Include a natural English translation beneath every spoken Chinese subtitle unless the user opts out. Move both lines together.
- For an approved 1080×1920 user style, read `references/user-style.md`. Use its verified font asset and current size baseline; inspect rendered glyph height rather than trusting numeric font size alone.
- Show `本片由 Codex 製作剪輯` for the full duration unless the user opts out. Keep it in the verified top safe area.
- Give circles, arrows, labels, and metric callouts an intentional entrance, draw-on, pulse, or camera move unless a static treatment is approved.

### Portraits, B-roll, and transitions

- Default to continuous speaker presence: retain full A-roll or the approved cutout portrait through B-roll unless an intentional absence is specified. Inspect the opening handoff so the speaker does not appear to vanish and reappear.
- Keep the full face and both eyes inside frame. Move an approved portrait without silently changing its scale.
- Protect the narrated UI target throughout each crop or move.
- Preserve A-roll audio continuity when B-roll replaces the picture.
- Reject ghost frames, repeated tails, lingering alpha, double images, or turn-away frames. Prefer a clean cut when a transition adds no narrative value.
- Inspect several full-resolution frames within roughly 0.1–0.2 seconds on both sides of each revised cut.

### Music and sound

- Include at least one clean approved background-music track by default. Use 2–3 tracks when distinct narrative sections justify them and the approved style supports it. Omit music only when the user explicitly opts out; do not silently deliver a music-free replacement because a stem is missing.
- Accept music, SFX, and room tone only from clean standalone sources whose provenance is recorded. Never use a mixed master containing dialogue as a non-dialogue stem, even after center cancellation, source separation, filtering, or phase subtraction.
- Solo every non-dialogue stem before mixing. Reject it if any intelligible speech remains. When no clean music source exists, mark the asset missing and omit music from the review or request the source; do not fabricate a replacement from an old final.
- Change music at narrative turns, not equal intervals. Trim leading silence, normalize perceived loudness, keep speech dominant, and use clean fades.
- Use the user's approved spoken-short balance as the default calibration target: dialogue near `-19.7 LUFS`, representative music-only sections between `-27.7` and `-26.9 LUFS`, therefore music roughly `7–8 LU` below dialogue; final mix near `-19.5 LUFS` with true peak no higher than `-1.5 dBFS`. Treat these as measured output targets, not universal fader values.
- Treat source gain and crossfade values as track-specific. Whenever a track, dialogue master, or mixer changes, remeasure the stems and final mix against the output targets above.
- Listen to candidate tracks. The user's listening judgment overrides filenames, metadata, and similarity guesses.
- Listen to the actual final mix at the opening, representative middle sections, ending, and every music transition. Audio-stream count, loudness, peak, silence detection, transcription, and successful decode cannot prove that doubled or residual speech is absent.
- Measure transition points from an approved reference film when one is provided.

### Cover

- Deliver a 1080×1920 cover unless the user opts out.
- Read `references/user-style.md` before selecting the frame, grading, typography, underline, or layout. Treat an existing project cover as a candidate only: recheck it against the current script and checklist before presenting it, and never imply that an unverified old draft was newly created.
- Treat explicit script cover title and subtitle as authoritative. Do not replace them with the spoken hook.
- Use a real source frame of the person. Do not generate or alter their identity, facial structure, or expression.
- Render wording and logos deterministically from verified assets. Do not use image generation for exact text or brand marks.
- Compare the full-resolution draft and a mobile-feed thumbnail against the approved reference. Read `references/user-style.md` for the current hierarchy and grading rules.
- For the current approved layout family, keep the face and gesture dominant in roughly the upper two-thirds; group the white subtitle, its closely attached underline, and the larger yellow main title in the lower third. Follow a newer supplied reference when its geometry differs.
- Treat `assets/cover-qa-checklist.md` as the authoritative cover checklist. Record governing cover fields, source-frame provenance, font, dimensions, mobile proof, and versioned-versus-canonical status.

## Phase 5 — Verify and deliver

Treat `assets/final-video-qa-checklist.md` as the authoritative delivery checklist. Do not replace it with a prose claim that the video was checked.

1. Inspect the actual final render, not only the timeline, blueprint, stems, code, intended settings, or automated measurements. Complete subjective listening through one of the two accepted paths below and produce evidence during the current run. Never claim that an agent listened when its interface cannot play audio.
   - `REVIEWER_DIRECT_LISTEN`: an independent reviewer with audio-playback capability listens continuously to the exact final audio.
   - `USER_DIRECT_LISTEN`: the user listens to the exact candidate and explicitly approves its subjective audio. Bind that approval to the candidate's decoded-audio SHA-256 so a later visual-only render may reuse it only when the decoded audio is byte-identical. A changed audio hash requires fresh approval.
   Automated decode, ASR, waveform, silence, stream-count, loudness, peak, and audio-hash checks remain mandatory in either path. They support but never impersonate subjective listening.
2. Complete all 15 rows. Use `PASS` only with inspected or measured evidence. Use `N/A` only when the item genuinely does not apply and write the reason. `TODO`, `FAIL`, blank status, missing evidence, or an unapproved deviation blocks final delivery.
3. Evidence must identify what was checked and where. Use timecodes or frame ranges for visual/audio review; file paths, screenshots, logs, or measurements for technical checks; and the governing instruction for approved exceptions. Include every user-reported timecode or named moment as a mandatory inspection point. A generic statement such as `checked`, `looks good`, or `done` is not evidence.
4. Set `delivery_status: AWAITING_INDEPENDENT_REVIEW` only after the editor report reflects the completed inspection. Run the editor preflight:

   ```bash
   python3 <skill-directory>/scripts/validate_final_qa.py --preflight /absolute/path/to/<final-master-stem>-qa.md
   ```

5. Treat `EDITOR QA PREFLIGHT PASSED` only as permission to request independent review. It is not permission to release.

### Independent sub-agent review gate

1. After editor preflight passes, spawn a sub-agent that did not edit the candidate. Give it the exact release candidate, cover, governing inputs, editor QA report, and `assets/final-video-independent-review.json`. Do not give it an expected verdict or ask it to confirm the editor's conclusion.
2. Require the reviewer to remain read-only and inspect the exact candidate from start to end. Use `CONTINUOUS_PLAYBACK` when the interface can play motion. Otherwise use `FULL_DECODE_FRAME_INSPECTION`: decode the complete video, inspect dense samples spanning the entire duration, inspect consecutive full-resolution frames around every enumerated cut, transition, callout, subtitle change, user-reported moment, opening, and ending, and record those ranges as evidence. Lack of motion playback alone is not a blocker when this coverage is complete. If the interface supports audio playback, listen continuously and use `REVIEWER_DIRECT_LISTEN`. If it does not, verify an `USER_DIRECT_LISTEN` approval bound to the candidate's exact decoded-audio SHA-256, then independently verify full audio decode, stream count, duration, ASR, silence, loudness, true peak, and every objective audio requirement. Reviewing only the editor's prose is insufficient.
3. Require the sub-agent itself to create `<final-master-stem>-independent-review.json` from the supplied template. The editor or parent agent must not author, complete, or change the review verdicts on the sub-agent's behalf. Record the actual sub-agent ID and run/task ID.
4. Use `VERIFIED` only when the reviewer independently finds no issue and records specific evidence. Lack of agent audio playback alone is not a blocker when a valid hash-bound `USER_DIRECT_LISTEN` approval exists and all objective audio checks pass. Lack of continuous motion playback alone is not a blocker when `FULL_DECODE_FRAME_INSPECTION` covers the full duration and every mandatory boundary. `REJECTED`, any unresolved `UNVERIFIABLE`, any finding, incomplete review coverage, missing subjective audio acceptance, mismatched audio hash, missing evidence, or a reviewer who is also the editor blocks release. The user's audio approval covers listening judgment only; it never waives visual, structural, or technical defects.
5. If review blocks, keep the media labeled `review draft`, fix the issue, complete a new editor QA cycle, and request a new independent review. Prefer a fresh sub-agent for each materially changed render. Never coach a reviewer toward approval. Continue until all 15 rows are independently `VERIFIED` with no findings.
6. Any media, cover, or editor-QA change after review invalidates the review. Do not reuse or edit an old approval; create a new review report bound to the new hashes.
7. Immediately before release, run the two-report gate:

   ```bash
   python3 <skill-directory>/scripts/validate_final_qa.py /absolute/path/to/<final-master-stem>-qa.md /absolute/path/to/<final-master-stem>-independent-review.json
   ```

8. Treat exit code `0` and `INDEPENDENT QA GATE PASSED` as the only permission to call, rename, copy, sync, publish, or report the candidate as `final`, `delivery master`, `approved`, or `complete`. A preflight pass, editor self-approval, sub-agent prose message without the report, a stale/mismatched candidate hash, or a stale/mismatched decoded-audio hash never permits release.
9. Deliver the exact hash-validated candidate, cover, editor QA report, cover QA report, and independent review report together. Include their paths and any intentional approved deviations in the handoff. Missing any required report means the deliverable is incomplete.

## Related skills

- Use `short-video-script` when the spoken structure or source script needs revision rather than editing alone.
- Use `short-video-broll-recorder` to actually capture and verify missing screen recordings or B-roll; this skill consumes those assets and assembles them into the final edit.
- Use `imagegen` only for allowed raster support such as a non-identity background; never use it to replace the user's real face or deterministic cover text.
