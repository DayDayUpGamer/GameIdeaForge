# AI Proposal Confirmation and Change Adoption

Load when the user confirms AI-authored proposal content or authorizes AI changes to an active design.

## 1. Confirming an AI-authored proposal

When the user explicitly confirms a whole AI-authored proposal or selected authored fields as current design:

`AI_AUTHORED_PROPOSAL -> CONFIRMED_AI_PROPOSAL`

Examples:

- `采用这版方案作为当前设计`
- `确认这版`
- `就按这个方案继续`

Confirmation requires explicit authorization; generation alone never confirms a proposal.

If a `DESIGN_FORK` working default is included, confirmation confirms that branch only when the user's statement clearly covers the whole proposal or explicitly names the fork.

Confirmation is provenance, not a new design change. It does not by itself alter Design Maturity/Prototype scores because the design specification is unchanged.

## 2. Adopting AI modifications to an active design

When `Adopt=true` for optimization/fix/revision work, incorporated AI-originated modifications become:

`AI_SUGGESTION -> ADOPTED_AI_CHANGE`

or a later modification of confirmed AI proposal content becomes `ADOPTED_AI_CHANGE`.

Rules:

1. Adopt only changes needed for identified issues or the user's explicit optimization goal.
2. Prefer the smallest coherent change that preserves core direction.
3. Never invent external facts/market data/licensing/legal/implementation claims.
4. Never silently resolve a new `DESIGN_FORK` unless the user explicitly authorizes choosing the best/default branch.
5. Never contradict a clear user constraint.
6. Re-run relevant gameplay/fusion/scoring/prototype checks when formal design content changes.

## 3. Generated visual details

A detail that exists only in ImageGen output is not adopted merely because the user refers to the image generally.

Explicit visual-only adoption must record:

- full collection-unique `VisualAssetId`;
- the user's explicit adoption statement.

Example:

`采用 IDEA-001-VIS-GAMEPLAY-001 里的资源塔机制`

may create an `ADOPTED_AI_CHANGE`.

`按刚才那张图继续完善`

does not automatically adopt every incidental visual detail.

## 4. Visible change/confirmation notes

For actual AI modifications incorporated into an active design, append a concise:

```text
## 本版AI修改
- <what changed and why>
```

For whole-proposal confirmation, a compact state label such as `设计状态：Confirmed AI Proposal` is sufficient; do not mislabel confirmation itself as a modification.
