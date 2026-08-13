# Short-video Technique Library

Use this library only after the editing blueprint defines the beat's narrative function, intended audience response, source material, and constraints. Select by content fit before visual novelty.

## `key-point-punch-in`

Quickly enlarge the picture when the current word, phrase, or sentence is the key message the audience should notice and remember. The zoom is an emphasis mark, not general decoration.

```yaml
id: key-point-punch-in
aliases: [重點放大, 關鍵句放大, punch-in, emphasis-zoom]
intent: [emphasize_key_message, direct_attention, improve_recall]
emotion: [important, decisive, confident]
intensity: medium
pacing: phrase_matched
source_type: [talking_head, full_frame_video]
preferred_duration: 0.20-0.35s entrance, then hold through the key phrase
legibility_risk: medium
audio_pairing: none_by_default
reference_basis: an approved punch-in reference, with the timing revised to begin on 「三種」 rather than 「只有三種」
```

### Selection gates

Use only when all are true:

- The exact spoken word, phrase, or sentence is a genuine key point: a conclusion, core claim, memorable number, important contrast, central promise, or takeaway.
- The intended audience response is to pay extra attention and remember that specific message.
- Enlarging the current picture strengthens the hierarchy without hiding the face, subtitles, evidence, UI target, or required overlays.
- The effect can begin on the first meaningful syllable of the exact key phrase.

Do not use when any are true:

- The line is setup, filler, connective wording, a routine explanation, or merely the sentence immediately before the real key point.
- The only purpose is to add motion or prevent the picture from feeling static.
- Several nearby sentences would receive the same treatment and flatten the information hierarchy.
- The crop would remove context or make required visual information harder to understand.

### Motion recipe

1. Identify and record the exact key word or phrase before setting the animation timing.
2. Keep normal scale through the setup words. Begin the punch-in on the first frame or syllable where the key phrase starts; do not include an adjacent modifier unless it is itself part of the emphasis. For example, when the intended emphasis is 「三種」, keep 「只有」 at normal scale.
3. Increase scale quickly over roughly `6-10 frames`, commonly from `1.00` to about `1.12-1.18`, using a smooth decisive move without bounce.
4. Hold the enlarged framing through the end of the key phrase. Return to normal only when the next beat requires it.
5. Keep dialogue, music, subtitles, and persistent credits unchanged by default. Add no impact sound unless the approved reference or tone specifically calls for one.

### QA evidence

- Record the exact phrase that justifies the effect and why it is the beat's key message.
- Inspect the frame before the phrase, the first enlarged frame, the motion midpoint, and the held ending.
- Verify the scale change does not begin on setup wording and lands clearly during the intended key phrase.
- Verify the face, both eyes, subtitles, labels, and essential visual targets remain legible and inside safe bounds.
- Watch the complete sentence with sound and confirm the punch-in makes the key point clearer rather than feeling decorative or late.

## `key-point-circular-mask-isolation`

Isolate the speaker inside a circular video mask on a pure black field, with a white boundary ring and a restrained head breakout. Use the strong change in composition to mark a key message the audience should notice and remember.

```yaml
id: key-point-circular-mask-isolation
aliases: [蒙版突出, 圓形蒙版重點, 人物圓圈突出, circular-mask-emphasis]
intent: [emphasize_key_message, isolate_speaker, create_visual_reset, improve_recall]
emotion: [important, decisive, revelatory, confident]
intensity: high
pacing: phrase_matched
source_type: [talking_head, aligned_cutout_portrait]
preferred_duration: match_the_key_phrase, usually 1.0-3.0s
legibility_risk: medium
audio_pairing: none_by_default
reference_basis: an approved punch-in reference on 「五分鐘你就剪好你的影片了」
```

### Selection gates

Use only when all are true:

- The exact spoken phrase or sentence is a genuine key point, such as a central promise, important conclusion, memorable result, major reveal, or core takeaway.
- The intended audience response is to stop, refocus on the speaker, and recognize that this message carries greater weight than the surrounding explanation.
- The key point benefits from a stronger visual reset and isolation than a normal punch-in provides.
- A clean aligned portrait cutout is available, and the complete face and both eyes can remain readable inside the composition.

Do not use when any are true:

- The line is setup, filler, routine explanation, or a minor detail before the real key message.
- A normal `key-point-punch-in` is already sufficient; choose the lighter technique unless stronger isolation materially improves the hierarchy.
- The beat depends on showing UI, evidence, a product, several people, or environmental context that the circular crop would remove.
- The effect would repeat near another strong mask treatment and make every sentence appear equally important.
- The only purpose is visual novelty or filling an otherwise static section.

### Composition

- Use a circular visibility mask: retain the original video only inside the circle and replace the entire area outside it with pure black.
- Draw a clean white ring along the circular boundary. The circle is the actual crop, not merely a decorative shape behind the person.
- Keep shoulders, torso, arms, and hands clipped wherever they cross the circle. Do not leave stray body pixels on the black background.
- Place an aligned keyed portrait above the ring only where needed for the head breakout. Let the top of the head extend about `10%` of the settled circle diameter beyond the ring while keeping the body inside.
- Use an approved treatment as a practical 1080×1920 reference: a settled circle around `800 px` in diameter. Adapt the exact diameter and position to the shot rather than treating those values as universal.
- Keep bilingual subtitles and persistent credits independent from the masked picture, readable on the black field, and clear of the circle.

### Motion recipe

1. Identify and record the exact key phrase before setting the mask timing.
2. Begin the treatment when the key phrase becomes meaningful; do not spend the strong visual change on preceding setup words.
3. Start the circle larger and contract once to its settled size over roughly `0.25-0.35 s`. Use a clean decisive motion without repeated bouncing.
4. Reveal the head breakout during the contraction or immediately as the circle settles. Keep the keyed edge stable and prevent the white ring from showing through the hair.
5. Hold the settled composition through the end of the key phrase, then cut or transition according to the next narrative beat.
6. Preserve dialogue and music by default. Add no impact sound unless the approved tone or reference specifically calls for one.

### QA evidence

- Record the exact key phrase and explain why it warrants stronger emphasis than a normal punch-in.
- Inspect the start, contraction midpoint, settled frame, representative held frame, and ending.
- Verify the entire area outside the circle is pure black except for approved subtitles, credits, and the limited head breakout.
- Verify the ring remains clean behind the hair, the keyed edge has no gray fringe or alpha residue, and no shoulders, arms, torso, or hands escape the mask.
- Measure the settled circle and confirm the head-top breakout is approximately `10%` of its diameter without cropping the face or either eye.
- Watch the complete phrase with sound and confirm the mask makes the key message feel more important rather than arbitrary or decorative.

## `opening-topic-title-drop`

Use a cutout foreground portrait with a large, full-frame title composition behind it. Drop the complete title composition into place as one rigid group, then give it one restrained rebound.

```yaml
id: opening-topic-title-drop
aliases: [主題字整組掉落, 開頭大標掉落, title-card-drop]
intent: [stop_scroll, establish_topic, emphasize_main_title]
emotion: [bold, energetic, decisive]
intensity: high
pacing: fast
source_type: [talking_head, cutout_portrait]
preferred_duration: 0.45-0.70s
legibility_risk: high
audio_pairing: optional_short_whoosh_and_soft_impact
```

### Selection gates

Use only when all are true:

- Place it at or very near the opening to announce one clear, declarative main topic, claim, or title.
- Make the emphasized wording understandable as a topic without depending on an unanswered spoken question.
- Use a source frame that supports a clean portrait cutout and leaves enough negative space to compose the complete wording behind or around the person.
- Let the large topic treatment materially improve stop-scroll attention and immediate comprehension.

Do not use when any are true:

- The opening is phrased as a question or depends on a question to create curiosity, suspense, or a delayed reveal.
- The copy contains several competing messages, qualifications, or a sentence too long to read during the entrance.
- The portrait, hands, or essential prop would hide key words, or fitting the copy would require shrinking it until it no longer feels like a full-frame title.
- The beat is explanation, proof, UI demonstration, or a minor transition rather than a main-topic announcement.

### Composition

- Use the original A-roll as the background and place a clean cutout of the same portrait in the foreground. Keep the entire title layer between them.
- Fill the useful frame with the title, but preserve the full meaning of every phrase. Arrange words around the portrait silhouette so the person does not block essential wording.
- Build one coherent title composition from a small setup line, one dominant keyword or title, and at most one supporting line when the copy calls for it. Do not add unrelated credits, logos, or tool names.
- Keep the portrait visually dominant and the face unobstructed. Retain both eyes inside frame and inspect hair, shoulders, hands, and transparent edges for cutout defects.
- Keep normal spoken bilingual subtitles independent from the title composition. Prevent collisions at the settled position and throughout the fall.

### Motion recipe

1. Lay out every title element at its final settled position first.
2. Parent or calculate all title elements as one rigid group. Apply the exact same vertical offset and timing to every element; never stagger words or let individual lines fall separately.
3. Hold the group above frame briefly, then drop the complete composition together over roughly `0.25–0.35 s`.
4. Overshoot the final position by approximately `12–24 px` at 1080×1920.
5. Rebound once and settle over roughly `0.12–0.18 s`. Do not add repeated bouncing.
6. Keep the portrait layer stationary in front while the title falls behind it.
7. If sound supports the tone, use one short whoosh during the fall and a restrained soft impact at the overshoot. Keep dialogue dominant.

Adapt exact timing to the reference film and spoken cadence. Preserve the rigid-group behavior even when values change.

### QA evidence

- Inspect a frame before entry, during the fall, at maximum overshoot, after rebound, and after settling.
- Verify all title elements begin together, maintain their relative spacing throughout, and settle together.
- Verify the complete wording remains readable and no essential word is hidden by the portrait.
- Verify the title and cutout remain inside platform-safe bounds with no clipping, alpha residue, double image, or edge chatter.
- Verify the animation is used for a declarative main topic rather than a question-led hook.
- Watch the opening at full speed with sound and confirm the effect improves immediate topic comprehension instead of competing with speech.

## `negative-emotion-center-shrink`

Shrink only the picture progressively toward the exact center while the normal subtitle and persistent overlay layers remain fixed at their approved size and position. Let black space open symmetrically around the shrinking picture so the frame feels emotionally deflated, diminished, withdrawn, or stunned.

```yaml
id: negative-emotion-center-shrink
aliases: [負面情緒中央縮小, 沮喪收攏, 失望縮小, 吃驚後縮小, negative-reaction-shrink]
intent: [express_negative_turn, emotional_deflation, disappointment_reaction, stunned_realization]
emotion: [negative, discouraged, disappointed, dejected, shocked_negative, stunned_negative]
intensity: medium
pacing: phrase_matched
source_type: [talking_head, full_frame_video]
preferred_duration: match_the_negative_phrase_or_reference_cadence
legibility_risk: medium
audio_pairing: none_by_default
reference_basis: the negative or disappointed sentence emotion in the user's supplied Reel reference
counterexample: an ordinary CTA line was a technical test only and is not an emotional use case
```

### Selection gates

Use only when all are true:

- The spoken word, phrase, sentence, facial reaction, or immediate context carries a clearly negative emotional turn: discouragement, dejection, disappointment, loss, failure, regret, disbelief with negative valence, or a shocked realization that lands negatively.
- The intended audience response is to feel the subject's energy collapse, emotional distance increase, or the moment become smaller, emptier, lonelier, or more deflated.
- The shrinking composition supports the meaning of the line rather than merely adding motion.
- The emotional valence is established from the actual script, performance, and context. A surprising line qualifies only when the surprise is negative, disappointed, or disheartening—not merely novel, exciting, or impressive.

Do not use when any are true:

- The line is neutral, positive, celebratory, explanatory, instructional, persuasive, or a routine CTA.
- The beat expresses positive surprise, excitement, confidence, authority, urgency, or a successful reveal.
- The only reason to use it is that a previous technical test placed the effect on a similar timeline position.
- The candidate is an ordinary link, comment, follow, purchase, or conversion instruction without negative emotion. That line was used only to test timing, centering, scale, and subtitle independence; it must never be treated as a semantic precedent.
- Shrinking the picture would make required evidence, UI targets, faces, products, or safety-critical text too small to understand.

### Composition

- Keep the 1080×1920 output canvas fixed. Recalculate the picture's horizontal and vertical offsets on every frame so all four edges converge symmetrically toward the exact canvas center.
- Reveal a clean black surround unless a newer approved reference explicitly establishes another background treatment.
- Keep ordinary Chinese and English subtitles, the Codex credit, and any explicitly approved persistent overlays independent from the picture transform. Do not scale or drift them with the picture.
- Preserve the face and both eyes inside the shrinking picture. Do not introduce a separate portrait crop or silently reframe the subject unless the blueprint approves it.
- Treat final scale as an execution parameter derived from the approved reference and emotional intensity, not as a permanent semantic rule. A stronger shrink may communicate deeper defeat; a lighter shrink may suit restrained disappointment.

### Motion recipe

1. Align the start with the first frame on which the negative emotion becomes legible in the words, delivery, expression, or contextual reveal. Do not start early merely to fit a desired duration.
2. Match the motion length to the negative phrase or measured reference cadence. If the phrase is shorter than an earlier test, shorten the animation instead of borrowing unrelated preceding dialogue.
3. Shrink continuously toward the exact center. Use a smooth monotonic curve or reference-matched constant motion; never wobble, bounce, zoom back in, or drift toward a corner.
4. When the direction calls for continuous motion through the ending, map the first transformed frame to the start scale and the final transformed frame to the end scale exactly. Inspect the last three frame sizes and reject a duplicate terminal size or held frame.
5. Keep dialogue and existing music unchanged by default. Add no comedic pop, impact, or upbeat whoosh unless a newer approved reference specifically includes it and the emotional premise still fits.

Adapt duration, curve, and end scale to the approved negative-emotion reference. Do not promote values from exploratory edits into defaults without the user's explicit approval.

### QA evidence

- Record the exact negative word, phrase, sentence, facial reaction, or contextual reveal that justifies the effect and label its emotional valence.
- Compare the candidate's emotion against the negative/disappointed sentence in the user's supplied reference, not against an unrelated CTA test.
- Inspect the frame before the emotional turn, the first transformed frame, representative middle frames, and the final three transformed frames.
- Verify the picture remains centered with symmetric black margins and decreases monotonically in size.
- Verify every subtitle and persistent overlay preserves its approved size, position, wording, timing, and legibility.
- Reject the technique if a neutral or positive line still reads naturally without the emotional-deflation metaphor; use a different enhancement or no effect.
- Watch the complete emotional beat with sound and confirm the shrink reinforces disappointment, discouragement, or negative shock rather than looking decorative or arbitrary.
