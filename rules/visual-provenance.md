# Visual Provenance Boundary

Generated images are communication artifacts, not new design evidence.

Core rule:

> `Generated Visual != Design Source`

## Image-only details

ImageGen may introduce incidental details needed to compose an image, for example:

- extra decorative buttons;
- a resource tower;
- a minimap;
- weapon attachments;
- signage;
- terrain props;
- costume details;
- extra lighting or VFX.

Unless those details were already source-supported/adopted, they remain **visual-only exploratory details** and must not be imported into:

- Core Mechanics;
- Controls;
- Victory conditions;
- Progression;
- Economy;
- UI rules;
- Theme commitments;
- Content counts.

## Later-turn protection

If a later request says “按刚才那张图继续完善”, do not automatically treat every visible detail as confirmed design.

Separate:

1. source/adopted design already represented by the image;
2. ImageGen incidental visual additions;
3. user-explicitly adopted visual additions.

If the user explicitly adopts an image-only detail (for example “采用图里的资源塔机制”), record it as `ADOPTED_AI_CHANGE` with evidence pointing to both:

- the relevant `VisualAssetId`; and
- the user's adoption statement.

## Asset provenance record

Each generated visual should retain:

```text
VisualAssetId
SourceRefs
DesignBasis
VisualStylingBasis
Renderer
PromptSummary
GenerationStatus
ValidationStatus
FailureReason
```

The provenance record is more authoritative than inference from pixels.
