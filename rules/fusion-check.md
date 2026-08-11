# Gameplay Fusion / Coupling Check

Run when two or more gameplay systems are intended to coexist in one game experience.

## Fusion dimensions

Score each supported dimension:

- `1` = clear
- `0.5` = partial
- `0` = absent
- `N/A` = genuinely inapplicable

### 1. Data/state coupling

Does A produce resource/state/space conditions used by B, or vice versa?

### 2. Decision coupling

Do decisions in one system materially change available/optimal decisions in the other?

### 3. Feedback / return coupling

Do B's results feed back into future meaningful decisions in A (or A back into B)?

### 4. Goal coupling

Do the systems serve the same immediate run/match/session objective?

### 5. Temporal coupling

Do they interact often enough to feel like one experience rather than disconnected minigames?

## Information sufficiency

If fewer than 3 dimensions are supported by evidence, output `信息不足` rather than a numeric classification.

## Classification

### `双向融合 / Reciprocal Fusion`

Requires all:

1. applicable-dimension mean `>= 0.75`;
2. Decision coupling `>= 0.5`;
3. Goal coupling `>= 0.5`;
4. an evidence-supported return path where results in one system alter the other's next meaningful decision.

### `紧密单向耦合 / Integrated Coupling`

Use when reciprocal return is absent/not established but all are true:

1. applicable-dimension mean `>= 0.65`;
2. Data/state coupling `>= 0.5`;
3. Decision coupling `>= 0.5`;
4. Goal coupling `>= 0.5`;
5. Temporal coupling `>= 0.5`.

This recognizes strong A -> B integration without pretending B -> A exists.

### `弱耦合 / Weak Coupling`

Use when systems share some state/goal/decision influence but fail the tighter gates above; typically mean `0.35 - 0.64`, or a higher mean with a key coupling gate missing.

### `并列或串联 / Parallel or Serial`

Use when systems mainly run separately or exchange only a shallow reward/transition with little effect on each other's meaningful decisions; typically mean `< 0.35`.

## Important distinctions

Genre coexistence is not gameplay fusion.

Shallow serial example:

`Match-3 -> earn coins -> unrelated combat screen`

Integrated one-way example:

`Puzzle choices determine which combat actions/resources become available in the immediately following combat, both serving the same encounter goal.`

Reciprocal example:

`Pinball hits buildings -> buildings produce units -> frontline changes -> changed frontline alters the best pinball targets.`

Do not fabricate a return path to improve classification.
