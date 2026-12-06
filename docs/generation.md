# Generation

How to turn `taste.md` into image-generation prompts. Combines the Prompt Stack (art-direction skill) with Midjourney style-reference mechanics. Read `taste.md` first — this file only adds promptcraft.

## Prompt stack, pre-filled with the taste

Fill layers in this order. **Invariants** carry the taste into any subject and are always on. **Motifs** are an optional library — pick at most one or two, or none; never stack them all, and never default to jungle + pool + glass block. Repeating one motif set across subjects is design fixation, not taste.

1. **Subject & purpose** — from the task. One primary idea only. The subject leads; the taste adapts to it, not the reverse.
2. **Context & story** — from the task: where, when, what just happened. [Invariant: a specific moment and weather, not "timeless beauty".]
3. **Composition** — [Invariant: candid documentary framing, slight asymmetry, foreground occlusion. Motifs: nature intruding through an opening; low camera; 35mm environmental.]
4. **Light** — mandatory, never skip. [Invariant: directional light with real shadow shape + one warm counterpoint; dusk / rain / morning / overcast — pick per scene. Motif: sunbeam through oculus or glass block.]
5. **Materials** — [Invariant: honest heavy materials with visible wear — concrete, stone, wood, leather, metal with patina. Motifs: board-formed concrete, terracotta, teak, brass.]
6. **Palette** — [Invariant: 1 dominant + 1–2 supporting + ≤1 accent, muted saturation. Dominant/neutral chosen per subject — deep green is a motif, not a law; a winter street scene can be grey-brown-blue and still be in taste.]
7. **Style** — only if needed: [documentary architectural photography, 35mm film grain. Motif: 1970s tropical brutalism — only when the subject actually is tropical.]
8. **Output** — [vertical 4:5 or 3:4 for references; --sw 100–200 with sref]
9. **Negative** — always include: [no bright even lighting, no sterile minimalism, no neon, no corporate gloss, no clutter, no muddy oversaturation]

Sanity check before generating: if the prompt would produce the same room as the last generation with only the furniture swapped — the subject lost. Rewrite layer 2–3 from the actual task.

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

Compress the taste into one style clause appended to the subject — invariants only, motifs swapped per subject:

> …documentary architectural photograph, directional [dusk / overcast / morning] light with one warm counterpoint, honest worn materials with patina, muted palette with a single accent, 35mm film grain, candid asymmetric framing —no bright even light, sterile minimalism, neon, HDR glow, clutter

Motif clauses to add only when the subject calls for them: "glass-block wall glowing softly" · "still dark-green water" · "lush plants pressing in" · "1970s tropical brutalism". One or two, not all.
