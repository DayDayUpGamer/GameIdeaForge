# Game Idea Forge

Turn raw game ideas into structured, review-ready concepts while preserving source provenance and the boundary between source material, AI suggestions, and generated visuals.

**v1.7 adds Visual Reliability for Codex:** when the default collection schema has enough gameplay information, Game Idea Forge automatically generates one gameplay-preview image with Codex `$imagegen`; when a formal art/theme direction is confirmed or adopted, it can also automatically generate one art/theme image.

- GitHub account: `DayDayUpGamer`
- Repository: https://github.com/DayDayUpGamer/GameIdeaForge
- Latest v1.7.0 Skill download: https://github.com/DayDayUpGamer/GameIdeaForge/releases/download/v1.7.0/game-idea-forge-skill_v1.7.zip
- Runtime target: **Codex**
- Visual renderer: Codex built-in **`$imagegen`** Skill

## Installation / 安装

**Official repository / 官方仓库:** https://github.com/DayDayUpGamer/GameIdeaForge

**Direct Skill download / Skill 直接下载:** https://github.com/DayDayUpGamer/GameIdeaForge/releases/download/v1.7.0/game-idea-forge-skill_v1.7.zip

> Prefer the standalone release asset `game-idea-forge-skill_v1.7.zip`. Do **not** use GitHub's auto-generated `Source code (zip)` as the Skill package.
>
> 推荐使用 Release 中独立提供的 `game-idea-forge-skill_v1.7.zip`。**不要**把 GitHub 自动生成的 `Source code (zip)` 当作 Skill 安装包。

### English — ask Codex to install it

Paste into Codex:

```text
Use $skill-installer to install Game Idea Forge as a user-level Skill from:
https://github.com/DayDayUpGamer/GameIdeaForge/tree/v1.7.0

Requirements:
1. Install the Skill as `game-idea-forge`.
2. Keep `SKILL.md` together with all files listed by the package manifest.
3. If an existing installation is found, check its version before replacing it.
4. Verify that Codex can discover the installed Skill.
5. If it is not visible immediately, tell me to restart Codex.
```

Explicit invocation:

```text
Use $game-idea-forge to normalize and review these game ideas.
```

Manual user-level location:

```text
$HOME/.agents/skills/game-idea-forge/SKILL.md
```

### 中文 — 让 Codex AI 安装

把下面内容粘贴给 Codex：

```text
使用 $skill-installer，把 Game Idea Forge 作为用户级 Skill 安装：
https://github.com/DayDayUpGamer/GameIdeaForge/tree/v1.7.0

要求：
1. Skill 名称必须为 game-idea-forge。
2. 保留 SKILL.md 以及 manifest 中列出的所有依赖文件。
3. 如果已经安装旧版本，先检查版本，再决定是否替换。
4. 安装完成后验证 Codex 是否能够发现这个 Skill。
5. 如果没有立即出现，告诉我需要重新启动 Codex。
```

显式调用：

```text
使用 $game-idea-forge 整理并检查下面这些游戏创意。
```

手动用户级目录：

```text
$HOME/.agents/skills/game-idea-forge/SKILL.md
```

## Quick start

```bash
python -m pip install -r tests/requirements.txt
python tests/static_validate.py
python scripts/build_skill_zip.py
```

The builder derives the release filename from `VERSION` and packages only `manifest.txt` entries.

## v1.7 highlights — Visual Reliability

- Gameplay visualization gate now uses **hard requirements**: Player Action, Visible Feedback, Playfield/Spatial Structure, and Key Gameplay Entities.
- Missing camera, palette, material, or other soft composition details may remain exploratory without becoming design facts.
- Multi-idea AUTO generation has a **collection-level budget**: max 3 ImageGen calls for a multi-idea normal request; AUTO does not batch-generate art themes for every idea.
- Visual asset IDs are collection-unique, e.g. `IDEA-001-VIS-GAMEPLAY-001` and `IDEA-002-VIS-GAMEPLAY-001`.
- `Generation Status` and **`Validation Status`** are separate. An ImageGen result is not ready/compliant until validation passes.
- Coherent unadopted AI gameplay suggestions can render as **Exploratory AI Design** without becoming adopted design.
- Evaluate-only and Compare tasks perform visual eligibility analysis but do not automatically invoke ImageGen unless visuals are explicitly requested.
- Design scores are frozen from a **pre-visual normalized snapshot**. Generated image polish cannot raise Collection Completeness, Design Maturity, Core Gameplay Potential, or Prototype Readiness.
- ImageGen now has an explicit dependency preflight and `IMAGEGEN_UNAVAILABLE` fallback.
- The default schema uses stable canonical field IDs with **Chinese/English localized labels**.
- Live eval now includes a deterministic wrong-layout fixture instead of repeatedly generating until a failure happens.
- External web/image references remain explicit-only through **ReferenceResearch**.

## Typical prompts

- `整理这个创意` — default schema; suitable gameplay visuals are generated automatically.
- `整理这个创意，但不要生成图片`
- `检查、优化后输出终稿`
- `给3个不同美术方向并分别生成图片` — Suggest + Visualize, not Adopt.
- `从网络找视觉参考，再生成原创主题图` — ReferenceResearch + Visualize.
- `把这个创意整理成可评审的图文 Pitch Pack`

Aliases:

- `/idea-format`
- `/idea-check`
- `/idea-improve`
- `/idea-final`
- `/idea-compare`
- `/idea-visualize`
- `/idea-pitch-pack`
- `/idea-reference-research`

## Auto Visual behavior

For the default 12-field schema:

```text
Normalize
↓
Hard gameplay gate + task/budget policy pass? ── yes ──> $imagegen -> IDEA-001-VIS-GAMEPLAY-001
↓
Confirmed/adopted formal theme + eligible task/budget? ── yes ──> $imagegen -> IDEA-001-VIS-ART-001
```

If any gameplay hard requirement is missing, the Skill keeps the text result and reports the missing hard input rather than inventing rules. Soft composition gaps may remain exploratory.

Explicit `不要生成图片` switches VisualMode to `OFF`.

## Visual provenance

Generated images are communication artifacts:

```text
Generated Visual != Design Source
```

Each asset records:

- `VisualAssetId`
- Generation Status
- Validation Status
- Design Basis
- Visual Styling Basis
- Source Refs
- ImageGen Prompt Summary
- Remaining Visual Issues

If ImageGen adds an incidental resource tower, minimap, extra skill button, costume detail, etc., that element is **not** part of the game design unless the user explicitly adopts it.

## ImageGen budget

Default budgets:

- maximum 2 attempts per asset;
- maximum 6 ImageGen calls per idea/request;
- multi-idea AUTO collection: maximum 3 ImageGen calls total;
- multi-idea AUTO does not batch-generate art-theme images;
- explicit multi-idea visual requests default to a 12-call collection cap unless the user explicitly starts a broader batch/iteration.

When a generated image remains materially wrong after the correction budget, it is kept only with `Validation Status: Needs Revision` and explicit remaining issues.

## External references

External web/image research is never automatic. It runs only when the user explicitly requests references/research. Search results remain reference-only unless reuse rights are actually verified.

## Selected repository structure

```text
game-idea-forge/
├── SKILL.md
├── README.md
├── VERSION
├── schemas/
├── overlays/
├── rules/
│   ├── auto-visual-policy.md
│   ├── visual-status.md
│   ├── visual-provenance.md
│   ├── visualization-gate.md
│   ├── imagegen-execution.md
│   ├── gameplay-preview-image.md
│   ├── art-theme-image.md
│   └── reference-image-policy.md
├── visuals/visual-pack.md
├── examples/
├── tests/
│   ├── acceptance-cases.md
│   ├── acceptance-cases.jsonl
│   ├── live-codex-imagegen-eval.md
│   └── static_validate.py
└── scripts/build_skill_zip.py
```

## Validation and eval status

```bash
python tests/static_validate.py
```

Static validation checks package structure, current-version consistency, resource references, visual-policy invariants, manifest integrity, and repository hygiene.

`tests/acceptance-cases.*` are behavioral specifications. `tests/live-codex-imagegen-eval.md` defines real Codex + `$imagegen` scenarios that should be run in an installed Codex environment before declaring cross-Skill behavior fully validated.

The repository does **not** claim live Codex/ImageGen tests were executed by static CI.

## Compatibility and privacy

This is an independent open-source project, not an official OpenAI repository and not endorsed by OpenAI. It targets Codex Skills and uses the Codex built-in `$imagegen` Skill for visual output. Codex behavior may evolve.

The repository itself contains no telemetry client. Source game-design content and visual prompts are processed by the Codex/runtime capabilities the user invokes. Do not put confidential game-design material in public GitHub issues. See `PRIVACY.md`.

## Contributing / Security / License

- `CONTRIBUTING.md`
- `SECURITY.md`
- `PRIVACY.md`
- `CODE_OF_CONDUCT.md`
- MIT License — `LICENSE`
