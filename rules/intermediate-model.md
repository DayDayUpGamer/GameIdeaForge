# Intermediate Idea Model

Normalize internally before rendering. Do not expose as JSON unless requested.

## Collection model

```text
IdeaCollection
├── CollectionContext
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
    ├── Risks[]
    ├── Explorations[]
    ├── Conflicts[]
    ├── MissingFields[]
    ├── AdoptedChanges[]
    └── EvidenceRefs[]
```

## Claim record

For important claims, conceptually track:

```text
value: <normalized claim>
status: SOURCE_FACT | RESOLVED_DECISION | DERIVED_SUMMARY | EXPLORATION | CONFLICT | MISSING | AI_SUGGESTION | ADOPTED_AI_CHANGE
evidence: <source/section/version reference if available>
```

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

A meaningful decision needs materially different choices, targets, timing, tradeoffs, or strategies.

### CoreLoop

Build only supported links. Partial loops are acceptable.

### GoalOrEndCondition

May be win/loss, session objective, sandbox goal, narrative objective, score target, survival objective, or prototype test objective.

### GameplayPreview

Use only supported actions/consequences. Stop at `⚠ 待补充` when escalation/outcome is unknown.

### MissingFields

Genre convention is not evidence. Missing means the active schema/review needs information the source does not support.

### AdoptedChanges

Populate only when `Adopt = true`. Each adopted change should identify the change and its purpose sufficiently for the final `本版AI修改` note.
