"""Every personality needs both files and a row in README.md and SKILL.md."""
import pathlib
import sys

root = pathlib.Path(__file__).resolve().parents[2]
readme = (root / "README.md").read_text()
skill = (root / "SKILL.md").read_text()
problems = []
folders = sorted(p.parent for p in root.glob("*/PERSONALITY.md"))
for folder in folders:
    name = folder.name
    if not (folder / "examples.md").exists():
        problems.append(f"{name}: examples.md is missing")
    if f"({name}/)" not in readme:
        problems.append(f"{name}: no row in README.md")
    if f"({name}/PERSONALITY.md)" not in skill:
        problems.append(f"{name}: no row in SKILL.md")
print("\n".join(problems) or f"{len(folders)} personalities, all complete")
sys.exit(bool(problems))
