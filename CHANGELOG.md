# Changelog

All notable changes to **Game Idea Forge** are documented here.

The project uses semantic versioning for the Skill package version stored in `VERSION`.
Repository-only maintenance changes do not necessarily require a Skill version bump unless they change the installable artifact or behavior.

## [2.2.0] - 2026-08-11

### Added

- Delivery Integrity hardening with full-tree symlink rejection and protected source/Skill/output path gates.
- Strict versioned `delivery-metadata.schema.json` plus runtime/schema parity tests.
- SHA-256 binding for PASS visuals (`validated_sha256`) and DOCX visual-QA results (`qa_sha256`).
- `delivery_status`, external-asset `rights_basis`, size budgets, and strict package allowlist.
- Staging-snapshot packaging with fresh `MANIFEST.sha256` and ZIP-internal SHA verification.
- Deeper DOCX OOXML, external relationship, active/embedded content, size, member-count, and compression-ratio checks.
- Expanded adversarial delivery tests for symlinks, stale QA, schema drift, fake files, path safety, manifest tampering, and packaging leakage.

### Fixed

- Prevented symlink-based reads/writes and output ZIPs from writing back into the installed Skill/repository.
- Prevented QA-approved image/DOCX files from being replaced after validation without invalidating delivery.
- Prevented undeclared metadata fields, non-PASS/reference-only visuals, and arbitrary extra files from leaking into final packages.
- Prevented source-directory mutation during package rebuild; stale source manifests are regenerated only in staging.

## [2.1.0] - 2026-08-11

### Changed

- Delivery packaging moved toward a strict whitelist and separated requested vs delivered export formats.
- Added initial metadata schema, RunId, DOCX/package gates, and SHA manifest concepts.

## [2.0.0] - 2026-08-11

### Added

- **Export** and **Package** operations with `/idea-export` for portable final delivery.
- Default `MARKDOWN_PACKAGE` renderer: `game-idea.md` + PASS visuals + `metadata.json` + delivery `README.md`.
- Optional `DOCX` and `MARKDOWN_AND_DOCX` export contracts using the same finalized normalized IdeaCollection.
- Mandatory DOCX render-and-visual-inspection QA before Word output can be marked ready.
- `scripts/package_delivery.py` with real filesystem/ZIP validation for relative image links, PASS visual status, metadata integrity, cache/debug artifacts, overwrite safety, and ZIP integrity.
- Executed stdlib delivery packaging unit tests and end-to-end live Codex delivery eval protocol.
- Export/package status in the intermediate model and 18 delivery-focused behavioral acceptance specifications.

### Changed

- Markdown is the canonical portable delivery; DOCX is an optional presentation renderer rather than a second design source.
- ImageGen/DOCX failures degrade gracefully: a valid Markdown delivery can still complete without broken image links or fabricated Word success.
- Ordinary Normalize/Evaluate/Suggest discussion does not create files unless delivery intent is present.
- Final packaging contains one self-contained delivery directory and never writes into the installed Skill directory.

### Fixed

- Prevented non-PASS visuals from being embedded as formal ready images.
- Prevented broken/external/absolute Markdown image references in packaged delivery.
- Prevented cache/debug/internal files and silent ZIP overwrites from entering the final delivery.
- Prevented Export/Package from changing design provenance, resolving forks, adopting suggestions, or altering design scores.

## [1.9.0] - 2026-08-11

### Added

- `DESIGN_FORK` gap class with provisional Recommended Working Default + alternatives for major unresolved product/design branches.
- `CONFIRMED_AI_PROPOSAL` provenance state for explicit confirmation of AI-authored proposals, distinct from later `ADOPTED_AI_CHANGE` revisions.
- COMPACT / REVIEW / DIAGNOSTIC output profiles.
- `/idea-suggest` alias for suggestion-only review without adoption.
- Live eval coverage for imperative optimization routing, major forks, proposal confirmation, and compact/diagnostic outputs.

### Changed

- `检查并优化`, `进行优化`, `修复发现的问题`, and equivalent imperative revision language now resolve to Suggest + Adopt and actually modify the formal design.
- `完善/补全/做完整` routes to Author when the concept is materially incomplete; complete-design refinement routes to revision instead.
- Always-loaded source integrity, Gap Resolution, operation routing, and schema/layer routing are consolidated into `rules/core.md` to reduce context overhead and rule drift.
- Whole AI-proposal confirmation no longer masquerades as an adopted change.
- Default delivery is cleaner and hides internal gap/provenance bookkeeping unless review/debug context needs it.

### Fixed

- Prevented major product forks such as PVE/PVP or real-time/turn-based from being silently selected as if user-confirmed.
- Prevented suggestion-only prompts from modifying the active design and imperative optimization prompts from stopping at advice-only output.
- Prevented sparse `完善` requests from falling back to suggestion-only behavior and reintroducing generic pending fields.
- Removed generated `dist/` and `__pycache__/` artifacts from the GitHub-ready source package.

## [1.8.0] - 2026-08-11

### Added

- **Gap Resolution** layer with four gap classes: `USER_INPUT_REQUIRED`, `DESIGNABLE_GAP`, `OPTIONAL_OR_NA`, and `RESEARCH_REQUIRED`.
- **Author** operation and `/idea-author` alias for turning sparse constraints into a coherent AI Design Proposal.
- `AI_AUTHORED_PROPOSAL` provenance class, separate from source facts, optional AI suggestions, and adopted AI changes.
- Proposal-level provenance block to avoid repeating `[AI建议]` in every field.
- Default-schema gap policy for all 12 canonical fields.
- Author-mode examples covering progression, art direction, social scope, victory/session objective, controls, and gameplay preview.

### Changed

- `⚠ 待补充` is now primarily reserved for information that genuinely requires user/external facts rather than being a catch-all for unspecified design fields.
- Author mode actively completes designable fields such as progression, art direction, social scope, controls, victory/session objective, and gameplay preview.
- Art-direction design and market-validation status are separated; an art proposal can be complete while market research remains pending.
- Single-player MVP concepts may explicitly scope social features out instead of leaving the field incomplete.
- AI-authored gameplay/art directions can use the existing Visual Reliability pipeline as exploratory visuals without implying user adoption.
- Collection scoring counts concrete AI-authored proposal fields as document-complete while preserving proposal provenance and validation boundaries.

### Fixed

- Prevented outputs such as `局外成长 ⚠ 待补充` when the user delegated full concept design to the AI.
- Prevented `可市场化的主题（美术）⚠ 待补充 + AI建议...` mixed states; design direction and research validation are now represented separately.
- Prevented single-player MVP social scope from being treated as automatically missing.
- Reduced repeated per-row `[AI建议]` noise in AI-authored proposal tables.

## [1.7.0] - 2026-08-11

### Added

- Collection-level ImageGen budgets for multi-idea AUTO/EXPLICIT visual workflows.
- Hard/soft gameplay visualization gate with mandatory Player Action, Visible Feedback, Playfield/Spatial Structure, and Key Gameplay Entities.
- Collection-unique VisualAssetId format such as `IDEA-001-VIS-GAMEPLAY-001`.
- Visual `Validation Status` (`PASS`, `NEEDS_REVISION`, `NOT_VALIDATED`, `N/A`) separate from generation status.
- Exploratory AUTO gameplay visuals for coherent unadopted AI suggestions when `Suggest=true`.
- ImageGen dependency preflight with explicit `IMAGEGEN_UNAVAILABLE` fallback.
- Canonical default-schema field IDs with Chinese and English visible labels.
- Deterministic wrong-layout fixture and expanded live Codex/ImageGen eval protocol.

### Changed

- Evaluate-only and Compare tasks now perform visual eligibility analysis without automatically invoking ImageGen.
- Design scoring/prototype checks are frozen from a pre-visual normalized snapshot; generated image polish cannot alter design scores.
- Multi-idea AUTO requests prioritize gameplay previews and do not bulk-generate art-theme images.
- Generated images must record validation status before being presented as ready/compliant.
- Static validation no longer hardcodes exact third-party GitHub Action major versions as permanent Skill invariants.

### Fixed

- Prevented repeated VisualAssetId collisions across multiple ideas.
- Prevented gameplay visuals from passing the gate solely because several non-essential visual fields were known.
- Prevented generated-but-materially-wrong images from looking equivalent to validated visual assets.
- Prevented ImageGen visual polish from raising Design Maturity or related design scores.

## [1.6.0] - 2026-08-11

### Added

- Auto Visual policy for the default collection schema: one gameplay preview when the gate passes, plus one confirmed/adopted art-theme visual when applicable.
- Independent `ReferenceResearch` operation; visual generation no longer implies web/image search.
- Centralized visual status contract with separate Generation Status, Design Basis, and Visual Styling Basis.
- Visual provenance boundary preventing ImageGen incidental details from silently becoming game-design facts.
- `VisualAssetId` field links between `玩法预览` / `可市场化的主题（美术）` and the Visual Pack.
- Bounded ImageGen generation budget and per-asset correction limits.
- Collision-safe `RunId` output structure and no-overwrite visual filename rules.
- Live Codex + ImageGen eval protocol and machine-readable live eval case list.

### Changed

- New visual directions now resolve as `Suggest + Visualize`; rendering an existing direction does not imply `Suggest`.
- External reference lookup is explicit-only rather than an automatic Visual Pack helper.
- Build output and repository validation derive version-sensitive filenames/URLs from `VERSION`.
- GitHub Actions updated to current checkout/setup-python major versions used by their official repositories.

## [1.5.0] - 2026-08-11

### Added

- Optional Visual Pack layer for gameplay preview and art/theme direction images.
- `Visualize` and `PitchPack` composable operations with `/idea-visualize` and `/idea-pitch-pack` aliases.
- Codex visualization gate with `$imagegen` as the canonical renderer and prompt-ready fallback only when ImageGen is unavailable or fails; external reference search remains optional.
- Gameplay preview visual specification and generation rules.
- Art/theme visual-direction specification and generation rules.
- External reference-image policy separating references from reusable project assets.
- `VisualIntent`, `GameplayViewSpec`, `ArtDirectionSpec`, and `VisualAssets` in the intermediate model.
- Behavioral acceptance specifications for visual provenance, insufficient-information gating, `$imagegen` invocation/conformance, external-reference handling, and ImageGen failure fallback.

### Changed

- Visual Pack now targets Codex directly and uses the built-in `$imagegen` Skill as the canonical renderer for original gameplay/art concept images.

- Routing now separates Active Base Schema, review overlays, and the optional visual layer.
- Market/theme visuals are explicitly presentation hypotheses unless supported by actual market research.
- Gameplay visuals must communicate gameplay state and may not be represented as implemented screenshots.


## [1.4.0] - 2026-08-11

### Added

- `Adopt` operation for explicitly authorized AI changes before finalization.
- `IdeaCollection` and transient `IdeaId` support for multi-idea inputs.
- Active Base Schema routing independent from PVE/PVP/Hybrid review overlays.
- Hybrid coupling classification: Reciprocal Fusion, Integrated Coupling, Weak Coupling, and Parallel or Serial.
- Minimum Core Interaction Test with essential-mechanic exceptions.
- Separate Collection Completeness, Design Maturity, and Core Gameplay Potential concepts.
- PVP applicability gates for Counterplay and Snowball checks.
- Evidence references for long or multi-source inputs.
- Machine-readable behavioral acceptance specifications.
- Strict static package validator.
- GitHub community health files, issue/PR templates, CI validation, Dependabot configuration, privacy/security guidance, and a clean release-asset builder for the first public release.

### Changed

- Custom schemas no longer inherit or require the default 12-field schema.
- Source decision resolution is semantic rather than keyword-only.
- Behavioral acceptance cases are explicitly specifications, not claimed as executed model tests.
