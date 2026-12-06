# Design Brain · Anton

Use this guide for the user's current design brief. The workflow, seven principles
and review rubric are all included below. The user can provide images separately.
Treat filenames as examples. Work from supplied images or the written brief when
the collection is unavailable. No local files, scripts or external skills are required.
Skip tool-specific steps that are unavailable in this chat.

References and examples are available at https://github.com/planeta-237/design_brain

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

# Taste

Distilled from the reference set in `images/` (visual-style-direction lens: transfer mechanisms, not surfaces). Anton edits and approves; agents do not modify this file without permission.

## One-sentence thesis

Weight, warmth, and restraint: honest heavy materials and a muted palette lit by one intentional light, with softness — organic form, nature, water, worn texture — set against the mass.

## Invariants (the taste itself — apply to any subject)

1. **Light is the primary material.** One directional source with real shadow shape, plus one warm counterpoint (lamp, candle, low sun). Scenes live in dusk, rain, morning, overcast — never flat, even, bright illumination. High contrast between deep shadow and warm light.
2. **Material honesty.** Heavy, permanent, tactile: concrete, stone, solid wood, leather, aged metal, fired clay. Surfaces show making and time — formwork marks, patina, water stains, wear. Nothing glossy-new, nothing disposable.
3. **Palette discipline.** 1 dominant + 1–2 supporting + at most 1 saturated accent, all muted. Earthy range by default (grey, brown, green, terracotta), but the dominant hue follows the subject — the discipline matters, not the specific colors.
4. **Softness against mass.** Somewhere in the frame, an organic counterweight to the heavy structure: curved geometry, plants, water, draped fabric, drifting light. The tension between rigid and soft is the signature move.
5. **Filtered, not exposed.** Transparency is mediated — glass block, lattice, ribbed glass, screens, canopy, fog. Light and views arrive diffused; nothing is fully on display.
6. **Spaces invite slow occupation.** Low, heavy, tactile furniture; places built for staying. If people appear, they are doing something mundane, not posing.
7. **Documentary realism.** Candid asymmetric framing, foreground occlusion, film grain, signs of use. The image should pass as a photograph of a real place with a history.

## Motif families (evidence, not law — pick at most 1–2 per task, or none)

Current reference set is one family, heavily sampled. Treat these as a library that rotates, not a uniform:

- **Tropical brutalism** (the whole current set): jungle pressing in, indoor pools and ponds, glass-block walls, board-formed concrete, terracotta, teak, sunken lounges, 1970s pavilion architecture.
- Signature moves worth reusing *when they fit the subject*: glass-block glow · oculus light beam · tree through the roof · water inside the living space · single lamp in a dark room.

New reference batches should add families (urban, winter, workspace, objects, graphics) — invariants stay, motifs accumulate.

## Anti-patterns (what this taste rejects, any subject)

- Bright, even, shadowless light; HDR glow; teal-orange grading
- Glossy new surfaces, sterile white minimalism, corporate glass modernism
- Neon saturation, rainbow palettes, accent colors not earned by the scene
- Dead-center symmetric "epic" compositions; decorative clutter
- Plastic perfection: no wear, no grain, no history — the generated look

## Notes for applying the taste

- Any subject, checklist: directional light + warm counterpoint · honest worn material · muted palette with one accent · one soft element against the mass · candid framing. That's the taste without a single plant.
- For web/UI: dark muted grounds, warm accent light, generous negative space, textured surfaces over flat color, nothing neon, nothing default-AI-gradient.

# Generation

Read `taste.md` first. Keep its seven invariants across subjects. Use zero to two motifs per image and vary them across a series.

## Before writing the prompt

For any subject, decide what must still be recognizable when the lighting, props and finish change.

For a space, start with the seat you would choose. What does it let you see, and what does the building keep from you? When using a reference, name the relationship worth carrying over. A warm patch covering two places at a table long enough for twenty tells you something about scale. “Warm wood” loses that information.

Try the room in ordinary daylight, empty of people and loose props. If nothing survives except the finish, change the section, the route through the room or the relationship to the street. Weather can change how the place works. A roof decides how far rain gets in. The height of a sill decides how much of a snowbound street a seated guest sees.

## Prompt

One idea, three decisions. Use the rest of the taste as review criteria. Keep the prompt short enough that the model can resolve ordinary details.

1. **What happens here?** State the subject and the specific moment. For interiors, give the room one memorable spatial relationship that follows from its use.
2. **Why stand here?** Choose camera height, lens and sightline. Say which planes overlap from this spot. A doorway can hide half a room if that is where the photographer actually stood.
3. **What does the light reveal?** Trace the main source across a material to where it falls away. Place the warm counterpoint where the space needs it. With a single lamp, its bounce can supply the warmth.

Keep materials and palette economical. Wear belongs where the body, tools or weather touch a surface. Let a person do something the place requires if their presence changes the read. Avoid arranging evidence of spontaneity. Grain, a cropped stranger and an abandoned drink can become a formula of their own.

Default to a vertical 3:4 or 4:5 documentary photograph with subtle grain. Exclude the likeliest failure for this shot. Keep the full rejection list below for review.

## Review before showing

- **At thumbnail size**, name the dominant shape and what interrupts it. For a room, pick a seat. Can you still distinguish the rooms without reading the captions? If a scene could advertise almost anything (“generic epic”), change the spatial idea or viewpoint.
- **At full size**, check P0 failures in anatomy, lettering, support, clearances, shadows and reflections. In interiors, check the routes a guest and a worker need to take. Regenerate failures without patching.
- **Score separately** — Light (can you account for the shadows and highlights?), Story (one feeling grounded in something visible), AI hygiene (what looks arranged for the camera?). Check for uniform distress or sheen, tiled textures, false symmetry, glossy perfection, decorative clutter, flat fill, HDR bloom, god-rays, flare, teal-orange grading and excess saturation.
- **Remove the photographer.** Would the objects still be there, in those positions? If the entire story depends on a carefully placed prop, try the frame without it. For a controlled comparison keep the viewpoint, geometry and light fixed while changing occupancy.
- When available, run `review_image.py <image> --type ai` from design-taste. Its technical score can reward a staged image and penalize intentional darkness. Record the visual decision separately.

## Midjourney specifics

- **Start with the original references directly under `images/`.** Treat `images/generated/` as experiments. Upload 2–5 files as `--sref` (URLs) instead of describing style in words. Pick by motif using the filename index — e.g. glass-block glow → `pavilion-glass-block-glow-jungle-dusk.jpg`, `entrance-green-glass-block-wall-rain.jpg`; pool + jungle → `living-room-indoor-pool-jungle-glass-wall-sun.jpg`.
- **Keep the text prompt about content, not style.** With sref active, describe *what* is in the scene; style words that conflict with the reference hurt. Add style words only when the sref result drifts.
- `--sw 100` default; raise toward 300 if the output ignores the taste, lower if it copies the reference's content instead of its style.
- Mixing 2–3 sref images from *different* motifs (one glass-block, one water, one material close-up) transfers the mechanism, not one photo's identity.
- Moodboards (web UI) are the alternative to sref: build one from the whole `images/` set for a stable personal style profile; note `--sw` does not apply to moodboards.
