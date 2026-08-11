# Markdown Package Renderer

Render `game-idea.md` as the canonical human-readable delivery.

## Requirements

- follow the user's language and active field labels;
- preserve Active Base Schema field order;
- keep independent IdeaIds separated;
- use relative package-local visual paths only;
- embed only metadata assets with `validation_status=PASS` and `delivery_status=PACKAGED`;
- keep the document readable when no visual is available;
- never include private reasoning or diagnostic internals in COMPACT delivery.

## Canonical visual syntax

Formal delivery supports one generated image syntax:

```markdown
![玩法示意图](visuals/IDEA-001-VIS-GAMEPLAY-001_gameplay-preview_v001.png)
```

Do not use HTML images, reference-style images, titles, external URLs, absolute paths, spaces in image paths, or `..` traversal.

This deliberately narrow contract makes Package validation deterministic.

All formal image links use relative asset paths under `visuals/`.
