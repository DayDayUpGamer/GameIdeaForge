# Default Game-Idea Collection Schema

This is the default Active Base Schema. Keep the 12 canonical field IDs and order stable unless a valid custom schema is active.

Read `schemas/field-labels.md` and render visible labels in the user's language.

Read `rules/core.md` before deciding whether an unspecified field should be authored, treated as a major `DESIGN_FORK`, scoped as N/A, marked for research, or left as `⚠ 待补充`.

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

## Proposal-status block

When `Author=true` and AI-authored design fills meaningful parts of the table, prefer one compact block before the table rather than repeating `[AI建议]` in every row:

```text
设计状态：AI Design Proposal
用户已确认约束：<source-supported constraints>
AI完成设计范围：<AI-authored design scope>
AI推荐待确认分叉：<major DESIGN_FORK working defaults, if any>
尚未验证：<research-required claims, if any>
```

This block is provenance, not a warning that every row is low-confidence. Internally authored rows remain `AI_AUTHORED_PROPOSAL` until explicit confirmation. Confirmed authored proposal content becomes `CONFIRMED_AI_PROPOSAL`; later AI modifications use `ADOPTED_AI_CHANGE`.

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

Default gap type: `USER_INPUT_REQUIRED`.

Extract only if explicitly provided. Otherwise `⚠ 待补充` or localized equivalent. Never infer contributor from account/file ownership.

### `reference_games`

For every source-provided reference, state the referenced element. Do not imply the whole reference game is adopted.

When `Author=true`, the assistant may add **recommended references** if they materially clarify the proposal, but label them as recommended references rather than pretending the user supplied them.

### `one_line_pitch`

Default gap type: `DESIGNABLE_GAP`.

A lossless `DERIVED_SUMMARY` is allowed. When Author is active, write a concrete proposal-level pitch from supplied constraints. Avoid using genre stacking as the entire pitch.

### `game_type`

Default gap type: safe `DERIVED_SUMMARY` or `DESIGNABLE_GAP`.

Use concise type tags that match the actual designed interaction.

### `fun_points`

Default gap type: `DESIGNABLE_GAP`.

List 2-5 concrete experiences; explain why they are interesting rather than using generic labels such as `爽` / `策略性强`.

### `core_mechanics`

Default gap type: `DESIGNABLE_GAP`.

Explain active main rules/systems. Exclude rejected alternatives; visibly label unresolved source conflicts. In Author mode, complete enough mechanics to make the intended core loop testable.

### `controls`

Default gap type: `DESIGNABLE_GAP`.

Describe actual player input. Automatic system behavior is not player control. In Author mode, propose a platform-appropriate control model rather than leaving a generic missing marker.

### `win_loss`

Default gap type: `DESIGNABLE_GAP`, or `OPTIONAL_OR_NA` when a traditional victory state is inappropriate.

- Normalize-only: use source-supported win/loss/session objective; otherwise leave unresolved.
- Author: propose a clear MVP victory/session objective consistent with the concept.
- If the experience intentionally has no traditional win state, state the player/session/test objective and use an explicit N/A for traditional victory.

### `progression`

Default gap type: `DESIGNABLE_GAP` or `OPTIONAL_OR_NA`.

Separate in-session and meta progression when useful.

When Author is active, do **not** write `局外成长 ⚠ 待补充` merely because the source did not specify it. Choose a scoped design such as:

- a concrete MVP meta-progression structure; or
- `MVP 不加入复杂局外养成` when progression would distract from validating the core loop.

If the concept explicitly requires no progression, an explicit N/A is valid.

### `art_theme`

Default gap type: `DESIGNABLE_GAP`.

When Author is active, propose a concrete art/theme direction that serves gameplay readability and the requested product/platform context.

Do **not** mix market validation with art design. If no market research has been run, keep the art proposal complete and separately note:

```text
市场验证状态：⚠ 尚未进行外部市场验证
```

That research state is `RESEARCH_REQUIRED`, not a reason to mark the art direction `⚠ 待补充`.

When an art-theme visual exists, append a compact asset link using the full collection-unique ID, for example:

```text
视觉资产：IDEA-001-VIS-ART-001
Visual Asset: IDEA-001-VIS-ART-001
```

Keep the actual image outside the table in `## Visual Assets`.

### `social`

Default gap type: `DESIGNABLE_GAP` or `OPTIONAL_OR_NA`.

Do not default to `⚠ 待补充` for a scoped single-player MVP. A complete answer can be:

```text
MVP：不包含实时社交/PVP，优先验证核心玩法。
长期愿景：可扩展异步排行榜、好友挑战；公会/实时多人不进入首版范围。
```

Use N/A when social genuinely does not belong to the current product scope.

### `gameplay_preview`

Default gap type: `DESIGNABLE_GAP` once core mechanics, controls, and feedback are coherently specified.

Use sequence:

`Start -> action -> feedback -> next decision -> ...`

Normalize-only preview does not need a complete ending and must not invent unsupported later rules.

Author mode may complete a coherent preview from the AI-authored proposal. This does not make it user-confirmed.

For normal default-schema collection/finalization tasks in Codex, the current version uses AUTO visual policy. When the hard gameplay gate passes and task/budget policy allows rendering, generate one gameplay-preview image and append the full VisualAssetId, for example:

```text
视觉资产：IDEA-001-VIS-GAMEPLAY-001
Visual Asset: IDEA-001-VIS-GAMEPLAY-001
```

Evaluation-only and comparison tasks normally report visual eligibility without invoking ImageGen unless the user explicitly requests visuals. Explicit `不要生成图片` / `do not generate images` disables visual generation.

## Major fork presentation

When a `DESIGN_FORK` materially affects the proposal, keep the formal table coherent using the recommended working default, but surface the fork compactly before/after the table, for example:

```text
AI推荐待确认：主模式采用单机PVE，以降低MVP复杂度。
备选：1V1 PVP。
状态：工作默认方案，尚未由用户确认。
```

Do not replace a major fork with generic `⚠ 待补充`, and do not present the working default as source-confirmed.

## Optional appendices

May follow the table:

- Core Loop
- PVE/PVP/Hybrid overlays
- Collection Completeness
- Design Maturity
- Core Gameplay Potential
- Prototype Readiness
- AI suggestions / alternatives
- `本版AI修改` / `AI Changes in This Revision`
- Research / Validation Status
- Visual Assets / Visual Pack

Appendices must not reorder the base fields.
