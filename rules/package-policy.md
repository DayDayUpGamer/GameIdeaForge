# Package Policy — Delivery Integrity

Package is the final delivery gate. It never changes game design.

## Hard gates

Before ZIP creation verify:

1. delivery source is a real directory outside the installed Skill/repository and contains no symlinks anywhere;
2. `run_id` is filesystem-safe and equals the delivery directory name;
3. `metadata.json` conforms to `schemas/delivery-metadata.schema.json` and the runtime validator;
4. requested vs actually delivered formats are distinct (`requested_format`, `delivered_formats`);
5. DOCX delivery is allowed only when OOXML structure is valid, visual QA is `PASS`, and `qa_sha256` matches the exact file;
6. packaged visuals are `PASS`, `delivery_status=PACKAGED`, are real supported images, and `validated_sha256` matches the exact file;
7. external reference-only images are never packaged; reuse-rights assets require an explicit `rights_basis`;
8. IdeaIds, VisualAssetIds, and packaged visual file paths are unique;
9. Markdown uses only canonical package-local image syntax `![alt](visuals/file.ext)`;
10. the source contains only the strict delivery whitelist;
11. per-file, total delivery size, DOCX member-count/uncompressed-size/compression-ratio budgets pass;
12. output ends in `.zip`, is outside source and the installed Skill/repository, is not a symlink, and is not silently overwritten.

Use:

```bash
python scripts/package_delivery.py --source <delivery-dir> --validate-only
python scripts/package_delivery.py --source <delivery-dir> --output <delivery.zip>
```

## Strict package whitelist

The final package may contain only:

- `README.md`
- `metadata.json`
- `game-idea.md` when `MARKDOWN_PACKAGE` is actually delivered
- `game-idea.docx` when `DOCX` is actually delivered and QA/hash gates pass
- metadata-declared `PASS + PACKAGED` visual files
- generated `MANIFEST.sha256`

Anything else causes Package validation failure. Do not rely on a blacklist.

## Snapshot packaging

Build from a staging snapshot, not directly from a mutable source directory:

1. validate source without treating an old manifest as authoritative;
2. securely copy only whitelist files into a temporary staging snapshot;
3. generate a fresh `MANIFEST.sha256` from the staging bytes;
4. validate the staging snapshot;
5. create the ZIP from staging;
6. reopen the ZIP and recompute every manifest SHA-256 from the ZIP member bytes.

`--validate-only` verifies an existing source `MANIFEST.sha256` if present. A rebuild may replace a stale derived manifest by producing a new snapshot; it must not mutate the source directory.

## Symlinks

Symlinks are forbidden anywhere in the delivery source, including `MANIFEST.sha256`, documents, images, and directories. Output ZIP paths or parent paths that resolve through protected source/Skill locations are also rejected.

## Size budgets

Default safety budgets:

- per file: 100 MB
- full delivery: 500 MB
- packaged visual count: 100
- DOCX members: 2000
- DOCX total uncompressed bytes: 200 MB
- DOCX per-member compression ratio: 200:1

These are defensive delivery limits, not game-design constraints.

## Result

Return the final ZIP only after ZIP CRC, strict member-list, and ZIP-internal `MANIFEST.sha256` verification pass.
