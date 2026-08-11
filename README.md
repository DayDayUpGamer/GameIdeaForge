# Game Idea Forge

Turn raw game ideas into structured, review-ready concepts while preserving source provenance, design decisions, and the boundary between source material and AI suggestions.

- GitHub account: `DayDayUpGamer`
- Repository: https://github.com/DayDayUpGamer/GameIdeaForge
- Latest v1.4.0 Skill download: https://github.com/DayDayUpGamer/GameIdeaForge/releases/download/v1.4.0/game-idea-forge-skill_v1.4.zip


## Installation / 安装

**Official repository / 官方仓库:** https://github.com/DayDayUpGamer/GameIdeaForge

**Direct Skill download / Skill 直接下载:** https://github.com/DayDayUpGamer/GameIdeaForge/releases/download/v1.4.0/game-idea-forge-skill_v1.4.zip

> Prefer the standalone release asset `game-idea-forge-skill_v1.4.zip`. Do **not** use GitHub's auto-generated `Source code (zip)` as the Skill package.
>
> 推荐使用 Release 中独立提供的 `game-idea-forge-skill_v1.4.zip`。**不要**把 GitHub 自动生成的 `Source code (zip)` 当作 Skill 安装包。

### English

#### Recommended: ask Codex to install it

Codex supports local Skills and provides the built-in `$skill-installer`. It can also be prompted to download a Skill from another repository. Paste the following into Codex:

```text
Use $skill-installer to install Game Idea Forge as a user-level Skill from:
https://github.com/DayDayUpGamer/GameIdeaForge/tree/v1.4.0

Requirements:
1. Install the Skill as `game-idea-forge`.
2. Keep `SKILL.md` together with all referenced schemas, overlays, rules, examples, and other manifest files.
3. If an existing installation is found, check its version before replacing it.
4. Verify that Codex can discover the installed Skill.
5. If it is not visible immediately, tell me to restart Codex.
```

After installation, you can invoke it explicitly in Codex with:

```text
Use $game-idea-forge to normalize and review these game ideas.
```

Codex may also invoke the Skill automatically when a request matches the Skill description.

#### Manual local installation

1. Download the release asset `game-idea-forge-skill_v1.4.zip`.
2. Extract the included `game-idea-forge/` folder into your user Skill directory:

```text
$HOME/.agents/skills/
```

The result should look like:

```text
$HOME/.agents/skills/game-idea-forge/SKILL.md
```

Codex detects newly installed Skills automatically. If the Skill does not appear, restart Codex.

### 中文

#### 推荐：直接让 Codex AI 安装

Codex 支持本地 Skills，并内置 `$skill-installer`。它也可以根据提示从其他 GitHub 仓库下载 Skill。把下面内容粘贴给 Codex：

```text
使用 $skill-installer，把 Game Idea Forge 作为用户级 Skill 安装：
https://github.com/DayDayUpGamer/GameIdeaForge/tree/v1.4.0

要求：
1. Skill 名称必须为 game-idea-forge。
2. 保留 SKILL.md 以及它引用的 schemas、overlays、rules、examples 和 manifest 中的其他文件。
3. 如果已经安装旧版本，先检查版本，再决定是否替换。
4. 安装完成后验证 Codex 是否能够发现这个 Skill。
5. 如果没有立即出现，告诉我需要重新启动 Codex。
```

安装后，可以在 Codex 中显式调用：

```text
使用 $game-idea-forge 整理并检查下面这些游戏创意。
```

当用户请求与 Skill 的 `description` 匹配时，Codex 也可以自动选择这个 Skill。

#### 手动本地安装

1. 下载 Release 中的 `game-idea-forge-skill_v1.4.zip`。
2. 解压后，把其中的 `game-idea-forge/` 目录放入用户级 Skill 目录：

```text
$HOME/.agents/skills/
```

最终目录应为：

```text
$HOME/.agents/skills/game-idea-forge/SKILL.md
```

Codex 会自动检测新安装的 Skill；如果没有显示，重新启动 Codex。

### ChatGPT

ChatGPT and Codex both support Skills, but product UI and workspace availability can change. For current product-specific installation and management steps, refer to the official OpenAI Skills documentation and `docs/INSTALL.md`.

ChatGPT 与 Codex 都支持 Skills，但具体 UI 和工作区权限可能变化。关于 ChatGPT 当前的安装和管理方式，请以 OpenAI 官方 Skills 文档以及 `docs/INSTALL.md` 为准。

Official OpenAI documentation / OpenAI 官方文档:

- https://learn.chatgpt.com/docs/build-skills
- https://learn.chatgpt.com/docs/skills-and-plugins

## Quick start

### Validate the repository

```bash
python -m pip install -r tests/requirements.txt
python tests/static_validate.py
```

### Build the installable Skill ZIP

```bash
python scripts/build_skill_zip.py --output dist/game-idea-forge-skill_v1.4.zip
```

The builder packages only files listed in `manifest.txt`. Repository-only files such as `.github/`, tests, contribution guidelines, and release docs are intentionally excluded.

## v1.4 highlights

- Adds `Adopt` so “optimize then output final” can actually produce an optimized final design while preserving AI-change provenance.
- Replaces “canonical schema everywhere” with **Active Base Schema**, fully decoupling valid custom schemas from the default 12-field format.
- Adds `IdeaCollection` + `IdeaId` segmentation so multiple independent ideas are not accidentally merged into one Hybrid.
- Hybrid routing now triggers on intended coexistence of gameplay systems; coupling is classified afterwards.
- Fusion classification distinguishes reciprocal fusion, integrated one-way coupling, weak coupling, and parallel/serial systems.
- Minimum core interaction testing keeps interaction-defining cards/skills/units instead of deleting the game's identity.
- Separates **Collection Completeness** from **Design Maturity** and **Core Gameplay Potential**.
- PVP Counterplay/Snowball checks now have applicability gates and can return `N/A` for independent asynchronous structures.
- Custom schemas cannot override provenance, hallucination, segmentation, operation, or safety rules.
- Static validation now parses YAML, checks referenced resources, validates manifest integrity, and validates machine-readable acceptance specifications.
- Acceptance cases are explicitly specifications, not falsely reported as executed model behavior tests.

## Typical prompts

- `整理这个创意`
- `按照创意收集格式输出`
- `把这份会议记录里的多个创意分别整理出来`
- `检查这个创意是否有漏洞`
- `检查并优化这个创意`
- `检查、优化后输出终稿`
- `比较这三个创意`

Optional aliases:

- `/idea-format`
- `/idea-check`
- `/idea-improve`
- `/idea-final`
- `/idea-compare`

## Repository structure (selected)

```text
game-idea-forge/
├── SKILL.md
├── README.md
├── VERSION
├── manifest.txt
├── schemas/
│   ├── default.md
│   ├── compare.md
│   └── custom/README.md
├── overlays/
│   ├── pve.md
│   ├── pvp.md
│   └── hybrid.md
├── rules/
│   ├── operations.md
│   ├── adoption.md
│   ├── routing.md
│   ├── idea-segmentation.md
│   ├── source-integrity.md
│   ├── intermediate-model.md
│   ├── gameplay-check.md
│   ├── fusion-check.md
│   ├── scoring.md
│   └── prototype-readiness.md
├── examples/
│   ├── simple-input.md
│   ├── simple-output.md
│   ├── hybrid-input.md
│   ├── hybrid-output.md
│   ├── multi-idea-input.md
│   └── multi-idea-output.md
└── tests/
    ├── README.md
    ├── acceptance-cases.md
    ├── acceptance-cases.jsonl
    └── static_validate.py
```

## Design model

```text
Free-form sources
      ↓
Idea segmentation
      ↓
IdeaCollection / IdeaIds
      ↓
Semantic source resolution
      ↓
Intermediate Idea Models
      ↓
Operation Pipeline
      ↓
Active Base Schema Router ──→ default/custom
      ↓
Review Overlay Router ──────→ PVE / PVP / Hybrid (0..N)
      ↓
Evaluate / Suggest / Adopt / Finalize
      ↓
Standardized output
```


## Compatibility and project status

This is an independent open-source project. It is not an official OpenAI repository and is not endorsed by OpenAI. The Skill follows the `SKILL.md`-based Skills format and is intended to remain portable across compatible Skill runtimes. Product-specific installation behavior can change; see `docs/INSTALL.md` and the host product's current documentation.

The repository contains no telemetry or network client code. See `PRIVACY.md` for data-handling boundaries.

## Open-source repository

Repository health and contribution files include:

- `LICENSE` — MIT License.
- `CONTRIBUTING.md` — contribution rules and validation expectations.
- `CODE_OF_CONDUCT.md` — project conduct expectations.
- `SECURITY.md` — private-first vulnerability reporting guidance.
- `PRIVACY.md` — data-handling boundaries and safe-use guidance.
- `SUPPORT.md` — support routing.
- `CHANGELOG.md` — release history.
- `.github/ISSUE_TEMPLATE/` — structured bug, behavior, and feature reports.
- `.github/pull_request_template.md` — contribution checklist.
- `.github/workflows/validate.yml` — CI validation and clean Skill ZIP build.
- `.github/dependabot.yml` — dependency update checks.
- `docs/INSTALL.md`, `docs/RELEASING.md`, and `docs/GITHUB_SETUP.md` — installation, release, and repository-setting checklists.

Do not commit confidential game-design material, proprietary templates, credentials, or internal URLs to public examples or issues.

## Validation

From the package root:

```bash
python3 tests/static_validate.py
```

This performs **static package validation**. `tests/acceptance-cases.*` are behavioral acceptance specifications for manual/model-eval use; they are not claimed as executed behavioral tests.

## Version

`VERSION` is the single source of truth for package version.

## License

MIT. See `LICENSE`.
