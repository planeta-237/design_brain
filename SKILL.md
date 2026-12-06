---
name: design-brain
description: Build a reusable visual taste profile from examples and feedback, or apply Design Brain to critique, art direction, image prompts and redesign. Use for requests to infer or transfer a person's design preferences, including «собери мой визуальный вкус» and «примени Design Brain».
---

# Design Brain

Resolve package paths from this file. For repository work, follow [AGENTS.md](AGENTS.md). Read [the image guide](docs/generation.md) before writing image prompts. [Anton's profile](docs/taste.md) and the [reference collection](images/) form one optional example. Open relevant images only when that example is requested. No external skill is required.

## Choose the source of taste

Work in the user's language. Start from the current task, constraints and medium. Distinguish the work to change, positive examples, counterexamples and any saved profile. A project screenshot alone tells you what exists, not what its owner likes.

- If the user supplies a profile, apply it within the brief. A specific instruction for this project wins over an older preference. Keep one-off exceptions local.
- If they want to discover their taste, use their examples, stated preferences and corrections. Keep separate people's profiles separate unless asked to combine them.
- With only a brief, work from the brief. Make assumptions visible. If the goal is to infer taste and there is no evidence, ask for a meaningful comparison or a preference with a reason.
- For a named example profile, use its own rules and sources. Never import an example profile merely because it ships with the guide. If the requested profile is unavailable, ask for the file or its principles.

## Learn a profile

1. Inspect the supplied examples. Identify the particular part the user values or rejects. A liked layout can have a disliked palette. Never infer a visual property from a filename.
2. Look for decisions that survive a change of subject. Separate a recurring effect from the motif that produced it. Several crops of one project supply one piece of evidence. A stated preference can stand on its own. Mark speculative readings as tentative.
3. Check counterexamples. If two choices conflict, look for a condition that explains both. When it would change the recommendation, ask one concrete comparison question. Avoid averaging conflicting tastes into a bland compromise.
4. Test the strongest inference on a held-out example when available. Otherwise propose a different application and label it as a prediction. A useful principle should explain a choice and rule out an alternative. Drop or narrow it when it fails.

For a reusable profile, return a short Markdown block the user can carry to another session. Include the scope, confirmed preferences with evidence, tentative hypotheses, exceptions, optional motifs and one transfer test. Omit empty sections. No fixed number of principles. Keep user corrections distinct from model inferences. Never claim persistence across chats. Save or update a profile only when requested, in the user's chosen project location.

## Apply the profile

Decide what must survive. Translate the intended relationship into a decision in the target medium. If someone values a single obvious entry point, a poster may lead with one date while a booking screen leads with one action. Check what the viewer notices first. Colours and materials can change completely.

- **Critique.** Name what to keep and the most consequential mismatch. Cite visible evidence, suggest a specific change and say how to judge it. Stop there when only analysis was requested.
- **Direction.** Explain what each selected reference contributes and where it stops applying. A reference for spacing gives no permission to replace the typeface.
- **Redesign.** Preserve the requested constraints and the identity of the original. For several views, check the same features across all of them. For an interface, preserve required actions, accessibility and states. For a room, verify openings and circulation without guessing measurements.
- **Creation.** Choose composition, medium and format for the brief. Vary the idea across independent proposals. Keep shared features consistent across views of the same project. If the requested tool is unavailable, provide a usable brief or prompt and identify the unrendered work.

## Check the result

Compare with the brief first, then the selected preferences. Which visible decision demonstrates each priority? Would it survive removing the most obvious motif? What would change if the user preferred the opposite? If both preferences produce the same answer, make the decision more specific.

Inspect actual outputs at a glance and at intended size. Choose checks for the medium, such as reading order and legibility for graphics, interaction states for interfaces, physical support and reflections for photographs. Rework failures when possible. Never claim to have inspected an unseen output. Treat generated variants as experiments until the user gives feedback.
