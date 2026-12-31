# Contributing to Friday Merchant Studio

Thank you for helping improve **Friday Merchant Studio**! Contributions that make visual storytelling, audio pipelines, cross-agent compatibility, or documentation sharper and more reliable are welcome.

## Ways to Contribute

- **New Story Format Mode or Motion Blueprint:** Share original, structure-only motion grammar distilled from reference analyses (never commit copyrighted footage, MP4s, scripts, or third-party brand assets).
- **Platform Setup Guides:** Improve installation notes for Claude Code, Antigravity, OpenAI Codex, ChatGPT, Cursor, Windsurf, Gemini CLI, GitHub Copilot, OpenCode, Cline, or Roo Code.
- **Script Improvements:** Enhance `scripts/analyze_url.py`, `scripts/validate_repo.py`, or `scripts/package_release.py` while keeping zero external paid dependencies.
- **Bug Reports & Feature Requests:** Use the structured forms under [GitHub Issues](https://github.com/inamerchant/friday-merchant-studio/issues/new/choose).

## Before Opening a Pull Request

1. Fork the repository and create a descriptive branch (`feat/...`, `fix/...`, `docs/...`).
2. Keep changes focused and ensure **no** secrets, API keys, tokens, cookies, personal emails, local user paths, or rendered MP4/WAV files are included.
3. If your change affects dependencies, commands, or platform support, update:
   - [`docs/SETUP.md`](./docs/SETUP.md)
   - [`docs/PACKAGES.md`](./docs/PACKAGES.md)
   - [`CHANGELOG.md`](./CHANGELOG.md)
4. Run the repository validator locally:
   ```bash
   python scripts/validate_repo.py
   ```
5. Open a Pull Request and complete the checklist in `.github/PULL_REQUEST_TEMPLATE.md`.

## Licensing

By contributing, you agree that your contributions are licensed under the [MIT License](./LICENSE).
