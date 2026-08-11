# Auto Visual Policy

Game Idea Forge targets Codex. Visual generation is a presentation layer that can run automatically for the default collection schema without changing design provenance.

## Visual mode

Resolve one of three modes per request:

- `AUTO` — default for normal collection/finalization tasks that use `schemas/default.md` in Codex.
- `EXPLICIT` — the user directly asks to generate/draw/visualize gameplay or art images, or requests a Pitch Pack.
- `OFF` — the user explicitly says not to generate images.

Explicit negative instructions always win.

## Task-intent policy

AUTO does not mean every analytical task must call ImageGen.

- **Normalize / Finalize / Pitch-like delivery**: AUTO may render visuals when gates and budgets pass.
- **Evaluate-only `/idea-check`**: evaluate visual eligibility, but do not invoke `$imagegen` unless the user explicitly asks for images. Use `ELIGIBLE_NOT_GENERATED` when a useful visual could be generated.
- **Compare**: do not AUTO-render images merely to compare ideas. Evaluate eligibility only unless visuals/Pitch Pack are explicitly requested.
- **Suggest / Improve**: AUTO may render one exploratory gameplay visual for a coherent AI-proposed gameplay direction when the hard gameplay gate passes, subject to provenance labels and collection budget.

This keeps analytical review fast while preserving automatic visual support for normal concept deliverables.

## AUTO behavior

When rendering is permitted under AUTO:

1. **Gameplay Preview** — attempt one gameplay-preview asset when the hard gameplay gate passes.
2. **AI-authored / AI-suggestion gameplay** — when `Author=true` or `Suggest=true`, a coherent unconfirmed AI gameplay proposal may render as `Exploratory AI Design`; generation never implies adoption.
3. **Art / Theme** — attempt one art/theme asset only when the formal `可市场化的主题（美术）` / `Art / Market Theme` field contains a source-supported or explicitly adopted theme and the art/theme gate passes.
4. **Multi-idea collections** — obey the collection-level budget in `rules/imagegen-execution.md`; do not automatically generate art/theme images for every idea.
5. **External References** — never search the web automatically. `ReferenceResearch` must be explicitly requested.
6. **AI-authored / AI-proposed themes** — plain Normalize-only must not invent/generate a theme. When `Author=true`, a coherent authored theme may AUTO-render as exploratory art when task/budget policy permits. Optional Suggest-only themes remain exploratory and normally require explicit visual exploration/Pitch Pack.

If a gate does not pass, keep the text deliverable and mark the visual as `Insufficient Information` only when the missing visual would otherwise be expected.

If a gate passes but AUTO rendering is intentionally skipped because of analytical intent or collection budget, mark the asset `Eligible, Not Generated / 可生成但本轮未生成` when useful.

## EXPLICIT behavior

When `VisualMode = EXPLICIT`:

- render source-supported/adopted directions directly;
- if the user asks to **invent or explore** new visual directions, enable `Suggest + Visualize` while keeping `Adopt = false` unless separately authorized;
- a user can request one or more differentiated visual directions, subject to ImageGen per-asset/per-idea/per-collection budgets.

## Custom schema behavior

Do not force AUTO visuals for a custom base schema unless:

- the custom schema explicitly includes a visual asset field/section; or
- the user explicitly requests visuals/Pitch Pack.

## Field linkage

When a visual asset exists or is queued for the default schema, preserve the 12-field order and link the relevant field to the full collection-unique `VisualAssetId`:

- `玩法预览` / `Gameplay Preview` -> `<IdeaId>-VIS-GAMEPLAY-###`
- `可市场化的主题（美术）` / `Art / Market Theme` -> `<IdeaId>-VIS-ART-###`

Do not place large images inside the Markdown table. Put the actual asset record in `## Visual Assets` immediately after the structured text output or in the Pitch Pack.
