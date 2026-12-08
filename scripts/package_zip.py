#!/usr/bin/env python3
"""
Builds a clean, minimal runtime ZIP archive for Claude Skills / portable upload.
Includes ONLY the skill runtime payload (SKILL.md, manifest.yaml, agents/, workflows/, references/).
Excludes READMEs, large README assets, evals, docs, scripts, and OS metadata (.DS_Store, __MACOSX).
"""

import argparse
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_NAME = "spinoza-perspective"

INCLUDE_FILES = [
    "SKILL.md",
    "manifest.yaml",
    "LICENSE",
    "agents/openai.yaml",
]
INCLUDE_DIRS = [
    "workflows",
    "references",
]


def build_zip(output_path: Path) -> int:
    entries = []
    for rel in INCLUDE_FILES:
        p = ROOT / rel
        if p.exists():
            entries.append((p, f"{SKILL_NAME}/{rel}"))
    for d in INCLUDE_DIRS:
        base = ROOT / d
        if base.is_dir():
            for p in sorted(base.rglob("*")):
                if p.is_file() and p.name != ".DS_Store":
                    rel = p.relative_to(ROOT).as_posix()
                    entries.append((p, f"{SKILL_NAME}/{rel}"))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for src, arcname in entries:
            zf.write(src, arcname)

    return len(entries)


def main():
    parser = argparse.ArgumentParser(description="Package spinoza-perspective runtime skill ZIP.")
    parser.add_argument(
        "-o",
        "--output",
        default=str(ROOT.parent / "spinoza-perspective.zip"),
        help="Destination ZIP path (default: ../spinoza-perspective.zip)",
    )
    args = parser.parse_args()
    out = Path(args.output).resolve()
    count = build_zip(out)
    print(f"[OK] Packaged {count} runtime files into {out} ({out.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
