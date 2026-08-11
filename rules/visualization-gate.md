# Visualization Gate

Use for AUTO or EXPLICIT visual generation. Game Idea Forge targets Codex; original concept images use the built-in `$imagegen` Skill.

The visual layer must never make the normalized text design less trustworthy.

## Runtime contract

For each visual asset:

1. resolve provenance/status;
2. build a source-grounded visual spec;
3. check the gate;
4. run the ImageGen dependency preflight;
5. invoke `$imagegen` when the gate passes and the collection/request budget permits;
6. inspect the returned image against material invariants;
7. correct/regenerate within `rules/imagegen-execution.md` budget;
8. assign `Validation Status`;
9. link the resulting globally unique `VisualAssetId` to the relevant field;
10. retain unresolved visual issues rather than over-iterating.

If `$imagegen` is unavailable or fails, do not claim generation succeeded. Preserve the final prompt/spec and mark `Prompt Ready / 未生成` with an explicit failure reason.

## Gameplay-preview gate

Gameplay-preview generation uses **hard requirements** plus **soft requirements**. Do not use a simple missing-field count.

### Hard requirements — all must be source-supported/adopted or, for Author/Suggest exploration, coherently defined as AI-authored/suggested design

1. **Player Action** — at least one meaningful player-controlled action.
2. **Visible Feedback** — an observable system response to that action.
3. **Playfield / Spatial Structure** — enough layout/spatial context to place the action and feedback.
4. **Key Gameplay Entities / Objects** — the minimum units, cards, tiles, buildings, characters, targets, etc. needed to understand the interaction.

If any hard requirement is materially missing, the gameplay-preview gate fails. AUTO must not invent it.

### Soft requirements — may be filled conservatively as visual-only assumptions

- orientation/aspect ratio;
- viewpoint/camera framing;
- a concrete decision-rich moment;
- non-critical UI composition;
- styling/material/light treatment;
- decorative environment details.

When hard requirements are complete but soft requirements are incomplete, the gate may pass with clearly labeled exploratory composition/styling assumptions. These assumptions are not design facts.

## AI-suggestion gameplay path

When `Author=true` or `Suggest=true`, an unconfirmed AI-authored/suggested proposal may still produce an **Exploratory Gameplay Visual** if:

- the proposal itself defines all hard requirements coherently;
- the output is clearly labeled `Design Basis: Exploratory AI Design`;
- `Adopt=false` unless separately authorized;
- the visual is never used as evidence that the proposal was accepted.

This supports visualizing a coherent AI-proposed concept without silently promoting it into the active design.

## Art/theme gate

AUTO art generation may use a source-supported/adopted formal theme **or a coherent Author-mode theme**. Author-mode art remains exploratory until confirmed/adopted.

EXPLICIT generation may also render an unadopted AI-proposed theme, but:

- `Author=true` for a main authored direction, or `Suggest=true` for optional/new directions;
- `Adopt=false` unless separately authorized;
- design/styling status must show the exploratory basis.

## Marketability boundary

An art concept can demonstrate presentation potential, not demand. Do not infer CPI/CTR/ROAS, audience demand, publisher fit, or commercial success from a generated image.

## External-reference boundary

External research is governed by `ReferenceResearch`; it is not automatically enabled by visual generation.
