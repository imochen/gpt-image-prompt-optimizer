# Contributing

Thanks for helping improve `gpt-image-prompt-optimizer`.

## Scope

This repository is intentionally prompt-only. Contributions should improve prompt optimization, model-boundary handling, output consistency, or public documentation. Do not add image generation, API calls, credential access, telemetry, or automatic web search without first opening a design discussion.

## Development

Install the development dependency and run the repository checks:

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m unittest discover -s tests
```

If Codex's bundled `skill-creator` is available, also run:

```bash
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py .
```

## Prompt Behavior Changes

When changing `SKILL.md` or a file under `references/`, include the user request and resulting output for the relevant cases. At minimum, consider regressions in:

- exact user-supplied text in Chinese and English
- single- and multi-reference edits
- missing product, brand, identity, or factual inputs
- unsupported transparent-background requests
- invalid and experimental dimensions
- anchor-first image series
- fidelity versus creative-enhancement mode

Do not include private prompts, proprietary brand assets, personal images, or generated images without permission.

## Pull Requests

- Keep each pull request focused on one behavior or documentation topic.
- Explain the user-visible problem and why the change solves it.
- Cite current official OpenAI documentation for model or API capability claims.
- Update both README languages when changing public behavior or installation instructions.
- Keep `SKILL.md` concise and move detailed patterns or facts into `references/`.
- Preserve the prompt-only boundary unless a prior design discussion explicitly changes project scope.

By submitting a contribution, you agree that it is licensed under the repository's MIT License.
