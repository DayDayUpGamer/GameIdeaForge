# Idea Collection and Segmentation

Normalize input as an `IdeaCollection`, not automatically as one idea.

## Collection model

```text
IdeaCollection
├── CollectionContext
└── Ideas[]
    ├── IdeaId
    ├── IdeaName
    └── Idea
```

## IdeaId

Assign a transient stable identifier in current output order:

- `IDEA-001`
- `IDEA-002`
- ...

Use it for comparison, conflict resolution, and references. It is not a permanent database ID unless the user chooses to persist it.

## IdeaName

Use the source-provided name when available.

If no name exists, keep `IdeaName = ⚠ 待补充`; do not invent an official creative title merely to make the table look complete. `IdeaId` provides the stable handle.

## Split into separate ideas when

One or more of these strongly indicate independent concepts:

- independent player goals/session objectives;
- independent Core Loops that can stand alone;
- separate reference-game combinations describing different products;
- mutually exclusive concept directions presented as Idea A / Idea B / alternatives;
- separate victory/challenge structures with no intended shared state;
- one concept can be removed without changing the other concept's loop.

When uncertain, prefer separate ideas over falsely declaring a Hybrid if they do not clearly share a game/session objective.

## Keep as one hybrid idea when

- the source intends the systems to coexist in the same product/session/progression structure; and
- the systems contribute to one overall play experience, even if coupling is weak or not yet proven.

Hybrid classification is performed later by `rules/fusion-check.md`.

## Do not split revisions as new ideas

Old, rejected, deprecated, or superseded versions of the same design decision remain revision history of one idea unless the source explicitly preserves them as separate candidate concepts.

## Collection output

For multiple ideas:

1. normalize each idea separately using the Active Base Schema;
2. keep the same evaluation standard across ideas;
3. use `IdeaId`/source names in comparisons;
4. do not merge missing fields or evidence across ideas.
