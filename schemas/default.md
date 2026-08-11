# Default Game-Idea Collection Schema

This is the default Active Base Schema. Keep the 12 canonical field IDs and order stable unless a valid custom schema is active.

Read `schemas/field-labels.md` and render the visible labels in the user's language.

## Canonical fields

1. `contributor`
2. `reference_games`
3. `one_line_pitch`
4. `game_type`
5. `fun_points`
6. `core_mechanics`
7. `controls`
8. `win_loss`
9. `progression`
10. `art_theme`
11. `social`
12. `gameplay_preview`

All 12 fields are collection-required, but an explicitly justified `N/A` is considered a completed field for **Collection Completeness**.

## Formal collection table — Chinese example

| 字段 | 内容 |
|---|---|
| 创意提供者 | |
| 参考游戏 | |
| 游戏一句话概述 | |
| 游戏所属类型 | |
| 游戏乐趣点 | |
| 核心规则/机制 | |
| 操作方式 | |
| 胜负条件 | |
| 成长系统 | |
| 可市场化的主题（美术） | |
| 社交功能/愿景 | |
| 玩法预览 | |

## Formal collection table — English example

| Field | Content |
|---|---|
| Contributor | |
| Reference Games | |
| One-line Game Pitch | |
| Game Type | |
| Fun / Value Points | |
| Core Rules / Mechanics | |
| Controls | |
| Win / Loss / Session Objective | |
| Progression | |
| Art / Market Theme | |
| Social Features / Vision | |
| Gameplay Preview | |

## Field rules

### `contributor`

Extract only if explicitly provided. Otherwise `⚠ 待补充` or localized equivalent.

### `reference_games`

For every reference, state the referenced element. Do not imply the whole reference game is adopted.

### `one_line_pitch`

A lossless `DERIVED_SUMMARY` is allowed. Explain controlled action/object and main challenge/objective only when supported. Avoid using genre stacking as the entire pitch.

### `game_type`

Concise supported derived type tags are allowed.

### `fun_points`

List 2-5 concrete supported/safely derived experiences; explain why they are interesting rather than generic labels.

### `core_mechanics`

Explain active main rules/systems. Exclude rejected alternatives; visibly label unresolved exploration/conflict.

### `controls`

Describe actual player input. Automatic system behavior is not player control.

### `win_loss`

Use source-supported win/loss/end condition. If intentionally no traditional win state, use the supported player/session objective and note that no traditional victory condition applies. If unsupported, mark missing.

### `progression`

Separate in-session and meta progression when useful. If the concept explicitly requires no progression, an explicit N/A is valid.

### `art_theme`

Formal table uses source-supported or explicitly adopted themes only. Unadopted AI-proposed themes stay under `AI建议` / `AI Suggestions`.

When an art-theme visual exists, append a compact asset link using the full collection-unique ID, for example:

```text
视觉资产：IDEA-001-VIS-ART-001
Visual Asset: IDEA-001-VIS-ART-001
```

Keep the actual image outside the table in `## Visual Assets`.

### `social`

Capture source-supported intentions. Explicit single-player/no-social intent can be `N/A` rather than missing.

### `gameplay_preview`

Use only supported sequence:

`Start -> action -> feedback -> next decision -> ...`

The preview does not need a complete ending. Stop with a visible missing marker when the later result is unknown.

For normal default-schema collection/finalization tasks in Codex, v1.7 uses AUTO visual policy. When the hard gameplay gate passes and task/budget policy allows rendering, generate one gameplay-preview image and append the full VisualAssetId, for example:

```text
视觉资产：IDEA-001-VIS-GAMEPLAY-001
Visual Asset: IDEA-001-VIS-GAMEPLAY-001
```

Evaluation-only and comparison tasks normally report visual eligibility without invoking ImageGen unless the user explicitly requests visuals. Explicit `不要生成图片` / `do not generate images` disables visual generation.

## Optional appendices

May follow the table:

- Core Loop
- PVE/PVP/Hybrid overlays
- Collection Completeness
- Design Maturity
- Core Gameplay Potential
- Prototype Readiness
- AI suggestions
- `本版AI修改` / `AI Changes in This Revision`
- Visual Assets / Visual Pack

Appendices must not reorder the base fields.
