# Output Contract

Respond in Chinese except for English instruction prose inside prompts. Preserve user-supplied names, copy, labels, and data verbatim in their original language.

## Blocking Response

Use this instead of drafting when a material value is missing or GPT Image 2 cannot satisfy a hard constraint.

### Conflict or missing decision

Explain the issue in one or two Chinese sentences. Offer only compatible options, then ask one concise question. Do not output an optimized prompt yet.

For requested transparency, recommend an opaque isolation background plus post-processing as the default fallback and ask for confirmation.

## Single-Image or Edit Response

### Mode and task

State `Fidelity` or `Creative enhancement`, then the task type and status: `Ready` or `Draft with placeholders`.

### Optimization note

In one or two Chinese sentences, explain what was clarified. In creative-enhancement mode, identify material visual additions.

### Optimized prompt

Provide one complete prompt in a fenced `text` block. Use short labeled sections for complex tasks. A `Ready` prompt must contain no unresolved placeholders. A `Draft with placeholders` prompt is a reusable template and must not be described as directly executable.

### Replaceable variables

Include only for `Draft with placeholders`, using `[variable]: purpose`.

### Optional enhancements

In fidelity mode, keep non-essential alternatives outside the optimized prompt. Omit when none are useful.

### Basic generation settings

Include only when the user asks for aspect ratio or quality guidance. Recommend valid `size` and `quality` values; this is not a complete API request.

### Risks

Include only material risks such as dense exact text, absent identity references, experimental resolution, unverified claims, or rights concerns.

## Series Response

### Mode and task

State the mode, `Image series`, workflow status, and image count.

### Workflow note

Explain that Image 1 establishes the anchor and each later image is an edit using the accepted anchor as its reference.

### Anchor prompt - Image 1

Provide one ready or clearly labeled draft prompt in a fenced `text` block.

### Edit prompt - Image N

Provide a separate fenced `text` block for every subsequent image. Repeat all identity and style invariants, then state only the intended change.

Follow with optional enhancements, basic generation settings, and risks only when applicable.
