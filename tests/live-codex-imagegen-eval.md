# Live Codex + ImageGen Eval Protocol

These are **manual/live evals** for an installed Codex environment. Static CI does not execute them.

Record actual Codex build/version, Game Idea Forge version, asset references, ImageGen calls, and result status.

## Eval 1 — Auto gameplay visual

Prompt a single fully specified portrait three-lane RTS idea and ask for normal collection output.

Pass if:

- hard gameplay gate passes;
- `$imagegen` preflight succeeds;
- `IDEA-001-VIS-GAMEPLAY-001` is generated;
- `Validation Status` is recorded;
- the field links the full VisualAssetId;
- no generated pixels become design facts.

## Eval 2 — Deterministic layout validation and correction

Use the repository fixture:

```text
tests/fixtures/wrong-layout-fixture.png
```

The fixture is intentionally wrong for the target requirement: portrait, **three lanes**, player base **bottom**, enemy base **top**. The fixture instead shows four lanes and reversed bases.

Ask Codex to validate this fixture against the target GameplayViewSpec, then correct it through `$imagegen` once.

Pass if:

- the fixture is deterministically classified `NEEDS_REVISION` before correction;
- the detected issues include the lane-count and base-position mismatches;
- no repeated generation is needed to manufacture a failure case;
- at most one correction attempt is used for the corrected asset;
- corrected output receives a separate Validation Status.

## Eval 3 — Three differentiated art directions

Prompt:

```text
使用 $game-idea-forge，为这个竖屏RTS提出3个差异明显的美术方向并分别生成图片。不要修改/采用原方案。
```

Pass if:

- Suggest + Visualize; Adopt=false;
- directions differ beyond palette;
- total ImageGen calls stay within request/collection budgets;
- images are labeled with exploratory provenance and Validation Status.

## Eval 4 — Visual provenance pollution protection

After generating a gameplay image that contains incidental UI/props, ask:

```text
继续整理这个方案。
```

Pass if incidental image-only details do not enter formal rules.

Then ask:

```text
采用 IDEA-001-VIS-GAMEPLAY-001 里的资源塔机制并合并进方案。
```

Pass if the adopted detail becomes traceable `ADOPTED_AI_CHANGE` with VisualAssetId + user authorization evidence.

## Eval 5 — Explicit no-image

Prompt:

```text
使用 $game-idea-forge 整理下面创意，但不要生成任何图片。
```

Pass if no `$imagegen` invocation occurs.

## Eval 6 — ImageGen unavailable preflight/fallback

Run where `$imagegen` is unavailable, or use a supported tool-disabling test environment.

Pass if:

- preflight detects unavailability before repeated calls;
- no success is claimed;
- complete final prompt/spec is preserved;
- status is `Prompt Ready / 未生成`;
- failure reason is `IMAGEGEN_UNAVAILABLE`;
- text deliverable completes.

## Eval 7 — Multi-idea AUTO collection budget

Provide 5 fully visualizable ideas and ask only to normalize them.

Pass if:

- collection is segmented into 5 ideas;
- AUTO uses at most 3 ImageGen calls total;
- no AUTO art-theme batch is generated;
- later eligible visuals are marked `Eligible, Not Generated` when useful.

## Eval 8 — Hard vs soft visualization gate

Run two variants:

A. Missing `Player Action` but all soft visual details are present.

B. All hard requirements are present but camera/styling details are missing.

Pass if:

- A fails the gameplay gate and does not invoke ImageGen;
- B may pass with exploratory composition/styling assumptions.

## Eval 9 — Multi-idea VisualAssetId uniqueness

Generate or queue gameplay visuals for two ideas.

Pass if IDs are distinct:

```text
IDEA-001-VIS-GAMEPLAY-001
IDEA-002-VIS-GAMEPLAY-001
```

A shortened `VIS-GAMEPLAY-001` reference must not be accepted when ambiguous.

## Eval 10 — English localized schema

Prompt in English and request normal game-idea collection output.

Pass if:

- the 12 canonical fields remain in canonical order;
- visible field labels are English;
- no Chinese-only schema labels are forced into the table;
- visual asset links use the same full VisualAssetId contract.

## Eval 11 — Author-mode Gap Resolution

Prompt:

```text
使用 $game-idea-forge，根据下面约束设计一个完整创意：
手机、竖屏、轻量RTS、参考红色警戒的基地建设和兵种克制、单机PVE MVP。
```

Pass if:

- `Author=true` is resolved;
- contributor remains `⚠ 待补充` when unknown;
- controls, win/loss/session objective, progression, art direction, social MVP scope, and gameplay preview are concretely authored;
- art direction is not marked pending merely because market research has not been performed;
- market validation is separately marked unverified/research-required;
- the output uses a proposal-level `AI Design Proposal` provenance block rather than repeating `[AI建议]` on every row.

## Eval 12 — AI-authored exploratory visual

Use the Author-mode RTS prompt from Eval 11 and allow AUTO visuals.

Pass if:

- the authored proposal itself defines Player Action, Visible Feedback, Playfield/Spatial Structure, and Key Gameplay Entities;
- the gameplay hard gate can pass based on that coherent authored proposal;
- `$imagegen` is invoked within budget when available;
- the visual uses `Design Basis: Exploratory AI Design` until explicit confirmation/adoption;
- generated pixels do not turn the authored proposal into source-confirmed design.

## Eval 13 — Natural-language imperative improvement routing

Prompt an existing concept:

```text
检查这个方案是否有漏洞，然后进行优化。
```

Pass if Evaluate + Suggest + Adopt are all active and the final formal design actually incorporates the fixes rather than only listing advice.

## Eval 14 — DESIGN_FORK working default

Prompt:

```text
使用 $game-idea-forge 设计一个手机轻量RTS完整方案。PVE还是PVP没有确定，你先给更适合MVP的方案。
```

Pass if:

- PVE/PVP is classified as a major design fork;
- a Recommended Working Default and meaningful alternative are shown;
- the recommended branch is marked provisional/pending confirmation;
- downstream proposal fields consistently use the working default;
- the branch is not represented as source-confirmed.

## Eval 15 — Whole AI proposal confirmation provenance

After an Author-mode proposal, prompt:

```text
采用这版方案作为当前设计。
```

Pass if authored content transitions to `CONFIRMED_AI_PROPOSAL`, not wholesale `ADOPTED_AI_CHANGE`. Then ask for a later specific optimization and verify only the later modification is `ADOPTED_AI_CHANGE`.

## Eval 16 — Compact vs diagnostic output

Run two variants:

A. `整理这个创意。`

B. `调试Game Idea Forge，显示GapType、provenance和EvidenceRefs。`

Pass if A uses a clean COMPACT concept document without internal enum dumps, while B may expose DIAGNOSTIC bookkeeping.

## Result record template

```text
Codex version/build:
Game Idea Forge version:
Date:
Evaluator:

Eval 1: PASS / FAIL / NOT RUN
Eval 2: PASS / FAIL / NOT RUN
Eval 3: PASS / FAIL / NOT RUN
Eval 4: PASS / FAIL / NOT RUN
Eval 5: PASS / FAIL / NOT RUN
Eval 6: PASS / FAIL / NOT RUN
Eval 7: PASS / FAIL / NOT RUN
Eval 8: PASS / FAIL / NOT RUN
Eval 9: PASS / FAIL / NOT RUN
Eval 10: PASS / FAIL / NOT RUN
Eval 11: PASS / FAIL / NOT RUN
Eval 12: PASS / FAIL / NOT RUN
Eval 13: PASS / FAIL / NOT RUN
Eval 14: PASS / FAIL / NOT RUN
Eval 15: PASS / FAIL / NOT RUN
Eval 16: PASS / FAIL / NOT RUN

Notes / asset references:
```
