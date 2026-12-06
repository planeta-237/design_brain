# Design Brain

Start by running `python3 docs/tools/tree.py` from this repository. [Design Brain](SKILL.md) generates new images. Reference selection and quality review are internal steps of generation.

- Read [docs/taste.md](docs/taste.md) before any taste-related task. It is Anton's optional example profile. Apply it only when selected. Do not modify it without explicit permission.
- Read [docs/generation.md](docs/generation.md) before writing an image prompt. Use the general checks for all profiles. The photographic rubric belongs to Anton's example.
- For Anton's profile, choose relevant references from the top level of [images/](images/). Treat [images/generated/](images/generated/) as experiments. Open concrete images when needed.
- The workflow stands alone. Consult external skill repositories only when asked to apply or study them.
- After changing the skill workflow, bundled references or notices, refresh the single-file chat edition with `python3 docs/tools/export.py` and verify with `python3 docs/tools/export.py --check`.

Write only what would surprise an experienced designer. Prefer updating and cutting over adding.
