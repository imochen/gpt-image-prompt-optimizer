# GPT Image 2 Capabilities

Use this reference for model-sensitive requests. Treat it as a concise operational summary, not as a substitute for current official documentation. Last verified against the sources below on 2026-07-20.

## Supported Workflows

- Generate a new image from a text prompt.
- Edit an input image with a text instruction; GPT Image 2 processes image inputs at high fidelity by default.
- Use multi-turn image editing through the Responses API when an implementation needs conversational editing.
- Create text-heavy layouts, infographics, photorealistic images, composites, and identity-sensitive edits. These are strengths, not guarantees.

## Output Guidance

- Use `size: auto` when output geometry is not a user requirement.
- Use a supplied aspect ratio or a common target such as `1024x1024`, `1536x1024`, or `1024x1536` only when needed.
- Use `quality: low` for quick drafts; use `medium`, `high`, or `auto` when legibility, fine detail, dense text, or final quality matters.
- For a custom size, require both edges to be multiples of 16 pixels, each edge no greater than 3840 pixels, a long-to-short edge ratio no greater than 3:1, and total pixels from 655,360 through 8,294,400. Square images are typically fastest.
- Treat outputs above 3,686,400 total pixels (more than 2560x1440) as experimental and disclose that limitation when recommending them.

## Important Limits

- GPT Image 2 does not support transparent backgrounds.
- Do not pass `input_fidelity`; it cannot be changed for this model.
- Text rendering is strong but exact spelling, dense copy, and complex layouts may still require iteration.
- Reference images improve preservation but do not justify promises of exact identity, logo, or pixel-level matching.
- Prompts and generated images remain subject to applicable content moderation.

## Unsupported-Constraint Fallbacks

- For true transparency, do not produce a supposedly compatible GPT Image 2 setting. Offer an opaque, high-contrast isolation background followed by external background removal, and ask the user to approve this workflow.
- When a user rejects every compatible fallback, stop after explaining the limitation; do not fabricate a ready prompt.

## Multi-Image and Series Guidance

- Label every input as `Image 1`, `Image 2`, and so on; state each role and the exact relationship between inputs.
- For a consistent series, generate and approve an anchor image first. Use that accepted result as the reference for each subsequent edit, repeating identity, wardrobe, palette, proportions, and style invariants in every edit prompt.
- Prefer small sequential changes over requesting an entire series in one generation.

## Source

Base model facts on the official OpenAI Image Generation guide, model page, and GPT Image prompting guide:

- https://developers.openai.com/api/docs/guides/image-generation
- https://developers.openai.com/api/docs/models/gpt-image-2
- https://developers.openai.com/cookbook/examples/multimodal/image-gen-models-prompting-guide
