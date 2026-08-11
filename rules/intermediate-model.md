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
    ├── ProposalStatus
    │   ├── State: SOURCE_CONFIRMED | AI_DESIGN_PROPOSAL | CONFIRMED_AI_PROPOSAL | MIXED
    │   ├── ConfirmedConstraints[]
    │   ├── AIAuthoredScope[]
    │   ├── ProvisionalForks[]
    │   └── UnverifiedResearchClaims[]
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
    ├── GapRecords[]
    │   ├── FieldId
    │   ├── GapType
    │   ├── ResolutionStatus
    │   └── ResolutionValue
    ├── ResearchStatus[]
    ├── VisualIntent
    │   ├── VisualMode: AUTO | EXPLICIT | OFF
    │   ├── NeedGameplayPreviewImage
    │   ├── NeedArtThemeImage
    │   ├── NeedPitchPack
    │   └── NeedReferenceResearch
    ├── GameplayViewSpec
    ├── ArtDirectionSpecs[]
    ├── VisualAssets[]
    ├── DeliveryIntent
    │   ├── Export: true | false
    │   ├── Package: true | false
    │   ├── ExportFormat: MARKDOWN_PACKAGE | DOCX | MARKDOWN_AND_DOCX
    │   ├── OutputProfile: COMPACT | REVIEW | DIAGNOSTIC
    │   └── OutputRoot
    ├── DeliveryArtifacts[]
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
status: SOURCE_FACT | RESOLVED_DECISION | DERIVED_SUMMARY | EXPLORATION | CONFLICT | MISSING | AI_AUTHORED_PROPOSAL | CONFIRMED_AI_PROPOSAL | AI_SUGGESTION | ADOPTED_AI_CHANGE
evidence: <source/section/version reference if available>
```

`AI_AUTHORED_PROPOSAL` is allowed when `Author=true` and content resolves delegated design responsibility. `CONFIRMED_AI_PROPOSAL` requires explicit user confirmation. Neither state is a source fact; confirmation records approval of authored design, not source origin.

## Gap record

Follow `rules/core.md`.

```text
FieldId: progression | art_theme | social | ...
GapType: USER_INPUT_REQUIRED | DESIGNABLE_GAP | DESIGN_FORK | OPTIONAL_OR_NA | RESEARCH_REQUIRED
ResolutionStatus: UNRESOLVED | AUTHORED | PROVISIONAL_FORK_DECISION | SUGGESTED | NOT_APPLICABLE | RESEARCH_PENDING | CONFIRMED | ADOPTED
ResolutionValue: ...
```

A `RESEARCH_REQUIRED` record may coexist with a completed design field. Example: an art direction can be fully authored while `market_validation` remains `RESEARCH_PENDING`.

## Fork record

For each major unresolved design fork:

```text
FieldOrDecision: primary_mode | combat_time_model | orientation | ...
GapType: DESIGN_FORK
RecommendedWorkingDefault: ...
Alternatives: [...]
Status: PROVISIONAL_FORK_DECISION | CONFIRMED
Rationale: ...
EvidenceRefs: [...]
```

A provisional working default may drive downstream proposal coherence, but it is not user-confirmed until explicitly confirmed.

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

A concise `DERIVED_SUMMARY` may compress supported mechanics but may not add goals, audience, session length, rules, or systems. When Author is active, proposal-level additions are `AI_AUTHORED_PROPOSAL`, not `DERIVED_SUMMARY`.

### PlayerActions

Only directly controlled actions belong here. Automatic behavior is system behavior.

### Feedback / InformationSignals

Feedback is an observable consequence; information signals are feedback/state that can inform a later decision.

### Decisions

A meaningful decision needs materially different choices, targets, timing, tradeoffs, or information-based responses.

### GameplayPreview

May remain partial in Normalize-only mode. In Author mode it may be completed from the coherent AI-authored mechanics/controls/feedback. Never pretend the authored preview was source-confirmed.

### Gap resolution

Every unsupported default-schema field should be classified before rendering. Do not convert all missing data directly to `⚠ 待补充`.

### Visual specs

Visual specs may include constrained composition assumptions required for rendering, but these assumptions must be labeled as visual styling/exploration and may not silently become active game rules.

An `AI_AUTHORED_PROPOSAL` can provide the gameplay basis for an exploratory visual when the hard visualization gate passes. `CONFIRMED_AI_PROPOSAL` may use confirmed design basis for the confirmed gameplay structure while styling can remain exploratory.

### EvidenceRefs

Use especially for long, multi-file, or revision-heavy sources. Evidence references may point to source document/section/version and, for explicitly adopted image-only details, to a `VisualAssetId` plus the user's adoption statement.


## Delivery artifact record

When Export is active, conceptually track:

```text
kind: MARKDOWN | DOCX | METADATA | README | ZIP
path: <workspace-relative or returned artifact path>
status: READY | FAILED | NOT_REQUESTED | NOT_VERIFIED
qa_status: PASS | FAIL | N/A
source_snapshot: finalized normalized IdeaCollection
```

Delivery artifacts never become new design evidence. Exporting cannot resolve a fork, adopt a suggestion, or change a design score.
