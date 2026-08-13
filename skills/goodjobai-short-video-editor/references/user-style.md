# User Style and Local Asset Setup

Read this file when selecting subtitles, music, credits, color treatment, or covers for a user who has not supplied a newer project-specific reference.

## Required local setup

1. Read `user-assets.local.yaml` from this skill directory before editing.
2. If it is missing, copy `user-assets.example.yaml` to `user-assets.local.yaml` and ask the user for absolute local paths.
3. Use a font or music track only when its path exists and the matching `license_confirmed` value is `true`.
4. Do not copy, upload, commit, or redistribute the referenced files.
5. If setup is incomplete, pause asset-dependent work and ask the user to finish it. Proceed without music or with a system font only when the matching `allow_*` value is `true` or the user explicitly chooses that mode.

## Font calibration

- Treat the configured font as the user's preferred subtitle and cover font.
- Render a full-resolution frame before accepting it. Measure visible glyph height, outline weight, line length, and mobile readability instead of assuming that one numeric size transfers between fonts.
- Keep English translations subordinate to the primary subtitle and move both lines together per shot.
- When system-font mode is approved, choose a readable locally installed font that supports every required glyph and record the exact family in the editing blueprint and QA report.

## Music selection

- Treat configured tracks as candidates, not automatic choices. Listen to each clean standalone source and record its provenance and narrative role.
- Use one track when it supports the whole story. Use two or three only when narrative turns justify the changes.
- Reject any stem containing intelligible speech. Never reconstruct music from a mixed master that includes dialogue.
- Keep dialogue dominant, trim leading silence, use clean fades, and measure the final mix.

## Credits, grading, and covers

- Ask the user whether a persistent production credit is required and record the exact approved wording. Do not invent a model version or creator name.
- Derive grading and cover direction from the current source footage, script, and approved references. Preserve the real person's identity and use deterministic text rendering.
- Validate the cover at full resolution and as a mobile thumbnail before presenting it.
