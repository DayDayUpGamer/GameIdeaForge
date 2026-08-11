# Example — Export & Package

User:

```text
输出最终方案并打包。
```

Resolved operations:

```text
Normalize + Finalize + Export(MARKDOWN_PACKAGE) + Package
```

Example source delivery before packaging:

```text
GIF-20260811-215100-A1B2/
├── game-idea.md
├── visuals/
│   └── IDEA-001-VIS-GAMEPLAY-001_gameplay-preview_v001.png
├── metadata.json
└── README.md
```

The visual is embedded only when `Validation Status = PASS` and it is `PACKAGED` and its `validated_sha256` matches the exact file.

Package builds from a staging snapshot and creates a fresh:

```text
MANIFEST.sha256
```

The final ZIP is accepted only after ZIP-internal manifest hashes are rechecked.

If ImageGen fails, the visual stays status-only (`file: null`) and Markdown still exports without a broken image.
