# Installation

## Recommended: install the release Skill archive

Use the release asset named similar to:

```text
game-idea-forge-skill.zip
```

Do **not** use GitHub's automatically generated `Source code (zip)` as the preferred Skill upload. The source archive contains repository-only files such as `.github/`, contribution guidelines, and CI configuration.

### ChatGPT

Current ChatGPT Skills documentation describes uploading a Skill from the Skills interface using **Create -> Upload from your computer**. Product availability and workspace permissions can vary by plan and administrator settings.

Official documentation:

- https://help.openai.com/en/articles/20001066
- https://openai.com/academy/skills/

After installation, use the Skill naturally for collection/standardization tasks or invoke an `/idea-*` alias described in `README.md`.

## Build the installable archive locally

From the repository root:

```bash
python scripts/build_skill_zip.py --output dist/game-idea-forge-skill.zip
```

The build script packages only files listed in `manifest.txt` under a `game-idea-forge/` root folder.

## Validate before upload

```bash
python -m pip install -r tests/requirements.txt
python tests/static_validate.py
```
