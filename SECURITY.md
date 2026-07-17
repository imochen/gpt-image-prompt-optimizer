# Security

## Supported Versions

The latest `main` branch is the supported version.

## Reporting A Vulnerability

Use GitHub's private security advisory feature when it is enabled for this repository. If private reporting is unavailable, open a minimal public issue asking for a secure contact channel. Do not include credentials, unpublished prompts, personal images, private brand assets, or other sensitive material in a public report.

## Security Boundary

`gpt-image-prompt-optimizer` is a prompt-only Codex Skill. Its intended behavior does not require network access, API keys, local credential files, or image generation. A change that introduces any of those capabilities materially changes the trust boundary and should receive an explicit security review before release.

The Skill may process sensitive text supplied by a user. Avoid placing confidential prompts or personal data in issues, pull requests, test fixtures, or screenshots.
