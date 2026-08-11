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

Enable when the user asks to improve, optimize, 完善, propose fixes, brainstorm alternatives, or **invent/explore new visual directions**.

`Suggest` normally implies `Evaluate` unless the user explicitly requests brainstorming only.

New design changes remain `AI_SUGGESTION` unless `Adopt` is authorized.

A coherent AI gameplay suggestion can be visualized as `Exploratory AI Design` without adoption when the visualization hard gate passes.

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
- `把这些建议画出来`
- `生成这个方案的示意图`
- `给3个新的美术方向并生成图片`

Visualizing or exploring an AI suggestion does **not** adopt it.

When `Adopt = true`, follow `rules/adoption.md`.

## Finalize

Enable when the user asks for a final/submission-ready/clean version or asks to remove discussion history.

Finalize is presentation cleanup. It does not itself authorize adopting AI proposals.

## Compare

Enable when two or more distinct ideas are compared. Normalize/segment each idea before comparison.

Compare is analytical by default: do not AUTO-render images merely to compare concepts unless the user explicitly asks for visual comparison/Pitch Pack.

## Visualize

Enable when the user explicitly asks to generate/draw/visualize gameplay or art/theme images, add images to the idea document, or make a Pitch Pack.

`Visualize` means **render a visual**. It does not by itself mean “invent a new design direction.”

- `把现有美术方向画出来` -> Visualize; Suggest = false.
- `给3个不同美术方向并分别生成` -> Suggest + Visualize; Adopt = false.

Normal default-schema collection/finalization tasks use `VisualMode = AUTO` according to `rules/auto-visual-policy.md`.

Evaluate-only and Compare requests use AUTO **eligibility evaluation only** unless images are explicitly requested.

## ReferenceResearch

Enable only when the user explicitly asks to:

- search/find web visual references;
- research similar products/art styles;
- build a reference moodboard from external sources;
- use market/reference research before visual generation.

`ReferenceResearch` is independent from `Visualize`. Never browse for reference images merely because an image will be generated.

## PitchPack

Enable when the user asks for a visual pitch, concept pitch pack, review deck-like summary, 图文提案, or compact presentation-ready package.

`PitchPack` implies:

- Normalize;
- Visualize;
- concise presentation formatting.

It normally implies `Evaluate` for internal review/立项/评审, but not for presentation-only requests.

`PitchPack` does not automatically imply `Suggest`, `Adopt`, or `ReferenceResearch`.

## Common combinations

- `整理这个创意` -> Normalize + VisualMode=AUTO
- `检查这个创意` -> Normalize + Evaluate + VisualMode=AUTO eligibility-only; no `$imagegen` unless explicitly requested
- `比较这三个创意` -> Normalize each + Evaluate + Compare + VisualMode=AUTO eligibility-only
- `检查并优化` -> Normalize + Evaluate + Suggest + VisualMode=AUTO; coherent AI suggestions may render exploratory gameplay visuals
- `检查、优化后输出终稿` -> Normalize + Evaluate + Suggest + Adopt + Finalize + VisualMode=AUTO
- `只给优化建议，不要改原方案` -> Normalize + Evaluate + Suggest; Adopt=false
- `把刚才建议整合进去并输出终稿` -> Normalize + Adopt + Finalize
- `给玩法预览生成一张示意图` -> Normalize + Visualize + VisualMode=EXPLICIT
- `把已经确定的美术方向画出来` -> Normalize + Visualize; Suggest=false
- `给3个不同美术方向并生成` -> Normalize + Evaluate + Suggest + Visualize; Adopt=false
- `从网上找参考图，再生成原创主题图` -> Normalize + ReferenceResearch + Visualize
- `做成可评审的图文提案` -> Normalize + Evaluate + Visualize + PitchPack
- `优化后做成图文终稿` -> Normalize + Evaluate + Suggest + Adopt + Finalize + Visualize + PitchPack

## Slash aliases

- `/idea-format` -> Normalize
- `/idea-check` -> Normalize + Evaluate
- `/idea-improve` -> Normalize + Evaluate + Suggest
- `/idea-final` -> Normalize + Finalize
- `/idea-compare` -> Normalize + Evaluate + Compare
- `/idea-visualize` -> Normalize + Visualize
- `/idea-pitch-pack` -> Normalize + Visualize + PitchPack
- `/idea-reference-research` -> Normalize + ReferenceResearch

Additional wording can add operations.

## Negative constraints

Explicit negative instructions override implied/default operations:

- `不要优化` -> Suggest=false; Adopt=false
- `不要改原方案` -> Adopt=false
- `不要生成图片` -> VisualMode=OFF; Visualize=false; do not invoke `$imagegen`
- `不要联网找图` -> ReferenceResearch=false
- `只整理，不出图` -> Normalize only; VisualMode=OFF
- `只整理` -> Evaluate/Suggest/Adopt/PitchPack=false; visual behavior follows Auto Visual Policy unless the user also says no images
