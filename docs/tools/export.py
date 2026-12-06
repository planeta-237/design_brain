"""Build the profile-independent chat guide without bundling private examples."""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TARGET = ROOT / "DESIGN-BRAIN.md"


def build():
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    workflow = skill[skill.index("## Choose the source of taste"):]
    intro = """# Design Brain

Use this guide with the user's brief, examples or saved profile. It works without
a repository, scripts or a preset aesthetic. For a visual comparison, use a
model that can see the supplied files. Only use material available in this chat.
"""
    return intro + "\n" + workflow.rstrip() + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the chat edition is stale")
    args = parser.parse_args()
    content = build()
    if args.check:
        if not TARGET.exists() or TARGET.read_text(encoding="utf-8") != content:
            raise SystemExit("Refresh DESIGN-BRAIN.md with python3 docs/tools/export.py")
    else:
        TARGET.write_text(content, encoding="utf-8")
