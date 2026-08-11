# Tests

## Static validation

```bash
python -m pip install -r tests/requirements.txt
python tests/static_validate.py
```

Static validation checks package structure, YAML, manifest/resource references, current-version consistency, visual-policy invariants, acceptance-spec syntax, and repository hygiene.

It does **not** execute Codex or `$imagegen`.

## Behavioral acceptance specifications

- `acceptance-cases.md`
- `acceptance-cases.jsonl`

These define expected behavior for manual/model evals. They are specifications, not executed behavioral tests.

## Live Codex + ImageGen evals

- `live-codex-imagegen-eval.md`
- `live-codex-imagegen-cases.jsonl`

These must be run in a real installed Codex environment when validating cross-Skill visual behavior.


## Export & delivery tests

`test_delivery_scripts.py` executes real filesystem/package validation for v2.0 (stdlib only).

```bash
python -m unittest tests/test_delivery_scripts.py
```

`live-codex-delivery-eval.md` / `.jsonl` are end-to-end Codex delivery specifications and are not executed by static CI.
