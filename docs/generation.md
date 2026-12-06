# Generation

How to turn `taste.md` into image-generation prompts. Combines the Prompt Stack (art-direction skill) with Midjourney style-reference mechanics. Read `taste.md` first — this file only adds promptcraft.

## Prompt stack, pre-filled with the taste

Fill layers in this order; taste defaults in brackets, override only when the task demands:

1. **Subject & purpose** — from the task. One primary idea only.
2. **Context & story** — [private pavilion / residence / bathhouse; humid tropics; dusk or rain]
3. **Composition** — [interior framed by heavy structure; nature intruding through an opening; low camera, 35mm environmental]
4. **Light** — mandatory, never skip: [deep shadow + one warm source: lamp, candle, sunbeam through oculus or glass block; dusk/rainy ambient]
5. **Materials** — [board-formed concrete, rough stone, teak, terracotta, leather, brass; visible patina and weathering]
6. **Palette** — controlled: dominant concrete grey + deep green, secondary warm brown/terracotta, one accent (green marble / burgundy / muted pink). No saturation outside the accent.
7. **Style** — only if needed: [1970s tropical brutalism, architectural photography, film grain]
8. **Output** — [vertical 4:5 or 3:4 for references; --sw 100–200 with sref]
9. **Negative** — always include: [no bright even lighting, no white sterile minimalism, no neon, no glass-office modernism, no clutter, no people unless asked, no muddy oversaturation]

Rules from the art-direction skill that matter most: never a subject-only prompt; camera and light controls are mandatory; constrain 3–4 decisions that matter, let the model handle the rest; if output is wrong, change the idea, don't pile on constraints.

## Anti-slop layer (mandatory — this is what separates taste from AI soup)

The taste layer controls *what* is in the frame. This layer controls whether the result looks like a photograph or like generated content. Apply all three parts on every prompt.

**1. Realism cues (add to composition/style layers):**
- Language of documentary photography, not "beautiful render": candid framing, slight asymmetry, subject off the thirds point, foreground occlusion (a plant leaf, a door frame cutting into the frame).
- Signs of use: worn leather, water stains on concrete, scuffed terracotta, half-finished coffee on the table, a folded newspaper. Perfectly clean surfaces read as CGI.
- Film cues: 35mm film, subtle grain, slightly lifted blacks, muted contrast — not HDR clarity everywhere.
- Optional life: one person, partially in frame, doing something mundane — a moment, not a pose. "Pleasant but forgettable" (no moment, no tension) is a failure mode on its own.

**2. Anti-slop negatives (extend the negative prompt):**
no plastic poreless surfaces, no uniform specular sheen, no HDR glow or bloom, no teal-orange grading, no volumetric god-rays, no lens flare, no dead-center symmetry, no mirrored background, no impossibly perfect architecture, no repeated/tiled textures, no gibberish text on signs or labels (prefer text-free scenes), no oversaturation

**3. Self-review before showing the result** (rubric from design-taste's image-aesthetics):
- P0 check: anatomy/text/physics artifacts, reflections that don't match, impossible geometry → regenerate, don't patch.
- Score the three dimensions that fail most often: Light (one consistent source?), Story (can you name the feeling in one word?), AI-hygiene (does it look "generated" at arm's length?).
- The "generic epic" test: could this image illustrate anything for anyone? If yes — it has no direction; add a specific moment, weather, or imperfection and regenerate.
- If a review script is available (`review_image.py --type ai` in the design-taste skill), run it for numbers; eyes still decide.

## Midjourney specifics

- **The `images/` folder is the style reference.** Upload 2–5 files as `--sref` (URLs) instead of describing style in words. Pick by motif using the filename index — e.g. glass-block glow → `pavilion-glass-block-glow-jungle-dusk.jpg`, `entrance-green-glass-block-wall-rain.jpg`; pool + jungle → `living-room-indoor-pool-jungle-glass-wall-sun.jpg`.
- **Keep the text prompt about content, not style.** With sref active, describe *what* is in the scene; style words that conflict with the reference hurt. Add style words only when the sref result drifts.
- `--sw 100` default; raise toward 300 if the output ignores the taste, lower if it copies the reference's content instead of its style.
- Mixing 2–3 sref images from *different* motifs (one glass-block, one water, one material close-up) transfers the mechanism, not one photo's identity.
- Moodboards (web UI) are the alternative to sref: build one from the whole `images/` set for a stable personal style profile; note `--sw` does not apply to moodboards.

## Text-only fallback (no sref available)

Compress the taste into one style clause appended to the subject:

> …photographed at dusk in humid tropics, deep shadows with a single warm lamp, board-formed concrete and rough stone, glass-block wall glowing softly, still dark-green water, lush plants pressing in, 1970s tropical brutalism, 35mm architectural photography, film grain —no bright even light, sterile white minimalism, neon, clutter

Swap the bracketed motifs to match the subject; keep light + material + palette + negative intact — those carry the taste.
