# Installation

Official repository: https://github.com/DayDayUpGamer/GameIdeaForge

Direct v1.4.0 Skill download: https://github.com/DayDayUpGamer/GameIdeaForge/releases/download/v1.4.0/game-idea-forge-skill_v1.4.zip

## Recommended package

Use the standalone release asset:

```text
game-idea-forge-skill_v1.4.zip
```

Do **not** use GitHub's automatically generated `Source code (zip)` as the preferred Skill package. The source archive contains repository-only files such as `.github/`, tests, contribution guidelines, and CI configuration.

## Codex: ask the AI to install it

Codex includes the built-in `$skill-installer` for local Skill installation and can be prompted to download a Skill from another repository.

Paste this into Codex:

```text
Use $skill-installer to install Game Idea Forge as a user-level Skill from:
https://github.com/DayDayUpGamer/GameIdeaForge/tree/v1.4.0

Verify the installed Skill name is game-idea-forge, preserve all referenced files,
check the existing version before replacing an installation, and verify Codex can discover it.
```

Codex user-level Skills are loaded from:

```text
$HOME/.agents/skills
```

After installation, explicit invocation can use:

```text
Use $game-idea-forge to normalize and review these game ideas.
```

Codex can also select the Skill implicitly when the request matches the Skill description. If a newly installed Skill does not appear, restart Codex.

## Manual Codex installation

1. Download `game-idea-forge-skill_v1.4.zip` from the GitHub Release.
2. Extract the included `game-idea-forge/` directory into `$HOME/.agents/skills/`.
3. Confirm this file exists:

```text
$HOME/.agents/skills/game-idea-forge/SKILL.md
```

4. Restart Codex only if the Skill does not appear automatically.

## ChatGPT

Standalone Skills are supported in the ChatGPT desktop app, while product UI and workspace availability may evolve. Use the current OpenAI documentation for product-specific Skill creation, installation, and management steps.

Official documentation:

- https://learn.chatgpt.com/docs/build-skills
- https://learn.chatgpt.com/docs/skills-and-plugins

## Build the installable archive locally

From the repository root:

```bash
python scripts/build_skill_zip.py --output dist/game-idea-forge-skill_v1.4.zip
```

The build script packages only files listed in `manifest.txt` under a `game-idea-forge/` root folder.

## Validate before release

```bash
python -m pip install -r tests/requirements.txt
python tests/static_validate.py
```
