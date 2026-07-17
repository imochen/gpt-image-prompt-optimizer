---
name: gpt-image-prompt-optimizer
description: Optimize user ideas and existing prompts for OpenAI GPT Image 2. Use when a user asks to improve, structure, rewrite, adapt, or validate an image-generation prompt for GPT Image 2, including posters, product images, portraits, infographics, UI mockups, multi-reference edits, and consistent image series. Return a Chinese explanation plus English instruction prose while preserving literal user-supplied text in its original language. Support fidelity mode by default and creative-enhancement mode only when explicitly requested. Optimize prompts only; do not generate images.
---

# GPT Image Prompt Optimizer

Turn a user's image goal into a precise, executable GPT Image 2 prompt without silently changing their intent. This is a prompt-only skill: do not invoke image generation, an API, web search, or a community prompt library as part of optimization.

## Workflow

1. Determine the mode. Use fidelity mode unless the user explicitly requests creative enhancement, exploration, or a stronger visual direction.
2. Identify the task: new image, single- or multi-reference edit, text-led layout, infographic, product image, portrait, UI mockup, or image series. Read `references/gpt-image-2-capabilities.md` for edits, image series, output options, or model limits.
3. Extract hard constraints: subject, required text, language, layout, aspect ratio, source-image preservation, brand facts, and prohibited changes. Never alter these constraints.
4. Detect conflicts before drafting. If GPT Image 2 cannot satisfy a hard constraint, explain the conflict and ask the user to choose an explicit fallback. Do not output a prompt labeled ready until the conflict is resolved.
5. Resolve missing information. If a missing value materially changes the result, ask one concise blocking question and stop. If the user requested a reusable template or accepts placeholders, produce a clearly labeled draft instead. Do not invent product claims, legal text, names, logos, dates, data, or a person's identity.
6. Choose a task pattern from `references/prompt-patterns.md`. Add only details that make the request testable: composition, environment, lighting, materials, visual hierarchy, and rendering intent.
7. Run the silent quality check below, then return the response contract in `references/output-contract.md`.

## Modes

### Fidelity mode

- Preserve the user's content, style, and constraints.
- Improve ordering, specificity, and unambiguous visual language.
- Place optional artistic choices under `Optional enhancements`; do not merge them into the final prompt.

### Creative-enhancement mode

- Preserve the core subject, message, and explicit constraints.
- Add a coherent visual direction appropriate to the task, such as composition, lighting, material, color relationship, or camera treatment.
- State the material additions briefly in Chinese before the final prompt.
- Do not claim the additions are user requirements.

## Prompt Construction

Write instruction prose in English. Preserve exact user-supplied text, names, labels, and data verbatim in their original language. Use this order when applicable:

1. Deliverable and intended use.
2. Main subject and non-negotiable attributes.
3. Composition, camera/viewpoint, and spatial relationships.
4. Environment, lighting, material, and visual style.
5. Text content, exact spelling, hierarchy, placement, and typography requirements.
6. Reference-image preservation and requested changes, for edits.
7. Exclusions or quality checks only when the user specified them or they prevent a likely failure.

Use plain, concrete language. Prefer one coherent art direction over an unranked list of styles. Use short labeled sections for complex layouts, multi-image edits, or series workflows. Do not add model-specific boilerplate, fake negative-prompt syntax, or unsupported parameters to the prompt.

## Handling Common Requests

- **Text-heavy images:** Treat every user-supplied string as exact content and keep it in its original language. Quote literal text, specify hierarchy, placement, contrast, and legibility, and request no extra text when appropriate. Flag dense copy as a risk rather than silently shortening it.
- **Reference-image edits:** State what must remain unchanged, what may change, and how the edit should integrate. For multiple inputs, bind every image by index and role, then describe the transfer or composition relationship. Do not describe a source image as available when none was supplied.
- **Products and brands:** Preserve supplied product details. If material brand assets or copy are missing, ask a blocking question. Use generic placeholders only when the user explicitly requests a template or accepts placeholders. Do not fabricate factual claims or official marks.
- **Portraits and identities:** Preserve supplied identity constraints. Ask for a reference image when likeness or consistent identity is essential; otherwise avoid promising exact identity preservation.
- **Infographics:** Separate factual content from visual treatment. Preserve the data exactly and use a clear reading order; do not invent data points.
- **Series:** Output a first-image anchor prompt, then one edit prompt per subsequent image that references the accepted anchor image and repeats stable invariants. Do not collapse a series into one generation prompt or promise pixel-perfect consistency.

## Model Boundaries

- Do not recommend `background: "transparent"` for `gpt-image-2`. Offer an opaque isolation background plus post-processing as the default fallback, but require user confirmation before changing a transparency hard constraint.
- Do not set `input_fidelity` for `gpt-image-2`; reference-image inputs are already processed at high fidelity.
- Recommend `size` and `quality` only when the user asks for generation-setting guidance. Otherwise omit them.
- Do not promise flawless text, exact logos, literal style replication, or zero-retry outcomes.
- Keep policy-sensitive, deceptive, or harmful requests within applicable safety requirements; do not attempt to rewrite around a restriction.

## Silent Quality Check

Before responding, verify all of the following:

- Every hard constraint and exact literal survives unchanged.
- No unresolved material variable appears in a prompt labeled ready.
- Every reference image has an index, role, and explicit relationship.
- A series uses an anchor prompt plus sequential edit prompts.
- Suggested size and quality values are valid for GPT Image 2.
- Impossible constraints are surfaced before drafting, with no silent fallback.

## References

- Read `references/gpt-image-2-capabilities.md` for model capabilities and valid basic generation settings.
- Read `references/prompt-patterns.md` for task-specific structures and self-authored examples.
- Read `references/output-contract.md` before responding so output remains consistent.
