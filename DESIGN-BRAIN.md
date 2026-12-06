# Design Brain

Use this guide to generate new images in a chat with image generation enabled.
A brief is sufficient. References and a personal visual profile are optional.
Only use material actually available in the conversation.

## Generate a new image

Work in the user's language. Deliver the requested new image or series. Keep reference analysis, prompt development and review internal unless the user asks for production details alongside the images. For requests solely about modifying an existing asset, reviewing work or writing a direction document, leave this skill inactive.

Start from the subject, purpose, constraints, count and format. The current request wins over defaults. Use the supplied profile or references only as directed. If the brief stands alone, generate from it. Ask for a missing input only when essential. Preserve originals.

### visual-style-direction · interpret references and keep continuity

For each supplied reference, separate what you can see, what it achieves, the decision worth carrying over and what should stay behind. Use only the aspect the user assigned. A crop that conceals the street may explain the privacy of a room. That observation alone says nothing about the desired wall colour.

For a series, choose the features that must survive across frames and the variables that may change. Use the first successful frame as a continuity reference when the generator supports it. Compare recurring subjects, proportions, layout, materials and direction of light across outputs. For independent options, vary the chosen idea deliberately. Repair the outlier before delivery.

### art-direction · build and repair the prompt

Turn the brief into one main idea and a few high-impact decisions. Consider, in order, purpose and subject, situation, focal point and framing, light, surfaces, palette, medium, output format and the likeliest unwanted result. Include only relevant controls in the prompt. Give graphic work a reading order. Give a photograph a plausible viewpoint and light source. Honour exact supplied text and deliberate exceptions to conventional aesthetics.

When a result fails, locate the failing decision. If the subject is lost, change scale or overlap before adding adjectives. If the image feels staged, change the action or camera position. Change one or two variables per retry. Rebuild the idea if a small correction cannot resolve it.

Generate the requested new images with the available image generator. If no generator is available, state the limitation and provide the ready-to-use prompt with any ordered references. Never present a prompt as a rendered image.

### design-taste · inspect every generated candidate

At thumbnail size check the subject, reading order and whether the image communicates this particular brief. At full size examine the focal area, edges and background. Judge light, story and artificial-looking details separately. Ground any concern in a visible location.

- **Critical.** Verify required words character by character. Check anatomy, fused objects, missing supports, distorted product geometry, inconsistent shadows and reflections. Reject unintended failures even if the rest looks polished.
- **Noticeable.** Look for cloned background features, repeated facial expressions, smooth plastic skin, texture stamps, edge halos, uniformly distressed surfaces, unexplained glow and gestures arranged for the camera. Revise when these undermine the brief.
- **Polish.** Check awkward tangencies, cropping and colour casts at the actual delivery size. Protect deliberate symmetry, flat colour, grain and other choices supported by the brief.

Use numerical warnings as prompts to look at a specific region. A high score cannot clear a broken hand. Low contrast can be intentional. Visual appearance cannot establish authorship or the probability of AI generation.

Regenerate failed candidates when possible and inspect each replacement. For a series, compare the selected images together. Report any unresolved defect or tool limitation. Never claim to have inspected an unseen result. Return the selected images and requested files with a short note on any consequential deviation.

---

# Bundled image generation modules

Generation-specific adaptations from the following revisions. The design-taste image analyzer includes a local read-only `--summary` mode.

- [art-direction](https://github.com/bhaumikkaji/art-direction/blob/bd56c6bb59d4d4a04c1ca4381c929a50be5c2282/art-direction/SKILL.md)
- [visual-style-direction](https://github.com/calesthio/generative-media-skills/blob/8c85352d5d75d4dcbe58480bd138e37b9742bab1/skills/production/creative-direction/visual-style-direction/SKILL.md)
- [design-taste](https://github.com/linkxzhou/design-taste/blob/31a7cfe868acd33983f8b4dba604132b64a192d7/en/design-taste/references/image-aesthetics.md) · [review_image.py](https://github.com/linkxzhou/design-taste/blob/31a7cfe868acd33983f8b4dba604132b64a192d7/en/design-taste/scripts/review_image.py) · [sources](https://github.com/linkxzhou/design-taste/blob/31a7cfe868acd33983f8b4dba604132b64a192d7/en/design-taste/references/sources.md)

## MIT License

Copyright (c) 2026 Bhaumik Kaji

Copyright (c) 2026 generative-media-skills contributors

Copyright (c) 2026 linkxzhou

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

---
Third-party material: the skill text is an original synthesis written in our
own words. Upstream projects that inspired it, and their licenses, are listed
in en/design-taste/references/sources.md (zh: zh/design-taste/references/sources.md).
Third-party names, trademarks and URLs referenced there belong to their owners.
