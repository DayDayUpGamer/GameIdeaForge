# Export Policy

Export renders the finalized normalized IdeaCollection into portable artifacts without changing design meaning.

## Operations

`Export` writes delivery files. `Package` validates and ZIPs them. Ordinary discussion does not create files unless delivery intent is explicit.

Default export format: `MARKDOWN_PACKAGE`.
Optional: `DOCX`, `MARKDOWN_AND_DOCX`.

## Export root

Use a collision-safe RunId directory outside the installed Skill/repository, e.g.:

```text
game-idea-forge-output/GIF-20260811-215100-A1B2/
```

`run_id` must equal the directory name and use only letters, digits, `.`, `_`, `-`.

## metadata.json contract

Use `schemas/delivery-metadata.schema.json` (`schema_version: 1`). Metadata is a delivery API contract, not a reasoning trace.

Key separation:

```json
{
  "schema_version": 1,
  "generator": {"skill": "game-idea-forge", "version": "2.2.0"},
  "run_id": "GIF-20260811-215100-A1B2",
  "export": {
    "requested_format": "MARKDOWN_AND_DOCX",
    "delivered_formats": ["MARKDOWN_PACKAGE"]
  },
  "artifacts": {
    "markdown": {"status": "READY", "file": "game-idea.md"},
    "docx": {"status": "FAILED", "file": null, "qa_status": "FAIL", "qa_sha256": null, "error": "render QA failed"}
  },
  "ideas": []
}
```

`requested_format` records user intent. `delivered_formats` records only artifacts that actually passed their delivery gates.

## Visual delivery records

A visual that is physically delivered uses:

- `validation_status = PASS`
- `delivery_status = PACKAGED`
- `validated_sha256 = <exact file hash>`
- a package-local `visuals/...` path

If the image is only a status/reference and is not materialized into the final package, use `STATUS_ONLY` or `NOT_MATERIALIZED` and `file: null`.

Externally sourced visuals may be packaged only when reuse rights are verified and `rights_basis` is recorded. Reference-only images stay out of the ZIP.

## Markdown

Use only canonical image syntax:

```markdown
![玩法示意图](visuals/IDEA-001-VIS-GAMEPLAY-001.png)
```

Do not emit HTML `<img>`, reference-style images, image titles, external URLs, absolute paths, or paths with spaces in formal delivery Markdown.

## Failure behavior

ImageGen failure does not block text delivery. Non-PASS or non-materialized visual records remain metadata/status only and are not copied into the formal package.

DOCX failure does not destroy valid Markdown in combined mode.

Do not store chain-of-thought, private reasoning, scratchpads, debug prompts, or undeclared internal notes in delivery metadata.
