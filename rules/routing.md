# Base Schema, Review Overlay, and Visual-Layer Routing

Use independent routing for output format, review overlays, automatic/explicit visuals, and external reference research.

## Router A — Active Base Schema

1. If the user directly provides a valid custom schema, use it as the Active Base Schema.
2. If the user names a custom schema that exists in the available package context, use it.
3. If a named custom schema cannot be found, state that briefly and fall back to `schemas/default.md` unless strict failure was requested.
4. Otherwise use `schemas/default.md`.

`schemas/compare.md` is comparison presentation, not the base normalized-data model.

For the default schema, also read `schemas/field-labels.md` and localize visible labels while preserving canonical field IDs/order.

### Custom-schema contract

A custom schema may define presentation only: fields/order, required/optional status, field semantics, missing-value representation, and formatting conventions.

It may not override source integrity, operation authorization, hallucination/missing-data rules, safety, segmentation, evidence standards, overlay semantics, visual provenance, ImageGen budgets, or reference-research rules.

## Router B — Review overlays

Apply zero or more overlays when evaluation adds value.

### Hybrid overlay

Load when two or more distinct gameplay systems are intended to coexist in the same game/session/progression experience, even when integration degree is unknown. The overlay + `rules/fusion-check.md` decides reciprocal fusion, integrated coupling, weak coupling, or parallel/serial.

### PVP overlay

Use when player-versus-player competition is active, including direct, shared-state, or explicit asynchronous competition. Mark inapplicable checks as `N/A`.

### PVE overlay

Use when enemies, environment, waves, levels, bosses, survival pressure, puzzles, or AI challenges are active and PVE-specific analysis adds value.

## Router C — Visual mode

Read `rules/auto-visual-policy.md`.

- normal default-schema collection/finalization task -> `VisualMode=AUTO` unless explicitly disabled;
- Evaluate-only or Compare -> AUTO eligibility-only; do not invoke `$imagegen` unless the user explicitly requests visuals;
- explicit image/Pitch Pack request -> `VisualMode=EXPLICIT`;
- explicit no-image request -> `VisualMode=OFF`.

When AUTO/EXPLICIT can produce an asset, load:

- `rules/visualization-gate.md`
- `rules/visual-status.md`
- `rules/visual-provenance.md`
- `rules/imagegen-execution.md`
- `visuals/visual-pack.md`

Then selectively load gameplay/art rules.

AUTO does not apply to an arbitrary custom schema unless the schema requests visual assets.

## Router D — External reference research

Load `rules/reference-image-policy.md` only when `ReferenceResearch=true` or external references were explicitly provided and must be interpreted.

`Visualize != ReferenceResearch`.

Do not automatically search the web to generate a concept image.

## Multiple overlays/layers

Review overlays are not mutually exclusive, and visual assets can coexist with any of them.

Examples:

- PVP + merge/build + normal default output -> Base + PVP + Hybrid + AUTO visual policy
- Evaluate-only PVE tower defense -> Base + PVE + visual eligibility only
- PVE tower defense with confirmed theme and final output -> Base + PVE + AUTO gameplay + AUTO art visual if budget permits
- custom three-field schema without visual field -> custom output only unless visuals explicitly requested
