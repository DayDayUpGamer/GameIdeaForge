# Installation

## Recommended: install with Codex

```text
Use $skill-installer to install Game Idea Forge as a user-level Skill from:
https://github.com/DayDayUpGamer/GameIdeaForge/tree/v1.7.0

Verify the installed Skill name is game-idea-forge and check the existing version before replacement.
```

## Release asset

Download:

https://github.com/DayDayUpGamer/GameIdeaForge/releases/download/v1.7.0/game-idea-forge-skill_v1.7.zip

Extract `game-idea-forge/` under:

```text
$HOME/.agents/skills/
```

Expected path:

```text
$HOME/.agents/skills/game-idea-forge/SKILL.md
```

Restart Codex if the newly installed Skill is not discovered immediately.

## Visual runtime

Game Idea Forge v1.7 targets Codex and uses Codex's built-in `$imagegen` Skill. Default-schema normalization can automatically generate gameplay/art visuals when the gates pass. Use `不要生成图片` / `do not generate images` to disable Auto Visual for a request.
