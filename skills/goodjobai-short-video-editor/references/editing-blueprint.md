# Editing Blueprint Schemas

Use these schemas as working artifacts. Keep them concise enough to review; add fields only when the project needs them.

## 1. Content analysis

```yaml
content_type: educational_short
goal: retention_and_conversion
audience: "..."
tone: [energetic, professional]
structure:
  - range: "00:00-00:03"
    function: hook
key_moments:
  - source_time: "00:23.2"
    function: key_insight
emotional_curve:
  - range: "00:00-00:03"
    emotion: surprise
    intensity: high
cta: "..."
cleanup_candidates:
  - source_range: "00:10.4-00:11.2"
    reason: false_start
```

## 2. Asset inventory

```yaml
assets:
  - id: A001
    roll: A-roll
    path: "/absolute/path/to/file"
    source_range: "00:00-00:14.8"
    description: "the user explains the main claim to camera"
    content_tags: [hook, ai, explanation]
    visual_type: talking_head
    visual_targets: [face, hand_gesture]
    suitable_for: [authority, emotional_connection]
    constraints: [head_turn_at_end]
    quality: usable
  - id: B017
    roll: B-roll
    path: "/absolute/path/to/file"
    source_range: "00:03.1-00:11.5"
    description: "Screen recording showing automated research"
    content_tags: [ai_research, automation, proof]
    visual_type: screen_recording
    visual_targets: [search_progress, result_count]
    suitable_for: [demonstration, proof]
    constraints: [small_ui_text, target_near_right_edge]
    quality: usable_with_crop
```

Use `A`, `B`, `IMG`, `AUD`, and `REF` prefixes for A-roll, B-roll, still images, audio, and references. Preserve IDs across blueprint revisions.

## 3. Director timeline

| Final time | Spoken phrase | Function | Audience response | Primary visual | Composition / target | Audio | Text / callout | Enhancement intent | Intensity | Constraints / evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| 00:00–00:02.5 | 「…」 | Hook | Stop scrolling | A001 | Tight A-roll; eyes visible | Dialogue + hook music | Hook caption | Attention | High | Match approved crop |
| 00:02.5–00:05 | 「…」 | Proof | Believe claim | B017 | Full-screen UI; focus result count | A-roll VO continues | Circle result count | Clarification | Medium | Target inside safe area |

Write asset IDs in the timeline. If no usable asset exists, write `MISSING` and describe the needed shot instead of silently substituting unrelated footage.

## 4. Retrieval request and decision log

```yaml
need:
  timeline_range: "00:12.0-00:14.0"
  narrative_function: reveal
  intended_emotion: excitement
  enhancement_intent: product_reveal
  intensity: high
  pacing: fast
  source_type: screen_recording
  constraints: [no_glitch_on_small_text, preserve_ui_legibility]
candidates:
  - technique: flash_reveal
    fit: high
    risk: low
  - technique: glitch_reveal
    fit: medium
    risk: obscures_ui_text
selected: flash_reveal
rationale: "Creates a clear entrance without reducing UI legibility."
recipe: project-local/recipes/flash-reveal.md
```

Possible library dimensions include `intent`, `emotion`, `intensity`, `pacing`, `source_type`, `duration`, `safe_area`, `legibility_risk`, `audio_pairing`, and `recipe_path`.

## 5. Execution recipe

```yaml
name: flash_reveal
inputs: [B017]
timeline_range: "00:12.0-00:14.0"
parameters:
  flash_duration_frames: 3
  scale_start: 1.04
  scale_end: 1.00
audio:
  sfx: soft_whoosh
  duck_music_db: -2
safe_area: "Keep result count and callout fully inside platform-safe bounds."
qa_evidence:
  - inspect_first_frame
  - inspect_peak_flash_frame
  - inspect_last_frame
  - verify_ui_text_legibility
```

Keep the distinction explicit:

- **Skill**: workflow and decision logic.
- **Library**: available assets and techniques.
- **Recipe**: exact execution after a technique is selected.
