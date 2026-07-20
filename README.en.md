<h1 align="center">GPT Image Prompt Optimizer</h1>

<p align="center">
  A fidelity-first Codex Skill for optimizing GPT Image 2 prompts.
</p>

<p align="center">
  <a href="README.md">中文</a> · English
</p>

<p align="center">
  <img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-0f766e.svg">
  <img alt="Codex Skill" src="https://img.shields.io/badge/Codex-skill-7c3aed.svg">
  <img alt="Model: GPT Image 2" src="https://img.shields.io/badge/model-GPT%20Image%202-111827.svg">
</p>

`GPT Image Prompt Optimizer` turns rough image ideas, existing prompts, and reference-image edit requests into clear prompts for GPT Image 2. It preserves user intent by default and adds creative direction only when explicitly requested.

This is a prompt-only Skill. It does not generate images, call APIs, read credentials, or search community prompt libraries.

## Core Capabilities

- Uses fidelity mode by default to avoid silently changing subjects, copy, or brand facts
- Supports text-to-image, single- and multi-reference edits, posters, product images, portraits, infographics, UI concepts, and consistent series
- Returns Chinese explanations with English prompt instructions while preserving supplied copy in its original language
- Assigns explicit `Image 1`, `Image 2`, and later roles in multi-reference tasks
- Uses an anchor-first, sequential-edit workflow to reduce character and style drift across a series
- Blocks unsupported transparency, invalid sizes, and missing brand inputs instead of presenting a fake ready prompt
- Suggests valid basic `size` and `quality` settings only when requested

## Quick Install

The easiest path is to give Codex this instruction:

```text
Install the GPT Image Prompt Optimizer Codex Skill from https://github.com/imochen/gpt-image-prompt-optimizer into ~/.codex/skills/gpt-image-prompt-optimizer. Validate it after installation, but do not generate an image.
```

Manual install:

```bash
git clone https://github.com/imochen/gpt-image-prompt-optimizer.git \
  ~/.codex/skills/gpt-image-prompt-optimizer
```

Restart Codex after installation. The Skill has no runtime dependencies and does not require an OpenAI API key.

## Usage

Explicit invocation is the most reliable:

```text
Use $gpt-image-prompt-optimizer to improve this prompt:
Create a spring coffee launch poster. The exact headline is "春日醒来". Center the product and keep the look fresh but not childish.
```

Multi-reference edit:

```text
Use $gpt-image-prompt-optimizer. Use the person in Image 1 as the base, dress them in the jacket from Image 2, preserve identity, face, and pose, and change only the clothing.
```

Image series:

```text
Use $gpt-image-prompt-optimizer to split this character story into five consistent picture-book images and provide a separate executable prompt for each image.
```

Ask explicitly for creative enhancement when you want stronger visual authorship:

```text
Use $gpt-image-prompt-optimizer in Creative enhancement mode and add a more striking composition and lighting direction.
```

## Output Behavior

For a single image, the Skill returns the mode, task status, a short optimization note, and one complete prompt. When material information is missing, it asks one blocking question first. It returns `Draft with placeholders` only when the user accepts a reusable template.

For a series, it returns:

1. `Anchor prompt - Image 1` to establish the canonical character, product, or visual system.
2. `Edit prompt - Image N` for every later image, referencing the accepted anchor and repeating all critical invariants.

## Design Principles

- Preserve supplied copy, names, data, and hard constraints verbatim.
- Keep optional art direction outside the final prompt in fidelity mode.
- Give every reference image an index, role, and explicit element flow.
- Do not promise flawless text, exact logos, pixel-level consistency, or zero retries.
- GPT Image 2 currently does not support transparent backgrounds. Confirm an opaque isolation background plus downstream background removal before changing that requirement.
- GPT Image 2 processes image inputs at high fidelity by default, so the Skill does not output `input_fidelity` settings.

## Repository Layout

```text
gpt-image-prompt-optimizer/
├── SKILL.md                         # Skill entry point and workflow
├── agents/openai.yaml               # Codex UI metadata
├── references/
│   ├── gpt-image-2-capabilities.md  # Model capabilities and setting limits
│   ├── output-contract.md           # Stable response contract
│   └── prompt-patterns.md           # Task-specific prompt patterns
├── tests/                           # Repository validation
└── .github/                         # CI, issue forms, and PR template
```

## Development And Validation

Local validation requires Python 3.9+ and PyYAML:

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m unittest discover -s tests
```

If Codex's bundled `skill-creator` is available, also run its official validator:

```bash
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py .
```

When prompt behavior changes, test exact copy, multi-reference edits, transparency, invalid sizes, missing brand inputs, and image-series workflows. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Sources And Freshness

Model-sensitive boundaries are based on OpenAI's official [Image generation guide](https://developers.openai.com/api/docs/guides/image-generation), [GPT Image 2 model page](https://developers.openai.com/api/docs/models/gpt-image-2), and [GPT Image prompting guide](https://developers.openai.com/cookbook/examples/multimodal/image-gen-models-prompting-guide). They were last reviewed on 2026-07-20.

OpenAI model capabilities and API constraints can change. Model-fact updates should cite official documentation and update `references/gpt-image-2-capabilities.md` in the same pull request.

## Contributing

Concrete, reproducible issues and focused improvements are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md) first.

## Notice

This is a community-maintained Codex Skill. It is not affiliated with or endorsed by OpenAI. `GPT Image 2`, `OpenAI`, and `Codex` are names or trademarks of their respective owners.

## License

[MIT License](LICENSE)
