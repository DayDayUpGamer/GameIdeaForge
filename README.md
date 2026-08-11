# Game Idea Forge

Turn raw game ideas into structured, review-ready concepts while preserving source provenance and the boundary between source material, AI suggestions, and generated visuals.

**v2.2 hardens Export & Delivery integrity for Codex:** the established Gap Resolution, Author, workflow-stability, and Visual Reliability layers now produce portable Markdown/optional DOCX artifacts and validated ZIP deliveries.

- GitHub account: `DayDayUpGamer`
- Repository: https://github.com/DayDayUpGamer/GameIdeaForge
- Latest v2.2.0 Skill download: https://github.com/DayDayUpGamer/GameIdeaForge/releases/download/v2.2.0/game-idea-forge-skill_v2.2.zip
- Runtime target: **Codex**
- Visual renderer: Codex built-in **`$imagegen`** Skill

## Installation / 安装

**Official repository / 官方仓库:** https://github.com/DayDayUpGamer/GameIdeaForge

**Direct Skill download / Skill 直接下载:** https://github.com/DayDayUpGamer/GameIdeaForge/releases/download/v2.2.0/game-idea-forge-skill_v2.2.zip

> Prefer the standalone release asset `game-idea-forge-skill_v2.2.zip`. Do **not** use GitHub's auto-generated `Source code (zip)` as the Skill package.
>
> 推荐使用 Release 中独立提供的 `game-idea-forge-skill_v2.2.zip`。**不要**把 GitHub 自动生成的 `Source code (zip)` 当作 Skill 安装包。

### English — ask Codex to install it

Paste into Codex:

```text
Use $skill-installer to install Game Idea Forge as a user-level Skill from:
https://github.com/DayDayUpGamer/GameIdeaForge/tree/v2.2.0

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
https://github.com/DayDayUpGamer/GameIdeaForge/tree/v2.2.0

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
python -B -m unittest tests/test_delivery_scripts.py
python scripts/build_skill_zip.py
```

The builder derives the release filename from `VERSION` and packages only `manifest.txt` entries.

## v2.2 highlights — Delivery Integrity

- Delivery source/output paths are symlink-safe and cannot write back into the installed Skill/repository.
- Visual and DOCX QA states are bound to exact file SHA-256 values; changed files invalidate prior PASS status.
- `metadata.json` uses a strict versioned schema (`schema_version: 1`) at `schemas/delivery-metadata.schema.json` plus a matching stdlib runtime validator.
- Package uses a strict allowlist and `PASS + PACKAGED` visual contract; reference-only/non-PASS files cannot leak into the ZIP.
- DOCX receives OOXML structure, external-relationship, macro/embedding, member-count, size, and compression-ratio checks in addition to mandatory visual QA.
- Packaging uses a staging snapshot, regenerates `MANIFEST.sha256`, then verifies manifest hashes from the finished ZIP bytes.
- Default delivery budgets: 100 MB/file, 500 MB/package, 100 packaged visuals.
- Delivery adversarial tests cover symlinks, stale QA hashes, fake images/DOCX, output path protection, schema drift, strict whitelist, and manifest tampering.

### Existing Export & Delivery behavior retained


- New **Export** and **Package** operations complete the workflow from design to portable delivery.
- Default final artifact is a self-contained **Markdown + PASS images + metadata + README** package, then ZIP.
- Optional **DOCX** export is supported; Word is a renderer of the same finalized normalized IdeaCollection, not a separate source of truth.
- DOCX may be marked ready only after render-and-visual-inspection QA succeeds.
- `scripts/package_delivery.py` validates broken image links, non-PASS formal visuals, unsafe/absolute image paths, duplicate visual IDs, cache/debug files, and ZIP overwrite/integrity.
- ImageGen failure does not block a valid text delivery; unavailable/noncompliant visuals stay as status records instead of broken images.
- `/idea-export` provides the standard Finalize → Export(MARKDOWN_PACKAGE) → Package workflow.
- Existing workflow-stability behavior remains intact: DESIGN_FORK, CONFIRMED_AI_PROPOSAL, Gap Resolution, compact output, and Codex `$imagegen` visual reliability.

## Typical prompts

- `整理这个创意` — source-preserving normalization; suitable confirmed visuals may be generated automatically.
- `根据这些条件设计一个完整游戏创意` — Author mode fills designable gaps as an AI Design Proposal.
- `把这个想法补全成完整方案` — Author mode.
- `整理这个创意，但不要生成图片`
- `检查、优化后输出终稿`
- `给3个不同美术方向并分别生成图片` — Suggest + Visualize, not Adopt.
- `从网络找视觉参考，再生成原创主题图` — ReferenceResearch + Visualize.
- `把这个创意整理成可评审的图文 Pitch Pack`
- `输出最终方案并打包` — Markdown package + PASS visuals + metadata + ZIP.
- `导出Word文档` — optional DOCX renderer.
- `Word和Markdown都要并打包` — combined delivery.

Aliases:

- `/idea-format`
- `/idea-author`
- `/idea-check`
- `/idea-improve` — apply improvements to the active design
- `/idea-suggest` — suggestions only, no adoption
- `/idea-final`
- `/idea-compare`
- `/idea-visualize`
- `/idea-pitch-pack`
- `/idea-reference-research`
- `/idea-export`

## Gap Resolution behavior

Game Idea Forge does not treat every unspecified field the same:

```text
Unresolved field
↓
USER_INPUT_REQUIRED ──> ⚠ 待补充
DESIGNABLE_GAP ──────> Author/Suggest creates a concrete design proposal
DESIGN_FORK ──────────> provisional recommended branch + alternatives; pending confirmation
OPTIONAL_OR_NA ──────> explicit N/A / not-in-MVP scope decision
RESEARCH_REQUIRED ───> design hypothesis may exist, but validation stays pending
```

Example: if the user asks for a complete mobile RTS concept, Game Idea Forge should design a scoped progression system, art direction, social MVP boundary, controls, victory condition, and gameplay preview rather than returning `⚠ 待补充` for each of those fields. Contributor identity can still remain `⚠ 待补充`.

## Output profiles

- **COMPACT** — default usable concept document; hides internal gap/provenance enums unless necessary.
- **REVIEW** — adds risks, scoring, overlays, and prototype-readiness findings.
- **DIAGNOSTIC** — explicit Skill/provenance debugging only.

## Auto Visual behavior

For the default 12-field schema:

```text
Normalize
↓
Hard gameplay gate + task/budget policy pass? ── yes ──> $imagegen -> IDEA-001-VIS-GAMEPLAY-001
↓
Confirmed/adopted or Author-mode theme + eligible task/budget? ── yes ──> $imagegen -> IDEA-001-VIS-ART-001
```

If a gameplay hard requirement is still unresolved **after the authorized design operations run**, the Skill keeps the text result and reports the gap rather than inventing it outside Author/Suggest scope. Soft composition gaps may remain exploratory.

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

## Export & delivery

Game Idea Forge v2.2 separates **design**, **visualization**, and **delivery**:

```text
Think / Review / Author
↓
ImageGen visuals + validation
↓
Finalize
↓
Export
↓
Package ZIP
```

Default `/idea-export` output:

```text
game-idea-forge-output/<RunId>/
├── game-idea.md
├── visuals/                 # PASS reusable assets when available
├── metadata.json
└── README.md
```

The final ZIP contains that single delivery directory. Markdown image paths are package-relative and may reference only assets with `Validation Status = PASS`.

Optional formats:

- `MARKDOWN_PACKAGE` — default;
- `DOCX` — Word only, when explicitly requested;
- `MARKDOWN_AND_DOCX` — both renderers in one delivery.

DOCX is never considered ready until the document is rendered and visually inspected. If Word rendering/QA is unavailable, Game Idea Forge must report the DOCX as unavailable/not verified rather than pretending it succeeded.

Package validation:

```bash
python scripts/package_delivery.py --source <delivery-dir> --validate-only
python scripts/package_delivery.py --source <delivery-dir> --output <delivery.zip>
```

Ordinary `整理/检查/优化` conversation does **not** create ZIP files unless the user requests export/delivery.

## Selected repository structure

```text
game-idea-forge/
├── SKILL.md
├── README.md
├── VERSION
├── schemas/
├── overlays/
├── rules/
│   ├── core.md
│   ├── auto-visual-policy.md
│   ├── imagegen-execution.md
│   ├── export-policy.md
│   ├── package-policy.md
│   └── docx-export.md
├── exports/
│   ├── markdown-package.md
│   └── docx.md
├── visuals/visual-pack.md
├── examples/
├── tests/
│   ├── acceptance-cases.md
│   ├── live-codex-imagegen-eval.md
│   ├── live-codex-delivery-eval.md
│   ├── test_delivery_scripts.py
│   └── static_validate.py
└── scripts/
    ├── build_skill_zip.py
    └── package_delivery.py
```

## Validation and eval status

```bash
python tests/static_validate.py
```

Static validation checks package structure, current-version consistency, resource references, visual-policy invariants, manifest integrity, and repository hygiene.

`tests/acceptance-cases.*` are behavioral specifications. `tests/live-codex-imagegen-eval.md` defines real Codex + `$imagegen` scenarios. `tests/live-codex-delivery-eval.md` covers actual filesystem export/package and optional DOCX workflows. These live protocols should be run in an installed Codex environment before declaring end-to-end behavior fully validated.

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
