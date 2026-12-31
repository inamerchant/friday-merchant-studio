# Security Policy

## Supported Versions

Only the latest stable release receives security and integrity fixes:

| Version | Supported |
| :--- | :---: |
| `1.0.x` | Yes |
| `< 1.0.0` | No (upgrade to `v1.0.0+`) |

## Zero-Secret & Privacy Guarantees

**Friday Merchant Studio** follows strict hygiene rules:

- **Zero Secrets in Repo:** API keys (`GEMINI_API_KEY`, `TAVILY_API_KEY`), OAuth tokens (`mcp_oauth_tokens.json`), `.env` files, and browser cookies must **never** be committed or embedded in `SKILL.md` / blueprints.
- **Temporary Reference Cleanup:** `scripts/analyze_url.py` downloads reference videos only into `.tmp_ref/<style_name>/` (gitignored) and deletes the folder immediately after saving the Markdown blueprint.
- **Automated Scanning:** `scripts/validate_repo.py` checks every push and release tag in GitHub Actions for accidental secrets, private paths, and binary leaks.
- **Safe Defaults:** `mcp_config.example.json` ships server URLs only. Paid cloud video APIs are never invoked without explicit user approval.

## Reporting a Vulnerability

If you discover a security issue (for example, command injection in `analyze_url.py`, unsafe file handling, or an accidental secret leak), please **do not** open a public issue with exploit details.

Instead, report it privately via **GitHub Security Advisories** (`Security` tab → `Report a vulnerability`) on this repository. Include reproduction steps and affected commit/version. We will acknowledge reports promptly and patch supported releases cleanly.
