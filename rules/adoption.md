# AI Change Adoption

Use only when `Adopt = true`.

## Purpose

Allow an optimized/fixed final design to actually incorporate AI-proposed changes without pretending those changes came from the original source.

## Adoption status

An incorporated AI-originated design change becomes:

`ADOPTED_AI_CHANGE`

It may appear in the formal revised design because the user authorized AI modification.

## Adoption rules

1. Adopt only changes needed to address identified issues or explicitly requested optimization goals.
2. Prefer the smallest coherent change that preserves the concept's core direction.
3. Do not invent external facts, market data, licensed IP availability, legal claims, or unverified platform constraints.
4. Do not silently resolve a major product/design fork when several materially different options remain plausible; keep the fork visible unless the user authorized choosing the best option.
5. Do not adopt changes that contradict a clear user constraint.
6. Re-run gameplay, fusion, scoring, and prototype checks on the revised design when those checks are active.


## Adoption from generated visuals

A detail that exists only in an ImageGen output is **not** adopted merely because the user refers to the image generally.

If the user explicitly adopts a visual-only detail, record the resulting `ADOPTED_AI_CHANGE` with evidence that includes:

- the `VisualAssetId`; and
- the user's explicit adoption statement.

Example: `采用 IDEA-001-VIS-GAMEPLAY-001 里的资源塔机制` may adopt the resource-tower concept; `按刚才那张图继续完善` does not automatically adopt every incidental visual detail.

## Required provenance output

When any AI-originated change is adopted, append:

```text
## 本版AI修改
- <what changed and why>
```

Keep this concise. It is a change log, not hidden reasoning.

## Suggest + Adopt behavior

A proposal can move through:

`AI_SUGGESTION -> ADOPTED_AI_CHANGE`

Only when authorization exists.

Unselected suggestions remain under `AI建议` and do not enter active design.


When more than one idea or asset exists, require the full collection-unique VisualAssetId. A shortened legacy ID may be accepted only when it resolves unambiguously to exactly one asset.
