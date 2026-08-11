# Releasing

`VERSION` is the package version source of truth.

## Checklist

1. Update `VERSION` and `CHANGELOG.md`.
2. Run:

```bash
python -m pip install -r tests/requirements.txt
python tests/static_validate.py
python -B -m unittest tests/test_delivery_scripts.py
python scripts/build_skill_zip.py
```

3. Inspect `dist/game-idea-forge-skill_v<major.minor>.zip`.
4. Run the live Codex + ImageGen protocol in `tests/live-codex-imagegen-eval.md` when the release changes visual/cross-Skill behavior.
5. Run `tests/live-codex-delivery-eval.md` for releases that change export/package/DOCX behavior.
6. Create tag `v<full VERSION>`.
7. Create the matching GitHub Release and upload the standalone Skill ZIP.
8. Do not use GitHub auto-generated source ZIPs as installable Skill packages.

Static CI validates specifications and packaging; it does not prove live Codex/ImageGen behavior.
