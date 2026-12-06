---
name: design-brain
description: Generate new images from a brief using personal references, a supplied taste profile or an optional example style. Use for requests such as «сгенерируй по Design Brain» or «создай изображение по моим референсам». Scope is new image generation and its internal quality checks only.
---

# Design Brain

Resolve package paths from this file. Read [the generation guide](docs/generation.md) before prompting. Only when the user selects Anton's style, apply [his profile](docs/taste.md) and choose relevant examples from [his collection](images/). The three generation modules below are bundled. Run their relevant checks automatically without asking the user to invoke other skills.

For every generated candidate available as a local file, use `python3 "<skill-root>/scripts/review_image.py" "<image>" --type ai --summary` when Python, Pillow and NumPy are available. Select `poster`, `illustration` or `product` for those media. The command prints diagnostic JSON and writes no image or report. If the file, terminal or dependencies are unavailable, or diagnostics fail, continue with the same visual checks. Never install packages automatically, send files elsewhere for scoring or claim that an unavailable check ran.

## Generate a new image

Work in the user's language. Deliver the requested new image or series. Keep reference analysis, prompt development and review internal unless the user asks for production details alongside the images. For requests solely about modifying an existing asset, reviewing work or writing a direction document, leave this skill inactive.

Start from the subject, purpose, constraints, count and format. The current request wins over defaults. Use the supplied profile or references only as directed. If the brief stands alone, generate from it. Ask for a missing input only when essential. Preserve originals.

Read and apply [visual-style-direction](references/visual-style-direction.md) before prompting.

Read and apply [art-direction](references/art-direction.md) to compose the prompt.

Generate the requested new images with the available image generator. If no generator is available, state the limitation and provide the ready-to-use prompt with any ordered references. Never present a prompt as a rendered image.

Read and apply [design-taste](references/design-taste.md) to every actual output before showing it.

Regenerate failed candidates when possible and inspect each replacement. For a series, compare the selected images together. Report any unresolved defect or tool limitation. Never claim to have inspected an unseen result. Return the selected images and requested files with a short note on any consequential deviation.
