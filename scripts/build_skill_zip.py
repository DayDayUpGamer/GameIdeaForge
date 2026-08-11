#!/usr/bin/env python3
"""Build a clean installable Skill ZIP from manifest.txt."""

from __future__ import annotations

import argparse
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "manifest.txt"
PACKAGE_ROOT = "game-idea-forge"


def load_manifest() -> list[str]:
    entries = []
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
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "dist" / "game-idea-forge-skill_v1.4.zip",
    )
    args = parser.parse_args()
    build(args.output.resolve())


if __name__ == "__main__":
    main()
