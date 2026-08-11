#!/usr/bin/env python3
"""Build a clean installable Skill ZIP from manifest.txt."""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "manifest.txt"
VERSION_FILE = ROOT / "VERSION"
PACKAGE_ROOT = "game-idea-forge"


def package_short_version() -> str:
    version = VERSION_FILE.read_text(encoding="utf-8").strip()
    m = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)", version)
    if not m:
        raise SystemExit(f"Invalid VERSION: {version!r}")
    return f"v{m.group(1)}.{m.group(2)}"


def default_output() -> Path:
    return ROOT / "dist" / f"game-idea-forge-skill_{package_short_version()}.zip"


def load_manifest() -> list[str]:
    entries: list[str] = []
    for raw in MANIFEST.read_text(encoding="utf-8").splitlines():
        rel = raw.strip()
        if not rel or rel.startswith("#"):
            continue
        path = Path(rel)
        if path.is_absolute() or ".." in path.parts:
            raise SystemExit(f"Unsafe manifest path: {rel}")
        source = ROOT / path
        if not source.is_file():
            raise SystemExit(f"Manifest entry does not exist: {rel}")
        entries.append(rel)
    if "SKILL.md" not in entries:
        raise SystemExit("manifest.txt must include SKILL.md")
    return entries


def build(output: Path) -> None:
    entries = load_manifest()
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.exists():
        output.unlink()

    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for rel in entries:
            zf.write(ROOT / rel, f"{PACKAGE_ROOT}/{rel}")

    with zipfile.ZipFile(output, "r") as zf:
        names = [n for n in zf.namelist() if not n.endswith("/")]
        expected = [f"{PACKAGE_ROOT}/{rel}" for rel in entries]
        if sorted(names) != sorted(expected):
            raise SystemExit("Built ZIP members do not match manifest")
        bad = zf.testzip()
        if bad:
            raise SystemExit(f"Corrupt ZIP member: {bad}")

    print(f"Built {output}")
    print(f"Files: {len(entries)}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    output = args.output.resolve() if args.output else default_output().resolve()
    build(output)


if __name__ == "__main__":
    main()
