#!/usr/bin/env python3
"""Install complete skill folders using only the Python standard library."""
import argparse
import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "skills"
POTETO_SKILLS = {
    "app-swarm", "design-swarm", "game-swarm", "mutation-swarm",
    "research-swarm", "review-swarm", "code-100x", "do-the-hard-thing",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", type=Path, required=True, help="agent's skill directory")
    choice = parser.add_mutually_exclusive_group(required=True)
    choice.add_argument("--all", action="store_true", help="all bundled skills")
    choice.add_argument("--swarm", action="store_true", help="the six swarm skills")
    choice.add_argument("--only", nargs="+", metavar="NAME",
                        help="one or more skill names (poteto-prompt includes its eight related skills)")
    parser.add_argument("--dry-run", action="store_true", help="show changes without writing")
    args = parser.parse_args()

    folders = {p.parent.name: p.parent for p in SOURCE.glob("*/SKILL.md")}
    if not folders:
        parser.error("no skills next to this installer")
    names = set(args.only or folders)
    if args.swarm:
        names = {name for name in names if name.endswith("-swarm")}
    if "poteto-prompt" in names:
        names.update(POTETO_SKILLS)
    missing = names.difference(folders)
    if missing:
        parser.error("unknown skills: " + ", ".join(sorted(missing)))
    dest = args.dest.expanduser().resolve()
    if dest == SOURCE or SOURCE in dest.parents:
        parser.error("choose a destination outside the source skills folder")
    if dest.exists() and not dest.is_dir():
        parser.error("destination is not a directory")
    for name in sorted(names):
        src = folders[name]
        if src.is_symlink() or any(p.is_symlink() for p in src.rglob("*")):
            parser.error("unexpected symlink in " + name)

    copied = skipped = 0
    for name in sorted(names):
        dst = dest / name
        if os.path.lexists(dst):
            print("Keeping existing", dst)
            skipped += 1
            continue
        if args.dry_run:
            print("Would install", dst)
        else:
            shutil.copytree(folders[name], dst,
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store", ".pytest_cache"))
        copied += 1
    print("Planned" if args.dry_run else "Installed", copied, "skills in", dest)
    print("Kept", skipped, "existing paths")


if __name__ == "__main__":
    main()
