# Gameplay Quality Check

Use when `Evaluate = true` or `Compare = true`.

## A. Core loop test

Check source support for:

```text
Action
↓
Feedback
↓
Information
↓
Decision
↓
Result
↓
Next Action
```

Use `✅ clear / ⚠ partial / ❌ missing`. Explain broken or especially strong links only.

## B. Minimum core interaction test

Ask:

> If meta progression, monetization, rarity packaging, long-term stat growth, large numeric padding, and non-essential content are removed, does the **minimum interaction that defines this game** still create understandable decisions and feedback?

### Essential-mechanic exception

Do **not** remove objects/verbs that define the core interaction itself.

Keep, when essential:

- cards in a deckbuilder;
- units/drafting in an auto battler;
- spells in a spell-combination game;
- puzzle pieces in a puzzle game;
- weapons/aiming in a shooter;
- buildings in a building-placement strategy game.

The test strips scaffolding, not the game's identity.

Classify:

- `✅ 成立`
- `⚠ 偏弱`
- `❌ 不成立`
- `信息不足`

## C. Decision quality

Check whether decisions are understandable, materially different, linked to consequences, and not obviously dominated by one option. Do not claim balance certainty without testing.

## D. Feedback quality

Check source-described visual, spatial, state/resource, success/failure, audio, or timing feedback.

## E. Predictability vs uncertainty

Distinguish controlled uncertainty, learnable probability, and opaque randomness. Flag only when decisions appear weakly connected to outcomes.

## F. Visual/gameplay-preview potential

Assess whether the described mechanic naturally creates readable short-demo moments.

Use `高 / 中 / 低 / 信息不足` with concise evidence. This is not a market-performance claim.
