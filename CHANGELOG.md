# Changelog

All notable changes to **Game Idea Forge** are documented here.

The project uses semantic versioning for the Skill package version stored in `VERSION`.
Repository-only maintenance changes do not necessarily require a Skill version bump unless they change the installable artifact or behavior.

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
