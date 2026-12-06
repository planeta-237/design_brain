"""Show the repo's documents, tools, and image index as a compact tree with file sizes (KB)."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LARGE_KB = 12  # hint threshold: consider reading in parts


def size_hint(path):
    kb = os.path.getsize(path) // 1024
    return f" - {kb} kB" if kb >= LARGE_KB else ""


def tool_help(path):
    try:
        with open(path, encoding="utf-8") as f:
            first = f.readline().strip()
        if first.startswith('"""'):
            return " - " + first.strip('"')
    except OSError:
        pass
    return ""


def walk(dirpath, prefix=""):
    entries = sorted(
        e for e in os.listdir(dirpath)
        if not e.startswith(".") and e != "__pycache__"
        and not os.path.islink(os.path.join(dirpath, e))
    )
    for i, name in enumerate(entries):
        full = os.path.join(dirpath, name)
        last = i == len(entries) - 1
        branch = "└── " if last else "├── "
        if os.path.isdir(full):
            print(prefix + branch + name + "/")
            walk(full, prefix + ("    " if last else "│   "))
        else:
            hint = tool_help(full) if name.endswith(".py") else size_hint(full)
            print(prefix + branch + name + hint)


def main():
    for top in ["my-brain", "docs", "images"]:
        path = os.path.join(ROOT, top)
        if os.path.isdir(path) and not os.path.islink(path):
            print(top + "/")
            walk(path)


if __name__ == "__main__":
    sys.exit(main())
