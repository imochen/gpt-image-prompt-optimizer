## Summary

Describe the user-visible problem and the focused change.

## Validation

- [ ] `python3 -m unittest discover -s tests`
- [ ] Codex `quick_validate.py` passes when available
- [ ] Prompt behavior changes include sanitized before/after examples
- [ ] Chinese and English READMEs are both updated when public behavior changes
- [ ] Model capability claims cite current official OpenAI documentation

## Safety And Privacy

- [ ] No credentials, private prompts, personal images, or confidential brand assets are included
- [ ] The change preserves the prompt-only security boundary, or the trust-boundary change was discussed first
