"""Validate Friday Merchant Studio repository integrity, versions, links, and zero-secret hygiene."""

from __future__ import annotations

import json
import py_compile
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "VERSION",
    "README.md",
    "AGENTS.md",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "CODE_OF_CONDUCT.md",
    "LICENSE",
    "mcp_config.example.json",
    ".claude-plugin/plugin.json",
    ".agents/skills/friday-merchant-studio/SKILL.md",
    ".agents/skills/friday-merchant-studio/scripts/analyze_url.py",
    "docs/SETUP.md",
    "docs/PACKAGES.md",
    "docs/RELEASING.md",
    "assets/hero-banner.svg",
    "assets/pipeline-diagram.svg",
    "assets/demo-editorial-red.gif",
]

SECRET_PATTERNS = [
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"), "GitHub token"),
    (re.compile(r"AIza[0-9A-Za-z\-_]{30,}"), "Google/Gemini API key"),
    (re.compile(r"tvly-[A-Za-z0-9\-_]{16,}"), "Tavily API key"),
    (re.compile(r"sk-[A-Za-z0-9\-_]{24,}"), "OpenAI/Anthropic-style API key"),
    (re.compile(r"C:\\Users\\[A-Za-z0-9._-]+", re.IGNORECASE), "Windows local user path"),
    (re.compile(r"/Users/[A-Za-z0-9._-]+/"), "macOS local user path"),
    (re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"), "Private key block"),
]

# Skip binary files and this validator itself (which contains regex definitions)
TEXT_EXTS = {".md", ".json", ".yml", ".yaml", ".py", ".svg", ".txt", ""}
SKIP_PATHS = {".git", "dist", "node_modules", "__pycache__"}
MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
HTML_HREF_RE = re.compile(r'(?:href|src)="([^"]+)"')
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")


def fail(errors: list[str], msg: str) -> None:
    errors.append(msg)


def check_required_files(errors: list[str]) -> None:
    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            fail(errors, f"Missing required file: {rel}")


def check_versions(errors: list[str]) -> str:
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    if not SEMVER_RE.match(version):
        fail(errors, f"VERSION '{version}' is not valid SemVer (MAJOR.MINOR.PATCH)")

    plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    if plugin.get("version") != version:
        fail(errors, f".claude-plugin/plugin.json version '{plugin.get('version')}' != VERSION '{version}'")

    skill_md = (ROOT / ".agents/skills/friday-merchant-studio/SKILL.md").read_text(encoding="utf-8")
    if f"v{version}" not in skill_md.splitlines()[:15][0:15].__str__():
        fail(errors, f"SKILL.md header does not mention v{version}")

    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    if f"## [{version}]" not in changelog:
        fail(errors, f"CHANGELOG.md missing section header '## [{version}]'")

    return version


def check_skill_frontmatter(errors: list[str]) -> None:
    text = (ROOT / ".agents/skills/friday-merchant-studio/SKILL.md").read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail(errors, "SKILL.md missing opening YAML frontmatter delimiter '---'")
        return
    parts = text.split("---\n", 2)
    if len(parts) < 3:
        fail(errors, "SKILL.md missing closing YAML frontmatter delimiter '---'")
        return
    fm = parts[1]
    if not re.search(r"^name:\s*friday-merchant-studio\s*$", fm, re.MULTILINE):
        fail(errors, "SKILL.md frontmatter missing 'name: friday-merchant-studio'")
    if not re.search(r"^description:\s*.+", fm, re.MULTILINE):
        fail(errors, "SKILL.md frontmatter missing 'description:'")


def check_json_and_python(errors: list[str]) -> None:
    for json_file in ("mcp_config.example.json", ".claude-plugin/plugin.json"):
        path = ROOT / json_file
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            fail(errors, f"Invalid JSON in {json_file}: {exc}")

    for py_file in ROOT.rglob("*.py"):
        if any(part in SKIP_PATHS for part in py_file.parts):
            continue
        try:
            py_compile.compile(str(py_file), doraise=True)
        except py_compile.PyCompileError as exc:
            fail(errors, f"Python syntax error in {py_file.relative_to(ROOT)}: {exc}")


def check_relative_links(errors: list[str]) -> None:
    for md_file in ROOT.rglob("*.md"):
        if any(part in SKIP_PATHS for part in md_file.parts):
            continue
        # Strip fenced code blocks so example snippets aren't treated as live links
        content = re.sub(r"```.*?```", "", md_file.read_text(encoding="utf-8"), flags=re.DOTALL)
        targets = MD_LINK_RE.findall(content) + HTML_HREF_RE.findall(content)
        for raw_target in targets:
            target = raw_target.strip().split()[0]
            if not target or target.startswith(("#", "http://", "https://", "mailto:")):
                continue
            path_part = unquote(target.split("#", 1)[0])
            if not path_part:
                continue
            resolved = (md_file.parent / path_part).resolve()
            if not resolved.exists():
                fail(errors, f"Broken relative link in {md_file.relative_to(ROOT)}: '{raw_target}'")


def check_secrets(errors: list[str]) -> None:
    self_path = Path(__file__).resolve()
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.resolve() == self_path:
            continue
        if any(part in SKIP_PATHS for part in path.parts):
            continue
        if path.suffix.lower() not in TEXT_EXTS:
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        rel = path.relative_to(ROOT)
        for pattern, label in SECRET_PATTERNS:
            if pattern.search(content):
                fail(errors, f"Potential {label} detected in {rel}")


def main() -> None:
    errors: list[str] = []
    check_required_files(errors)
    version = check_versions(errors) if (ROOT / "VERSION").is_file() else "unknown"
    check_skill_frontmatter(errors)
    check_json_and_python(errors)
    check_relative_links(errors)
    check_secrets(errors)

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} issue(s)):")
        for item in errors:
            print(f"  - {item}")
        sys.exit(1)

    print(f"VALIDATION PASSED — friday-merchant-studio v{version} (0 errors, 0 secret/PII hits)")


if __name__ == "__main__":
    main()
