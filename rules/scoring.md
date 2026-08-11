# Deterministic Collection, Maturity, and Potential Scoring

Use when `Evaluate = true` or `Compare = true`, unless the user does not want scoring.

Do not collapse document completion, design maturity, and gameplay potential into one number.

## Pre-visual scoring snapshot

**Freeze scoring inputs before visual generation.**

Collection Completeness, Design Maturity, Core Gameplay Potential, and Prototype Readiness must be calculated from the normalized text/design state before ImageGen output is considered.

Generated images cannot increase or decrease these scores merely because they look clearer, more polished, or more complete.

Re-score only when the formal design specification changes, for example after an explicitly authorized `ADOPTED_AI_CHANGE`. Confirming unchanged `AI_AUTHORED_PROPOSAL` content as `CONFIRMED_AI_PROPOSAL` changes provenance/approval state but does not by itself change the design scores. Image-only incidental details never affect scoring.

## Status values

- `1` = clear/resolved/supportable
- `0.5` = partial, exploratory, or conflicted but useful
- `0` = applicable/required but missing
- `N/A` = explicitly/genuinely not applicable

`N/A` must not hide unspecified information.

## A. Collection Completeness

Answers:

> Has the **Active Base Schema** been sufficiently filled?

### Field denominator

- Default schema: all 12 canonical default fields are collection-required; an explicitly justified `N/A` counts as complete (`1`).
- Custom schema: use fields marked required. If required/optional status is not declared, treat listed fields as required for collection completeness.
- Optional custom fields do not enter the denominator unless the user requests otherwise.

### Field status

- supported/resolved/authorized adopted content -> `1`
- concrete `AI_AUTHORED_PROPOSAL` or `CONFIRMED_AI_PROPOSAL` content -> `1` for **document completion**; provenance/confirmation is tracked separately
- explicit justified N/A -> `1`
- provisional `DESIGN_FORK`, partial/exploratory/conflicted, or optional unadopted `AI_SUGGESTION` content -> usually `0.5` for the affected field unless enough downstream specification exists to score the field itself separately
- unresolved `USER_INPUT_REQUIRED` / `⚠ 待补充` / unsupported -> `0`

Formula:

`Collection Completeness = completed required-field points / required-field count * 100`

Round to nearest whole percent.

This score says nothing about fun, originality, marketability, prototype readiness, or visual polish.

## B. Design Maturity

Answers:

> How much of the game design needed to reason about/prototype the concept is actually specified?

### Gameplay foundation — 60

- player-controlled operation: 10
- core rules/mechanics: 14
- action-feedback connection: 10
- information/meaningful decision structure: 10
- repeatable loop/testable partial loop: 10
- player/session/test objective: 6

### System structure — 20

- challenge/content structure: 7
- progression/development structure when applicable: 7
- edge/state rules sufficient for prototype reasoning: 6

### Presentation/readability — 10

Score only the **textual/design specification**, not generated pixels:

- theme/art-direction specification when relevant: 4
- textual gameplay-preview / visual-spec clarity: 6

### Product/context — 10

- target platform/input constraints when relevant: 5
- social/multiplayer/product constraints when relevant: 5

Formula:

`Design Maturity = sum(weight * status) / sum(applicable weights) * 100`

If more than 40% of design-maturity weight cannot reasonably be judged, output `信息不足` instead of a percentage.

## N/A guidance

Use `N/A` when context makes the criterion unnecessary, not merely absent.

Examples:

- explicit offline single-player with no social intent -> social may be N/A;
- multiplayer co-op with no coordination/social design -> social is `0`;
- `以后可能做好友合作` -> `0.5`;
- a game whose core interaction genuinely has no meta progression -> meta progression criterion can be N/A if the design intent is clear.

## C. Core Gameplay Potential

Internal design assessment, not market validation.

Equal-weight criteria:

- interaction clarity;
- player agency/decision quality;
- feedback strength;
- differentiation in described mechanic;
- continued-decision/replay potential.

Use `1 / 0.5 / 0 / N/A`.

- mean `>= 0.75` -> 高
- `0.45 - 0.74` -> 中
- `< 0.45` -> 低
- fewer than 3 applicable -> 信息不足

Include 1-3 evidence bullets. Never label this `market potential`.

## D. Confidence

When scoring is shown, include `评估置信度：低 / 中 / 高` or the localized equivalent.

Lower confidence for sparse, contradictory, speculative, poorly attributable, or mixed-idea sources.

A fully specified AI-authored proposal can have high **Design Maturity** but should not be described as validated/approved. Proposal provenance affects confidence/validation language, not whether the design is actually specified enough to prototype.
