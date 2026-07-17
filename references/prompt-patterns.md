# Prompt Patterns

Use one pattern as a starting structure. Replace bracketed fields with user-supplied values. If unresolved placeholders remain, label the result as a draft rather than ready.

## Product Image

```text
Deliverable: [intended asset]
Product: [product and immutable attributes]
Composition: [viewpoint, framing, placement]
Environment and lighting: [background, light, material response]
Exact text and brand assets: [verbatim supplied content and placement]
Constraints: Preserve product geometry and supplied label details. Add no unsupported claims, extra text, unrelated logos, or watermark.
```

## Text Poster

```text
Deliverable: [format and use]
Subject: [topic and visual subject]
Exact text: Render exactly "[original-language headline]" and "[original-language supporting copy]". Do not translate, paraphrase, repeat, or add text.
Layout: [visual hierarchy, placement, negative space]
Style: [one coherent direction, colors, lighting]
Constraints: Keep every literal legible, high contrast, and free from decorative overlap.
```

## Infographic

```text
Deliverable: A [orientation] infographic for [audience].
Facts: Present exactly [supplied facts and data]. Do not infer or add facts.
Layout: [reading order, sections, labels, visual hierarchy]
Visual system: [icons, diagrams, color coding]
Exact text: Preserve every supplied title, label, unit, and value in its original language.
Constraints: Clear reading order, sufficient contrast, no extra statistics, no watermark.
```

## Single-Reference Edit

```text
Image 1: [identify the base image and its role].
Change only: [requested edit].
Preserve exactly: [identity, geometry, pose, composition, labels, camera angle, or other invariants].
Integration: Match the source lighting, shadows, perspective, scale, texture, and material behavior.
Constraints: Keep everything else unchanged. Add no extra text or watermark.
```

## Multi-Reference Edit

```text
Image 1: [base subject or scene and role].
Image 2: [secondary source and role].
[Continue for every input image.]
Operation: [apply, transfer, place, or combine a named element from one indexed image into another].
Change only: [requested changes and source-to-target mapping].
Preserve exactly: [base-image invariants and secondary-source attributes].
Integration: Match lighting, shadows, perspective, scale, occlusion, texture, and material behavior.
Constraints: Do not swap image roles or alter unrelated content.
```

## Portrait

```text
Deliverable: [portrait type and use]
Subject: [appearance, wardrobe, identity constraints]
Composition: [camera angle, crop, pose, gaze]
Setting and lighting: [environment, mood, light]
Style: [single coherent treatment]
Constraints: [reference-image preservation, exclusions, no watermark]
```

## UI Mockup

```text
Deliverable: A presentation-ready [platform] concept mockup for [use case].
Screen and goal: [primary workflow]
Information hierarchy: [regions, controls, labels, content priority]
Design direction: [visual system and density]
Exact copy: [verbatim supplied UI text]; otherwise use concise generic content.
Constraints: Readable labels and spacing; concept only, not a production specification; no watermark.
```

## Image Series

Do not request all final images in one generation. Produce this sequence:

```text
Anchor prompt - Image 1
Subject invariants: [identity, proportions, wardrobe or product geometry]
Series invariants: [palette, visual style, environment logic, aspect ratio]
Scene 1: [first narrative beat, pose, and composition]
Constraints: Establish the canonical reference. No redesign, extra text, or watermark.

Edit prompt - Image N
Use the accepted anchor image as Image 1.
Preserve exactly: [repeat every subject and series invariant].
Change only: [scene N, pose, action, viewpoint, or narrative beat].
Constraints: Do not redesign the subject or drift from the established palette and style. No extra text or watermark.
```
