# Default Game-Idea Collection Schema

This is the default Active Base Schema. Keep field order stable unless a valid custom schema is active.

## Formal collection table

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

All 12 fields are collection-required, but an explicitly justified `N/A` is considered a completed field for **Collection Completeness**.

## Field rules

### 创意提供者

Extract only if explicitly provided. Otherwise `⚠ 待补充`.

### 参考游戏

For every reference, state the referenced element. Do not imply the whole reference game is adopted.

### 游戏一句话概述

A lossless `DERIVED_SUMMARY` is allowed. Explain controlled action/object and main challenge/objective only when supported. Avoid using genre stacking as the entire pitch.

### 游戏所属类型

Concise supported derived type tags are allowed.

### 游戏乐趣点

List 2-5 concrete supported/safely derived experiences; explain why they are interesting rather than generic labels.

### 核心规则/机制

Explain active main rules/systems. Exclude rejected alternatives; visibly label unresolved exploration/conflict.

### 操作方式

Describe actual player input. Automatic system behavior is not player control.

### 胜负条件

Use source-supported win/loss/end condition. If intentionally no traditional win state, use the supported player/session objective and note that no traditional victory condition applies. If unsupported, `⚠ 待补充`.

### 成长系统

Separate in-session and meta progression when useful. If the concept explicitly requires no progression, `N/A — 当前设计无成长系统` is valid.

### 可市场化的主题（美术）

Formal table uses source-supported or explicitly adopted themes only. Unadopted AI-proposed themes stay under `AI建议`.

### 社交功能/愿景

Capture source-supported intentions. Explicit single-player/no-social intent can be `N/A` rather than missing.

### 玩法预览

Use only supported sequence:

`Start -> action -> feedback -> next decision -> ...`

The preview does not need a complete ending. Stop with `⚠ 后续规则/结果待补充` when unknown.

## Optional appendices

May follow the table:

- Core Loop
- PVE/PVP/Hybrid overlays
- Collection Completeness
- Design Maturity
- Core Gameplay Potential
- Prototype Readiness
- AI suggestions
- `本版AI修改`

Appendices must not reorder the base fields.
