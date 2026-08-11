# Contributing

Thanks for helping improve **Game Idea Forge**.

## Before opening a pull request

1. Keep the Skill generic. Do not add company-specific names, private templates, internal URLs, credentials, or proprietary project data.
2. Preserve the separation of concerns:
   - `SKILL.md`: orchestration and high-level workflow only.
   - `schemas/`: output structures.
   - `overlays/`: PVE/PVP/Hybrid review lenses.
   - `rules/`: reusable decision and quality rules.
   - `examples/`: small, synthetic examples.
3. Do not turn AI inference into source fact. Changes must preserve the source-integrity boundary.
4. If behavior changes, add or update a case in both:
   - `tests/acceptance-cases.md`
   - `tests/acceptance-cases.jsonl`
5. Run static validation before submitting:

```bash
python -m pip install -r tests/requirements.txt
python tests/static_validate.py
python -B -m unittest tests/test_delivery_scripts.py
```

6. Build the installable Skill archive and inspect it:

```bash
python scripts/build_skill_zip.py
```

7. If the change affects Codex/ImageGen routing, visual validation, budgets, or provenance, update the live eval protocol/cases and run the relevant live evals before release when possible. Do not report them as passed unless they were actually executed.

## What makes a good change

Prefer changes that improve one of these without making the Skill broader than necessary:

- output consistency;
- source fidelity and provenance;
- idea segmentation;
- evaluation repeatability;
- custom-schema interoperability;
- maintainability;
- clear failure/missing-information behavior.

Avoid large prompt growth when a focused rule, schema, overlay, or acceptance case can solve the problem.

## Pull request expectations

A pull request should explain:

- the problem being solved;
- why the change belongs in this generic Skill;
- which behavior is expected to change;
- which acceptance cases cover the change;
- whether the Skill package version should change.

## Third-party material

Do not contribute copyrighted templates, screenshots, proprietary design documents, or copied prompt libraries unless you have the right to redistribute them under this repository's license. Reference names and concepts only when necessary and lawful.
