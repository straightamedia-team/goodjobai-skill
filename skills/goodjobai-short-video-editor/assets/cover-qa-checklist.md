# Short-Video Cover QA Report

Complete this report from the actual full-resolution cover and a rendered mobile proof. Do not mark a row `PASS` from design intent or an existing filename alone.

cover_qa_version: 1
project: TODO
cover_file: /absolute/path/to/versioned-cover.jpg
governing_cover_fields: TODO
reference_cover: N/A
source_frame: TODO
source_frame_provenance: TODO
verified_font: TODO
mobile_proof: /absolute/path/to/mobile-proof.jpg
qa_operator: TODO
qa_completed_at: TODO
delivery_status: BLOCKED

Allowed row statuses are `PASS`, `N/A`, `FAIL`, and `TODO`. `N/A` requires a reason. Set `delivery_status: REVIEW_READY` for a validated versioned draft or `CANONICAL_READY` only after the user approves canonical replacement.

| ID | Check | Status | Evidence / measurement | Deviation or N/A rationale |
|---|---|---|---|---|
| C01 | Match the main title and subtitle exactly to the current authoritative script cover fields; do not substitute the spoken hook. | TODO | TODO | |
| C02 | Use a real source frame of the person and record its provenance; do not generate or alter their identity, facial structure, or expression. | TODO | TODO | |
| C03 | Inspect the selected face, eyes, expression, gesture, and any held product or screen at full resolution; reject blink, blur, awkward crop, distortion, or obstruction. | TODO | TODO | |
| C04 | Grade the source before typography; keep skin warm, natural, lively, and full-color with adequate thumbnail contrast. | TODO | TODO | |
| C05 | Follow the approved hierarchy unless the script/reference overrides it: face and gesture dominate roughly the upper two-thirds; the white subtitle sits above a closely attached thin underline; the materially larger yellow main title sits below, grouped in the lower third. Measure the subtitle's visible width/height and relative visual weight against the supplied reference; reject a subtitle that is technically readable but visibly underweighted. | TODO | TODO | |
| C06 | Render text deterministically with the verified font asset; reject silent font substitution, malformed glyphs, wrong punctuation, or unintended line breaks. | TODO | TODO | |
| C07 | Keep every text line and underline visually separated from the background and portrait; confirm outline thickness and contrast at full size. | TODO | TODO | |
| C08 | Keep face, eyes, hands or held object, title, subtitle, and underline inside the 1080×1920 platform-safe area with no clipping or edge crowding. | TODO | TODO | |
| C09 | Add no unrequested grayscale/dark wash, logo, category pill, CTA box, icon, sticker, badge, or decoration. | TODO | TODO | |
| C10 | Render and inspect a 270×480 mobile proof; both text levels must remain immediately readable, the white subtitle must retain reference-compatible prominence rather than shrinking into a minor label, and the intended portrait/product relationship must remain recognizable. | TODO | TODO | |
| C11 | Verify the cover is exactly 1080×1920 and the mobile proof is exactly 270×480; reject unintended rotation, stretch, or aspect-ratio change. | TODO | TODO | |
| C12 | Compare the actual full-resolution cover and mobile proof against the approved reference or documented style; record any approved deviation. | TODO | TODO | |
| C13 | Preserve the source and existing covers; save a versioned review draft and do not replace, sync, publish, or label it canonical before the user approves it. | TODO | TODO | |
| C14 | Verify the delivered cover and cited QA evidence are the same files that were inspected. | TODO | TODO | |

## Approved deviations

- None, or list the user's approving instruction and affected cover QA row IDs.

## Validator result

- Command: `python3 <skill-directory>/scripts/validate_cover_qa.py /absolute/path/to/<cover-stem>-qa.md`
- Result: PENDING
