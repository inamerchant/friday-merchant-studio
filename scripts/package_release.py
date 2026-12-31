"""Build deterministic, zero-secret release ZIP and SHA256SUMS.txt for Friday Merchant Studio."""

from __future__ import annotations

import argparse
import hashlib
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

INCLUDE_FILES = [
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
]

INCLUDE_DIRS = [
    ".agents/skills/friday-merchant-studio",
    "docs",
]

EXCLUDED_NAMES = {"__pycache__", ".DS_Store", "Thumbs.db", ".tmp_ref"}


def collect_files() -> list[Path]:
    files: list[Path] = []
    for rel in INCLUDE_FILES:
        path = ROOT / rel
        if path.is_file():
            files.append(path)
    for rel_dir in INCLUDE_DIRS:
        base = ROOT / rel_dir
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*")):
            if not path.is_file():
                continue
            if any(part in EXCLUDED_NAMES for part in path.parts) or path.suffix == ".pyc":
                continue
            files.append(path)
    return sorted(set(files), key=lambda p: p.relative_to(ROOT).as_posix())


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def build_package(version: str, out_dir: Path) -> tuple[Path, Path]:
    clean_ver = version.lstrip("v")
    out_dir.mkdir(parents=True, exist_ok=True)
    bundle_name = f"friday-merchant-studio-v{clean_ver}"
    zip_path = out_dir / f"{bundle_name}.zip"
    sums_path = out_dir / "SHA256SUMS.txt"

    files = collect_files()
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for src in files:
            arcname = f"{bundle_name}/{src.relative_to(ROOT).as_posix()}"
            info = zipfile.ZipInfo(arcname, date_time=(2027, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, src.read_bytes())

    digest = sha256_file(zip_path)
    sums_path.write_text(f"{digest}  {zip_path.name}\n", encoding="utf-8")
    return zip_path, sums_path


def main() -> None:
    default_version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    parser = argparse.ArgumentParser(description="Package Friday Merchant Studio release ZIP.")
    parser.add_argument("--version", default=default_version, help="Release version (default: VERSION file)")
    parser.add_argument("--out", default="dist", help="Output directory (default: dist/)")
    args = parser.parse_args()

    zip_path, sums_path = build_package(args.version, Path(args.out))
    print(f"Built package: {zip_path} ({zip_path.stat().st_size} bytes)")
    print(f"Built checksum: {sums_path}")


if __name__ == "__main__":
    main()
