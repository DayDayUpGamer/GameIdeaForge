# Tests

This package intentionally distinguishes two test layers.

## 1. Static package validation

The Skill itself has no dependency on the validator. For strict YAML validation, install the test dependency if needed:

```bash
pip install -r tests/requirements.txt
python3 tests/static_validate.py
```

This checks package structure, YAML frontmatter, resource references, schema invariants, manifest integrity, v1.4 rule presence, and acceptance-spec syntax.

## 2. Behavioral acceptance specifications

- `acceptance-cases.md` — human-readable cases.
- `acceptance-cases.jsonl` — machine-readable cases/invariants for a future model-eval harness.

These cases are **not** automatically executed against a model by `static_validate.py`. Do not report them as passed behavioral tests unless an actual model-eval harness has run them.


Static validation therefore reports **executed behavioral tests: 0**.
