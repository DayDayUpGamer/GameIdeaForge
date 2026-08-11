# Art / Theme Direction Image

The goal is to communicate a visual/theme direction, not to prove market demand.

## AUTO behavior

Generate one art/theme image automatically only when:

- the formal `art_theme` field contains a source-supported or explicitly adopted theme;
- the art/theme gate passes;
- task-intent and collection budget policy allow rendering.

For multi-idea AUTO collections, art/theme visuals are normally eligibility-only and are not generated in bulk.

Do not auto-generate an unadopted AI-proposed theme during plain normalization.

## Explicit visual exploration

If the user asks the AI to **invent** multiple art directions, enable `Suggest + Visualize`, keep `Adopt=false`, and build a separate `ArtDirectionSpec` for each direction.

The directions must differ in more than palette. Vary meaningful dimensions such as:

- theme framing;
- silhouette/shape language;
- material treatment;
- battlefield/readability treatment;
- realism/stylization level;
- emotional tone;
- UI visual language when relevant.

Default maximum: 3 directions, subject to shared ImageGen budgets.

## ArtDirectionSpec

```text
DirectionName
Purpose
ThemeKeywords
VisualThesis
ShapeLanguage
MaterialLanguage
ColorMood
RenderingStyle
GameplayReadabilityGoal
PresentationAdvantage
Risk
Avoid
SourceRefs
DesignBasis
VisualStylingBasis
```

## Status

Use `rules/visual-status.md`.

A theme may have:

```text
Design Basis: Confirmed Design
Visual Styling Basis: Exploratory Visual Styling
```

when the high-level theme is confirmed but detailed styling is being explored.

## Field linkage

Assign:

```text
<IdeaId>-VIS-ART-###
```

For the default schema, link from the localized `art_theme` field, for example:

```text
视觉资产：IDEA-001-VIS-ART-001
Visual Asset: IDEA-001-VIS-ART-001
```

The actual image record belongs in `## Visual Assets`, not inside the table cell.

## Validation

After generation, validate the requested direction, gameplay readability when relevant, materially distinct styling, and absence of protected copied UI/characters/logos. Record `Validation Status`.

## Market boundary

Do not describe a visual direction as commercially validated without actual market research. Image generation alone can support presentation review, not demand proof.
