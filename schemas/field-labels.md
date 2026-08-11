# Default Schema Field Labels

The default schema has stable **canonical field IDs**. Render labels in the user's language while preserving field semantics and order.

## Canonical order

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

## Chinese labels

| Canonical ID | 中文标签 |
|---|---|
| contributor | 创意提供者 |
| reference_games | 参考游戏 |
| one_line_pitch | 游戏一句话概述 |
| game_type | 游戏所属类型 |
| fun_points | 游戏乐趣点 |
| core_mechanics | 核心规则/机制 |
| controls | 操作方式 |
| win_loss | 胜负条件 |
| progression | 成长系统 |
| art_theme | 可市场化的主题（美术） |
| social | 社交功能/愿景 |
| gameplay_preview | 玩法预览 |

## English labels

| Canonical ID | English label |
|---|---|
| contributor | Contributor |
| reference_games | Reference Games |
| one_line_pitch | One-line Game Pitch |
| game_type | Game Type |
| fun_points | Fun / Value Points |
| core_mechanics | Core Rules / Mechanics |
| controls | Controls |
| win_loss | Win / Loss / Session Objective |
| progression | Progression |
| art_theme | Art / Market Theme |
| social | Social Features / Vision |
| gameplay_preview | Gameplay Preview |

## Locale rule

- Chinese user -> Chinese labels by default.
- English user -> English labels by default.
- Other language -> translate labels consistently while preserving the canonical IDs internally.
- Do not reorder or change field meaning merely because labels are localized.
