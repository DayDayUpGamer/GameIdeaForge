# Gameplay Preview Image

The goal is to let a reviewer understand **how the game plays at a glance**.

## Preferred visual forms

1. portrait/landscape gameplay mockup matching target platform;
2. isometric/top-down/side-view battle mockup matching actual play perspective;
3. gameplay diagram-like scene with external Markdown callouts;
4. short multi-frame sequence only when one still cannot explain the loop.

Do not default to cinematic key art.

## Scene selection

Choose the smallest representative moment that demonstrates:

`Player Action -> Visible Feedback -> Information -> Next Decision`

Prefer a decision-rich mid-session moment over an empty starting screen.

## GameplayViewSpec

Use applicable fields:

```text
Purpose
ScreenOrientation / AspectRatio
CameraView
BattlefieldLayout
PlayerSide / EnemySide
KeyEntities
KeyBuildingsOrObjects
KeyUIControls
CurrentPlayerAction
VisibleFeedback
DecisionSignal
ImportantSpatialRelationships
Motion/CombatState
ReadabilityPriority
Avoid
SourceRefs
DesignBasis
VisualStylingBasis
```

The hard gate requires player action, visible feedback, playfield/spatial structure, and key gameplay entities. Soft composition details may remain exploratory.

## AI-suggestion gameplay

If `Author=true` or `Suggest=true` and the AI-authored/suggested gameplay direction coherently satisfies all hard gate requirements, it may be visualized without adoption.

Label it:

```text
Design Basis: Exploratory AI Design
Visual Styling Basis: Exploratory Visual Styling
Adopted: No
```

The image is for understanding the proposal, not evidence that the proposal is final.

## UI and text

- show enough UI to communicate interaction, not a speculative production UI;
- avoid tiny AI-rendered text for critical explanation;
- prefer simple icon/button shapes and exact labels in accompanying Markdown;
- do not introduce unsupported currencies, timers, scores, abilities, buttons, or counts.

## Design vs styling

A confirmed gameplay structure does not mean the image's art styling is confirmed.

Example:

```text
Design Basis: Confirmed Design
Visual Styling Basis: Exploratory Visual Styling
```

Use `rules/visual-status.md` rather than combined labels.

## Result and field linkage

Assign a collection-unique ID:

```text
<IdeaId>-VIS-GAMEPLAY-001
```

Example:

```text
IDEA-001-VIS-GAMEPLAY-001
```

Add a compact link in the localized `gameplay_preview` field:

```text
视觉资产：IDEA-001-VIS-GAMEPLAY-001
Visual Asset: IDEA-001-VIS-GAMEPLAY-001
```

Keep the textual gameplay preview. The image supplements it.

After generation, validate orientation, spatial relationship, lanes/playfield, key entities, current action, visible feedback, and decision signal. Record `Validation Status`. A materially wrong image must not be presented as ready.

## Hard constraints

Do not:

- claim the mockup is an implemented game screenshot;
- silently add missing gameplay rules;
- copy protected characters/logos/exact UI from a reference game;
- treat visual polish as proof the mechanics are fun;
- import ImageGen incidental details back into the formal design without explicit user adoption.
