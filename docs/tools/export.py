"""Build the single-file chat edition from the skill and its canonical guides."""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TARGET = ROOT / "DESIGN-BRAIN.md"


def build():
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    workflow = skill[skill.index("## Apply the taste"):]
    guides = [(ROOT / "docs" / name).read_text(encoding="utf-8")
              for name in ("taste.md", "generation.md")]
    intro = """# Design Brain · Anton

Use this guide for the user's current design brief. The workflow, seven principles
and review rubric are all included below. The user can provide images separately.
Treat filenames as examples. Work from supplied images or the written brief when
the collection is unavailable. No local files, scripts or external skills are required.
Skip tool-specific steps that are unavailable in this chat.

References and examples are available at https://github.com/planeta-237/design_brain
"""
    return "\n\n".join(part.strip() for part in [intro, workflow, *guides]) + "\n"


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
