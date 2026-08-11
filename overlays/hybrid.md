# Hybrid Gameplay Review Overlay

Use when two or more gameplay systems are intended to coexist within the same game/session/progression experience.

The purpose is to **measure coupling**, not assume fusion.

## 融合/耦合专项检查

### 玩法A

State the first system and its meaningful player decisions.

### 玩法B

State the second system and its meaningful player decisions.

For more than two systems, analyze the central pairwise or shared-state relationships rather than forcing everything into A/B.

### Coupling Graph

Use the shortest evidence-supported chain:

```text
玩法A操作/决策
↓
产生资源/状态/空间变化
↓
是否改变玩法B的有效决策？
↓
玩法B产生结果
↓
是否回流改变玩法A的下一次决策？
```

Do not fabricate a return path.

### 耦合判定

Use `rules/fusion-check.md`:

- 双向融合 / Reciprocal Fusion
- 紧密单向耦合 / Integrated Coupling
- 弱耦合 / Weak Coupling
- 并列或串联 / Parallel or Serial
- 信息不足

State the strongest supported coupling and the missing gate preventing a higher classification when useful.
