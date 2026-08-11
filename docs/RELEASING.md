# Releasing

## 1. Decide whether the Skill version changes

Update `VERSION` when installable Skill behavior or installable package contents change in a user-visible way. Repository-only maintenance may remain unreleased until bundled with a later Skill release.

## 2. Update release notes

Update `CHANGELOG.md` with the release date and notable behavior changes.

## 3. Validate

```bash
python -m pip install -r tests/requirements.txt
python tests/static_validate.py
```

## 4. Build the installable archive

```bash
python scripts/build_skill_zip.py --output dist/game-idea-forge-skill_v1.4.zip
```

Inspect the archive and confirm it contains only the installable manifest plus the enclosing `game-idea-forge/` directory.

## 5. Tag

Use a semantic version tag matching `VERSION`, for example:

```bash
git tag v1.4.0
git push origin v1.4.0
```

## 6. Create the GitHub Release

Create a GitHub Release for the tag and attach:

```text
dist/game-idea-forge-skill_v1.4.zip
```

Prefer the release asset for end-user installation rather than GitHub's auto-generated source archives.
