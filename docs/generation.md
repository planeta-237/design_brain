# Generation

## Any profile

For new images, follow [Design Brain](../SKILL.md). Use the active brief and any selected profile. If there is no profile, use the brief alone. Choose format, palette, medium and level of realism for this task. State each input's role and the properties that must stay fixed. Write the prompt around the decision a viewer should notice first.

Check the result at small and intended size. Compare the hierarchy, text, geometry and consistency across variants with the brief. Test whether the preference still reads if you remove the reference's most recognizable object. A deliberate flat collage and a documentary photograph need different realism checks. Redo critical errors when possible.

## Optional example · Anton's photographic direction

The rest of this file applies only when using [Anton's profile](taste.md). Keep its seven invariants across subjects. Use zero to two motifs per image and vary them across a series.

### Before writing the prompt

For any subject, decide what must still be recognizable when the lighting, props and finish change.

For a space, start with the seat you would choose. What does it let you see, and what does the building keep from you? When using a reference, name the relationship worth carrying over. A warm patch covering two places at a table long enough for twenty tells you something about scale. “Warm wood” loses that information.

Try the room in ordinary daylight, empty of people and loose props. If nothing survives except the finish, change the section, the route through the room or the relationship to the street. Weather can change how the place works. A roof decides how far rain gets in. The height of a sill decides how much of a snowbound street a seated guest sees.

### Prompt

One idea, three decisions. Use the rest of the taste as review criteria. Keep the prompt short enough that the model can resolve ordinary details.

1. **What happens here?** State the subject and the specific moment. For interiors, give the room one memorable spatial relationship that follows from its use.
2. **Why stand here?** Choose camera height, lens and sightline. Say which planes overlap from this spot. A doorway can hide half a room if that is where the photographer actually stood.
3. **What does the light reveal?** Trace the main source across a material to where it falls away. Place the warm counterpoint where the space needs it. With a single lamp, its bounce can supply the warmth.

Keep materials and palette economical. Wear belongs where the body, tools or weather touch a surface. Let a person do something the place requires if their presence changes the read. Avoid arranging evidence of spontaneity. Grain, a cropped stranger and an abandoned drink can become a formula of their own.

Default to a vertical 3:4 or 4:5 documentary photograph with subtle grain. Exclude the likeliest failure for this shot. Keep the full rejection list below for review.

### Review before showing

- **At thumbnail size**, name the dominant shape and what interrupts it. For a room, pick a seat. Can you still distinguish the rooms without reading the captions? If a scene could advertise almost anything (“generic epic”), change the spatial idea or viewpoint.
- **At full size**, check P0 failures in anatomy, lettering, support, clearances, shadows and reflections. In interiors, check the routes a guest and a worker need to take. Regenerate failures without patching.
- **Score separately** — Light (can you account for the shadows and highlights?), Story (one feeling grounded in something visible), AI hygiene (what looks arranged for the camera?). Check for uniform distress or sheen, tiled textures, false symmetry, glossy perfection, decorative clutter, flat fill, HDR bloom, god-rays, flare, teal-orange grading and excess saturation.
- **Remove the photographer.** Would the objects still be there, in those positions? If the entire story depends on a carefully placed prop, try the frame without it. For a controlled comparison keep the viewpoint, geometry and light fixed while changing occupancy.
- When the user requests design-taste and it is available, run `review_image.py <image> --type ai` from that skill. Its technical score can reward a staged image and penalize intentional darkness. Record the visual decision separately.

### Midjourney specifics

- **Start with the original references directly under `images/`.** Treat `images/generated/` as experiments. Upload 2–5 files as `--sref` (URLs) instead of describing style in words. Pick by motif using the filename index — e.g. glass-block glow → `pavilion-glass-block-glow-jungle-dusk.jpg`, `entrance-green-glass-block-wall-rain.jpg`; pool + jungle → `living-room-indoor-pool-jungle-glass-wall-sun.jpg`.
- **Keep the text prompt about content, not style.** With sref active, describe *what* is in the scene; style words that conflict with the reference hurt. Add style words only when the sref result drifts.
- `--sw 100` default; raise toward 300 if the output ignores the taste, lower if it copies the reference's content instead of its style.
- Mixing 2–3 sref images from *different* motifs (one glass-block, one water, one material close-up) transfers the mechanism, not one photo's identity.
- Moodboards (web UI) are the alternative to sref: build one from the whole `images/` set for a stable personal style profile; note `--sw` does not apply to moodboards.
