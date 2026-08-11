# Intermediate Idea Model

Normalize internally before rendering. Do not expose as JSON unless requested.

## Collection model

```text
IdeaCollection
├── CollectionContext
├── RunId
└── Ideas[]
    ├── IdeaId
    ├── IdeaName
    ├── Sources[]
    ├── SourceStatus
    ├── Contributor
    ├── References[]
    ├── OneLinePitch
    ├── TypeTags[]
    ├── FunPoints[]
    ├── PlayerActions[]
    ├── CoreMechanics[]
    ├── Feedback[]
    ├── InformationSignals[]
    ├── Decisions[]
    ├── Results[]
    ├── CoreLoop[]
    ├── GoalOrEndCondition
    ├── Progression
    │   ├── InRun
    │   └── Meta
    ├── Theme
    ├── Social
    ├── GameplayPreview
    ├── PVPData
    ├── PVEData
    ├── FusionData
    ├── VisualIntent
    │   ├── VisualMode: AUTO | EXPLICIT | OFF
    │   ├── NeedGameplayPreviewImage
    │   ├── NeedArtThemeImage
    │   ├── NeedPitchPack
    │   └── NeedReferenceResearch
    ├── GameplayViewSpec
    ├── ArtDirectionSpecs[]
    ├── VisualAssets[]
    ├── ScoringSnapshot (pre-visual, when evaluation is active)
    ├── Risks[]
    ├── Explorations[]
    ├── Conflicts[]
    ├── MissingFields[]
    ├── AdoptedChanges[]
    └── EvidenceRefs[]
```

`RunId` is task-local and prevents output collisions. Prefer a timestamp/unique suffix supplied by the runtime; if unavailable, choose a collision-safe local identifier.

## Claim record

For important claims, conceptually track:

```text
value: <normalized claim>
status: SOURCE_FACT | RESOLVED_DECISION | DERIVED_SUMMARY | EXPLORATION | CONFLICT | MISSING | AI_SUGGESTION | ADOPTED_AI_CHANGE
evidence: <source/section/version reference if available>
```

## Visual asset record

Follow `rules/visual-status.md` and `rules/visual-provenance.md`.

```text
VisualAssetId: <IdeaId>-VIS-GAMEPLAY-001 | <IdeaId>-VIS-ART-001 | ...
kind: GAMEPLAY_PREVIEW | ART_THEME | EXTERNAL_REFERENCE
generation_status: GENERATED_BY_IMAGEGEN | PROMPT_READY | INSUFFICIENT_INFORMATION | ELIGIBLE_NOT_GENERATED | REFERENCE_ONLY
design_basis: CONFIRMED | ADOPTED_AI_CHANGE | MIXED | EXPLORATORY_AI
visual_styling_basis: CONFIRMED | EXPLORATORY_AI
validation_status: PASS | NEEDS_REVISION | NOT_VALIDATED | NOT_APPLICABLE
reference_status: NONE | USER_PROVIDED_REFERENCE | EXTERNAL_REFERENCE_ONLY | REUSE_RIGHTS_VERIFIED
failure_reason: IMAGEGEN_UNAVAILABLE | IMAGEGEN_FAILED | BUDGET_EXHAUSTED | GATE_FAILED | USER_DISABLED | NONE
source_refs: [...]
renderer: IMAGEGEN | EXTERNAL_REFERENCE | NONE
prompt_or_query: ...
output_ref: <returned asset or collision-safe workspace path>
remaining_visual_issues: [...]
scoring_snapshot_ref: <pre-visual normalized design snapshot when evaluation is active>
```

Generated pixels are not a new claim source unless the user explicitly adopts a visual-only detail.

## Normalization rules

### Idea identity

Use `rules/idea-segmentation.md`. Never use Hybrid as a shortcut for multiple unrelated concepts.

### References

Store the reference source/game plus the exact referenced element. Never assume the whole design is adopted.

### OneLinePitch

A concise `DERIVED_SUMMARY` may compress supported mechanics but may not add goals, audience, session length, rules, or systems.

### PlayerActions

Only directly controlled actions belong here. Automatic behavior is system behavior.

### Feedback / InformationSignals

Feedback is an observable consequence; information signals are feedback/state that can inform a later decision.

### Decisions

A meaningful decision needs materially different choices, targets, timing, tradeoffs, or information-based responses.

### GameplayPreview

May remain partial. Never invent an ending just to complete the sequence.

### Visual specs

Visual specs may include constrained composition assumptions required for rendering, but these assumptions must be labeled as visual styling/exploration and may not silently become active game rules.

### EvidenceRefs

Use especially for long, multi-file, or revision-heavy sources. Evidence references may point to source document/section/version and, for explicitly adopted image-only details, to a `VisualAssetId` plus the user's adoption statement.
