---
name: design-brain
description: Generate new images from a brief using personal references, a supplied taste profile or an optional example style. Use for requests such as «сгенерируй по Design Brain» or «создай изображение по моим референсам». Scope is new image generation and its internal quality checks only.
---

# Design Brain

Resolve package paths from this file. Read [the generation guide](docs/generation.md) before prompting. Only when the user selects Anton's style, apply [his profile](docs/taste.md) and choose relevant examples from [his collection](images/). The method works without the collection or third-party skills.

## Generate a new image

Work in the user's language. Deliver the requested new image or series. Keep reference analysis, prompt development and review internal unless the user asks for production details alongside the images. For requests solely about modifying an existing asset, reviewing work or writing a direction document, leave this skill inactive.

### Interpret the brief

- Start with the subject, intended use, constraints, count and format. The current request takes priority over any profile. With only a brief, proceed from it. Choose a fitting medium and composition without imposing a preset aesthetic.
- Use the user's references or named profile when provided. Inspect actual images. Respect the assigned role of each, such as palette only, rhythm, framing or texture. Never infer details from filenames. If a required reference is missing, ask for it.
- Separate explicit preferences from guesses. Look for relationships that carry across subjects and use negative examples to narrow them. A preference for one strong focal point could become a single oversized letter on a poster or a brightly lit face in a crowd. Transfer the effect without importing incidental props. Keep conflicting preferences specific to their context.
- Do not borrow a sample profile unless the user selects it. Treat previous generated outputs as experiments unless the user identifies a result as a reference. Keep the user's source files intact.

### Generate

Build a short prompt around one visual idea. Specify what leads the eye, how the frame is organised and which decisions convey the requested style. For photography account for light and viewpoint. For graphic work account for hierarchy, shape and any exact text. Keep the medium and format appropriate to the brief.

Use the available image generator to create the requested outputs. For independent options, vary a meaningful choice. For a coherent series, hold shared features steady. If no generator is available, say so and provide a ready-to-use prompt with the required reference order. Never present a prompt as a rendered image.

### Check before showing

Inspect each actual output at a glance and at intended size. Run these checks even without additional skills.

1. Compare the result with the subject, constraints, chosen references and intended medium. Does the key preference survive if you mentally remove the most obvious borrowed motif?
2. Reject critical failures such as garbled required text, wrong subject, unintended anatomical errors, impossible support, merged objects or inconsistent reflections. Judge deliberate stylisation against the brief.
3. Look for an artificial or generic feel. Check repeated near-identical detail, uniform distress or shine, decorative clutter, staged gestures and light without a source. If the picture could illustrate any unrelated brief, make the action or composition more specific. Do not impose photographic realism on a graphic or add dirt and grain by default.
4. Regenerate failed candidates when possible, changing the cause of the failure while preserving what worked. Inspect the replacement. If a blocking defect remains or a tool limit stops generation, say what remains unresolved. Do not claim a candidate passed without seeing it.

When the user requests additional skills and they are available, use **design-taste** for visual artifact review, **visual-style-direction** for consistency across a series, or **art-direction** to refine a failed generation prompt. They are optional aids within generation. Technical scores describe properties such as sharpness and contrast. They cannot establish authorship or the probability of AI generation.

Return the selected images and any requested files. Keep the explanation short. Mention consequential deviations from the brief.
