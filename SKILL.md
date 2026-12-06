---
name: design-brain
description: Apply Anton’s Design Brain to visual critique, reference selection, art direction, image generation and photo redesign. Use when someone requests this taste or invokes Design Brain, including «по нашему брейну», «в стиле Антона» and «разбери по Design Brain».
---

# Design Brain

Read [the seven principles](docs/taste.md) first. For image prompts, edits or output review, use [the generation guide](docs/generation.md). Resolve paths from this skill directory. Run `python3 docs/tools/tree.py` there to see the index. If using a file viewer without a shell, browse [the reference collection](images/) directly. Open only relevant images. The optional external scoring script is unnecessary for visual review.

## Apply the taste

Work in the user's language. Identify what must survive the intervention and the requested deliverable. A brief asking for colour only keeps the furniture, layout and camera fixed. A brief asking for a brighter room can still have directional light and deep local shadows.

Keep all seven principles in play. Pick zero to two motifs per scene. A reference earns its place when you can name a relationship worth transferring, such as how a low sill lets a seated reader see the street while a screen hides passing faces. A red booth, tropical plants and a nighttime exposure are choices for particular scenes. Do not make them defaults.

- **Critique.** Start with the strongest existing decision. Name the most consequential problem, the visible evidence and the smallest change that resolves it. Say what to preserve. If asked only to critique, stop there.
- **Direction or references.** Explain what each chosen reference contributes and what stays behind. Separate observed details from proposals. Never claim to have seen an image from its filename. Translate the direction to the user's medium. For a screen, apply tonal hierarchy, readable contrast, spacing and restrained colour without adding interior scenery by default.
- **Redesign.** Distinguish the edit target from style references. Preserve the original viewpoint, footprint, openings, circulation and requested features unless the brief changes them. For multiple views, use the approved first result as a consistency reference alongside each original view. Verify shared surfaces, light sources and left-right reversals. Treat dimensions as unverified without measurements.
- **New image.** Choose a specific use, viewpoint and path of light. For independent variants vary the underlying idea. Keep recurring elements consistent across views of one place. Use the available generator when the user requests images. When generation is unavailable, give a usable prompt and ordered inputs, clearly identifying what remains unrendered.

## Review

Apply the visual checks in the generation guide to actual outputs. A row of perfectly placed dirty cups can feel as staged as a spotless counter. If realism fails, reconsider where the camera could stand and who uses the space before adding wear. Regenerate critical failures when possible. State any remaining limitation. Never report an unseen result as checked.

Treat the original references as evidence and generated studies as experiments. Keep the skill files and the user's originals intact. Save new work in the user's project when requested.
