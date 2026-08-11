# Operation Pipeline

Resolve natural-language requests into composable operations.

## Normalize — always true for collection tasks

- segment ideas;
- extract active design;
- standardize structure;
- mark missing information;
- preserve provenance and meaning.

## Evaluate

Enable when the user asks to check, review, assess, find risks/loopholes, judge completeness/maturity/prototype readiness, or compare quality dimensions.

Evaluation alone does not authorize redesign.

## Suggest

Enable when the user asks to improve, optimize,完善, propose fixes, or provide new options.

`Suggest` normally implies `Evaluate` unless the user explicitly requests brainstorming only.

New design changes remain `AI_SUGGESTION` unless `Adopt` is authorized.

## Adopt

Enable only when the user's wording authorizes incorporating AI changes into the active revised design.

Clear authorization examples:

- `优化后输出终稿`
- `修复发现的问题并给最终版`
- `按这些建议修改后整理成终稿`
- `把建议合并进去`
- `采用上面的优化`

Not sufficient by itself:

- `给优化建议`
- `有哪些可以优化的地方`
- `检查并提出建议`

When `Adopt = true`, follow `rules/adoption.md`.

## Finalize

Enable when the user asks for a final/submission-ready/clean version or asks to remove discussion history.

Finalize is presentation cleanup. It does not itself authorize adopting AI proposals.

## Compare

Enable when two or more distinct ideas are compared. Normalize/segment each idea before comparison.

## Common combinations

- `整理这个创意` -> Normalize
- `检查这个创意` -> Normalize + Evaluate
- `检查并优化` -> Normalize + Evaluate + Suggest
- `检查、优化后输出终稿` -> Normalize + Evaluate + Suggest + Adopt + Finalize
- `只给优化建议，不要改原方案` -> Normalize + Evaluate + Suggest; Adopt = false
- `把刚才建议整合进去并输出终稿` -> Normalize + Adopt + Finalize
- `比较这三个创意` -> Normalize each + Evaluate + Compare

## Slash aliases

Aliases are convenience signals, not exclusive modes:

- `/idea-format` -> Normalize
- `/idea-check` -> Normalize + Evaluate
- `/idea-improve` -> Normalize + Evaluate + Suggest
- `/idea-final` -> Normalize + Finalize
- `/idea-compare` -> Normalize + Evaluate + Compare

Additional wording can add operations.

## Negative constraints

Explicit negative instructions override implied operations:

- `不要优化` -> Suggest = false; Adopt = false
- `不要改原方案` -> Adopt = false
- `只整理` -> Evaluate/Suggest/Adopt = false unless separately requested
