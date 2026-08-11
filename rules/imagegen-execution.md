# Codex ImageGen Execution

Game Idea Forge v1.7 uses Codex's built-in `$imagegen` Skill as the canonical renderer for original concept images.

## Dependency preflight

Before the first image generation attempt in a request, verify that Codex can invoke `$imagegen`.

- Preflight is not an ImageGen generation call and does not consume the generation budget.
- If `$imagegen` is unavailable, do not attempt repeated calls.
- Mark affected assets `PROMPT_READY`, record `Failure Reason: IMAGEGEN_UNAVAILABLE`, preserve the final prompt/spec, and continue the text deliverable.
- Do not silently substitute a third-party image generator.

## Pre-generation order

Before invoking `$imagegen`:

1. assign a globally unique task-local `VisualAssetId` scoped by `IdeaId`;
2. resolve `DesignBasis` and `VisualStylingBasis` using `rules/visual-status.md`;
3. build the relevant GameplayViewSpec or ArtDirectionSpec;
4. pass `rules/visualization-gate.md`;
5. ensure the prompt does not add unsupported gameplay rules;
6. check per-asset, per-idea, and per-collection/request budgets.

## VisualAssetId contract

Use IDs that are unique inside the whole `IdeaCollection`:

```text
<IdeaId>-VIS-GAMEPLAY-001
<IdeaId>-VIS-ART-001
<IdeaId>-VIS-ART-002
```

Example:

```text
IDEA-002-VIS-GAMEPLAY-001
```

For a single-idea document, the full ID is still preferred. A shortened legacy reference such as `VIS-GAMEPLAY-001` may be interpreted only when exactly one matching idea/asset exists; otherwise require the full ID.

## Generation budget

### Per asset

- maximum attempts per individual asset: **2** (initial + one correction).

### Per idea

- maximum `$imagegen` calls per idea per user request: **6**.

### Per collection/request

AUTO mode:

- single idea: collection budget = **6 calls**;
- 2-3 ideas: collection budget = **3 calls total**;
- more than 3 ideas: collection budget = **3 calls total**, and AUTO prioritizes at most the first three eligible gameplay previews in source order unless the user explicitly prioritizes ideas;
- AUTO multi-idea requests do **not** generate art/theme images by default; they remain `ELIGIBLE_NOT_GENERATED` when applicable.

EXPLICIT mode:

- default collection budget = **12 calls total** unless the user explicitly requests a broader batch;
- still respect the per-idea 6-call and per-asset 2-attempt caps unless the user explicitly starts a new iteration round.

### Priority when budget is tight

1. explicitly requested gameplay preview;
2. explicitly requested art direction;
3. AUTO gameplay preview;
4. AUTO art/theme image for a single-idea request;
5. corrective regeneration for the most material mismatch.

If the collection budget is exhausted, do not silently continue generating. Mark later eligible assets `ELIGIBLE_NOT_GENERATED` or keep a generated-but-imperfect asset with `Failure Reason: BUDGET_EXHAUSTED` and `Validation Status: NEEDS_REVISION`.

A new explicit user request to iterate images starts a new generation round/budget.

## Prompt construction

Prompts should describe:

- purpose and image type;
- orientation/aspect ratio;
- camera/viewpoint;
- playfield spatial relationships;
- key entities/objects;
- current player action;
- visible feedback and decision signal;
- rendering/art direction;
- important negative constraints;
- explicit instruction that incidental UI/decorative details are non-authoritative when needed.

Gameplay readability has priority over cinematic polish for gameplay-preview images.

## Result inspection

After generation, inspect material invariants. Examples:

- wrong portrait/landscape orientation;
- reversed player/enemy layout;
- missing/incorrect lane or playfield structure;
- missing required unit/building/object category;
- invented critical UI/control that changes a game rule;
- cinematic poster instead of gameplay explanation;
- multiple requested art directions that are merely palette variants;
- protected logos/characters/exact UI copied from references.

A materially wrong result is not compliant. Use at most one correction attempt for that asset unless the user explicitly requests further iteration.

After inspection, record `Validation Status` from `rules/visual-status.md`.

## Output location and no-overwrite rule

Never write user-generated images into the installed Skill directory such as `$HOME/.agents/skills/game-idea-forge/`.

Prefer:

```text
game-idea-forge-output/<RunId>/<IdeaId>/visuals/
```

Recommended filenames:

```text
IDEA-001-VIS-GAMEPLAY-001_gameplay-preview_v001.png
IDEA-001-VIS-ART-001_art-theme-a_v001.png
```

Rules:

- never overwrite an existing visual asset unless the user explicitly requests replacement;
- if a filename exists, increment `_v002`, `_v003`, ...;
- if Codex returns an asset reference without a filesystem path, return/reference it directly rather than inventing a path.

## Failure handling

If `$imagegen` fails after preflight:

1. state that no compliant image was generated if no usable result exists;
2. retain the exact final prompt/spec;
3. mark `PROMPT_READY` with `Failure Reason: IMAGEGEN_FAILED` when generation produced no usable asset;
4. if a generated result exists but remains materially wrong after budget is exhausted, mark it `GENERATED_BY_IMAGEGEN` + `Validation Status: NEEDS_REVISION` and list remaining issues;
5. continue the text deliverable.
