# Friday Merchant Studio — Agent Instructions (`AGENTS.md`)

This repository ships the **Friday Merchant Studio** Agent Skill (`v1.0.0`), compatible with **Claude Code**, **Antigravity**, **OpenAI Codex CLI**, **ChatGPT**, **Cursor**, **Windsurf**, **Gemini CLI**, **GitHub Copilot**, **OpenCode**, **Cline/Roo Code**, and any [Agent Skills](https://agentskills.io/specification)-compatible assistant.

## Canonical Skill Entrypoint

Always read the canonical skill before executing any video, Reel, storytelling, or motion-graphics workflow:

- Skill specification: [`.agents/skills/friday-merchant-studio/SKILL.md`](./.agents/skills/friday-merchant-studio/SKILL.md)
- Reference video analyzer: [`.agents/skills/friday-merchant-studio/scripts/analyze_url.py`](./.agents/skills/friday-merchant-studio/scripts/analyze_url.py)
- Saved motion blueprints: [`.agents/skills/friday-merchant-studio/references/blueprints/`](./.agents/skills/friday-merchant-studio/references/blueprints/)
- Setup guide (all AI platforms): [`docs/SETUP.md`](./docs/SETUP.md)
- Full packages & toolkits inventory: [`docs/PACKAGES.md`](./docs/PACKAGES.md)

## Repository Maintenance & Release Rules

When updating this skill repository:

1. Bump the Semantic Version (`VERSION` file, `SKILL.md`, `.claude-plugin/plugin.json`, `README.md` badges/history).
2. Record every user-facing change in [`CHANGELOG.md`](./CHANGELOG.md).
3. Keep [`docs/SETUP.md`](./docs/SETUP.md) and [`docs/PACKAGES.md`](./docs/PACKAGES.md) updated whenever dependencies, platforms, or commands change.
4. Run `python scripts/validate_repo.py` and confirm zero errors and zero leaked secrets/PII before committing.
5. Push a matching Git tag (e.g. `v1.1.0`) to trigger automated release packaging (`friday-merchant-studio-vX.Y.Z.zip` + `SHA256SUMS.txt`). See [`docs/RELEASING.md`](./docs/RELEASING.md).
