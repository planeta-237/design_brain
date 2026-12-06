# Design Brain

This folder is a Codex project for generating new images. An ordinary request to generate an image activates the workflow below. Run `python3 docs/tools/tree.py` from the project root at the start. If Python is unavailable, inspect the folders directly.

## When generating images

1. Read [docs/generation.md](docs/generation.md) before writing prompts. Read [docs/taste.md](docs/taste.md) before taste-related work. It records Anton's optional example profile. Apply it only when requested and never modify it without explicit permission.
2. Follow the user's brief and explicit reference choices first. Otherwise look in `my-brain/` on every request, including subfolders. This directory is ignored by Git, so list it directly even if the file search omits it. Inspect the actual images. For a large collection, sample across groups and choose relevant references. Use them to guide the generation without asking the user to attach them again. Skip this step if the user requests no references.
3. Keep personal references separate from the example collection. If `my-brain/` is empty, generate from the brief. Only use the top-level files in [images/](images/) when the user selects Anton's collection. Treat prior outputs as references only when explicitly selected.
4. Generate with the available image tool, apply the bundled review and retry failed candidates as described in the guide. Unless the user specifies another destination, save selected images to `images/generated/` under unique descriptive filenames. Return the images and their paths. Preserve all originals. Never commit or publish personal inputs or outputs without the user's request.

## Maintaining the project

Keep generation guidance in this repository. Consult external repositories only when asked. After changing the shared generation workflow, bundled references or notices, refresh the portable copy with `python3 docs/tools/export.py` and verify with `python3 docs/tools/export.py --check`.

Write only what would surprise an experienced designer. Prefer updating and cutting over adding.
