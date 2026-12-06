"""Build the profile-independent chat guide without bundling private examples."""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TARGET = ROOT / "DESIGN-BRAIN.md"


def build():
    guide = (ROOT / "docs" / "generation.md").read_text(encoding="utf-8")
    workflow = guide[guide.index("## Generate a new image"):guide.index("## Local checks")]
    for name in ("visual-style-direction", "art-direction", "design-taste"):
        source = ROOT / "references" / (name + ".md")
        marker = f"[{name}](../references/{name}.md)"
        line, = (line for line in workflow.splitlines() if marker in line)
        workflow = workflow.replace(line, source.read_text(encoding="utf-8").strip())
    notices = (ROOT / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")
    intro = """# Design Brain

Use this guide to generate new images in a chat with image generation enabled.
A brief is sufficient. References and a personal visual profile are optional.
Only use material actually available in the conversation.
"""
    return intro + "\n" + workflow.rstrip() + "\n\n---\n\n" + notices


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
