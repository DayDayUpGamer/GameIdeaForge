# Game Idea Forge

Turn raw game ideas into structured, review-ready concepts while preserving source provenance, design decisions, and the boundary between source material and AI suggestions.


## Quick start

### Install in ChatGPT

For installation, prefer the release asset `game-idea-forge-skill.zip` rather than GitHub's auto-generated source archive. The release asset contains only the installable Skill files.

Current ChatGPT documentation describes uploading a Skill from **Plugins -> Skills -> Create -> Upload from your computer**. Availability can depend on plan and workspace permissions. See `docs/INSTALL.md` for details.

### Validate the repository

```bash
python -m pip install -r tests/requirements.txt
python tests/static_validate.py
```

### Build the installable Skill ZIP

```bash
python scripts/build_skill_zip.py --output dist/game-idea-forge-skill.zip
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
