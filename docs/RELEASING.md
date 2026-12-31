# Release Policy & Automation Guide

Every time **Friday Merchant Studio** improves a skill workflow, adds a format mode, upgrades scripts, or updates platform compatibility, we publish a **new Semantic Version GitHub Release** complete with updated **Setup Guide links**, **Packages**, **Changelog notes**, and a downloadable **`.zip` release package + `SHA256SUMS.txt`**.

---

## 1. Versioning Scheme (Semantic Versioning)

Versions follow **`vMAJOR.MINOR.PATCH`** (see [semver.org](https://semver.org/)):

| Increment | Example | When to Use |
| :--- | :--- | :--- |
| **`0.x.y`** *(pre-1.0 history)* | `v0.1.0` → `v0.2.0` → `v0.3.0` | Early milestone releases before production stabilization |
| **`PATCH`** | `v1.0.0` → `v1.0.1` | Bug fixes, typo fixes, script fixes, blueprint tweaks, doc clarifications |
| **`MINOR`** | `v1.0.0` → `v1.1.0` | New format mode, new reference blueprint pack, new agent integration, or backward-compatible feature |
| **`MAJOR`** | `v1.x.y` → `v2.0.0` | Breaking change to `SKILL.md` format modes, `analyze_url.py` CLI flags, or repo directory layout |

---

## 2. Single-Source-of-Truth Release Checklist

Before tagging **any** new release:

1. **Bump the version** in all 4 places:
   - [`VERSION`](../VERSION) — e.g. `1.1.0`
   - [`.claude-plugin/plugin.json`](../.claude-plugin/plugin.json) — `"version": "1.1.0"`
   - [`.agents/skills/friday-merchant-studio/SKILL.md`](../.agents/skills/friday-merchant-studio/SKILL.md) — version in description & title
   - [`README.md`](../README.md) — hero badge text (`assets/hero-banner.svg`) if desired + Release History table row
2. **Update [`CHANGELOG.md`](../CHANGELOG.md)** with a dated `## [X.Y.Z] — YYYY-MM-DD` section (`Added`, `Changed`, `Fixed`, `Removed`, `Security`).
3. **Sync [`docs/SETUP.md`](./SETUP.md)** if install steps, platform support, flags, or prerequisites changed (and bump any release ZIP filename example).
4. **Sync [`docs/PACKAGES.md`](./PACKAGES.md)** if any npm package, Python library, companion repo, binary, or MCP server was added, removed, or upgraded.
5. **Run local validation & package dry-run:**
   ```bash
   python scripts/validate_repo.py
   python scripts/package_release.py --version 1.1.0 --out dist/
   ```
6. **Verify zero secrets / PII / local paths** are present (automated in `validate_repo.py`).
7. **Commit, push `main`, and push the tag:**
   ```bash
   git add -A
   git commit -m "chore(release): v1.1.0 - <short summary>"
   git push origin main
   git tag -a v1.1.0 -m "Release v1.1.0: <short summary>"
   git push origin v1.1.0
   ```

---

## 3. What GitHub Actions Does Automatically

When you push a tag matching `v*` (e.g. `v1.1.0`), [`.github/workflows/release.yml`](../.github/workflows/release.yml):

1. Checks out the tagged commit.
2. Runs `python scripts/validate_repo.py` (verifies `VERSION` matches tag, frontmatter, JSON, Python syntax, links, and zero-secret scan).
3. Builds **`friday-merchant-studio-vX.Y.Z.zip`** + **`SHA256SUMS.txt`** via `python scripts/package_release.py`.
4. Extracts the matching section from `CHANGELOG.md` and appends standard **Install**, **Setup Guide**, **Packages**, **Supported AI Platforms**, and **Verification** links.
5. Publishes the GitHub Release and attaches both build artifacts automatically (or updates it if already drafted).

---

## 4. Historical Release Mapping

| GitHub Release Tag | Commit | Date | Notes |
| :--- | :--- | :--- | :--- |
| `v0.1.0` | `57e5312` | 2026-12-30 | Initial skill release (3 modes + DeepFilterNet audio pipeline) |
| `v0.1.1` | `68907be` | 2026-12-30 | Added `assets/demo-editorial-red.gif` demo preview |
| `v0.2.0` | `5f0e36e` | 2026-12-30 | Legacy draft `v2.0` (`apple-ui-viral`, Step 0 research, beat sheet, ChatCut) |
| `v0.2.1` | `eb5ff6f` | 2026-12-30 | Legacy draft `v2.1` (`3d-ui-motion` via `@remotion/three`) |
| `v0.3.0` | `75ff66a` | 2026-12-31 | Legacy draft `v3.1` (6 formats, `analyze_url.py`, motion grammar, QA Gate) |
| **`v1.0.0`** | *Latest* | 2027-01-01 | First stable SemVer release (universal agents, docs, CI/CD, ZIP bundle) |
