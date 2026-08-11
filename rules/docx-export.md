# DOCX Export Policy

DOCX is optional. Markdown remains the canonical portable artifact.

## Rendering source

Render DOCX from the same finalized normalized IdeaCollection used by Markdown. Do not make an old Markdown transcript the semantic source.

## Mandatory visual QA + hash binding

A DOCX is ready only after:

1. DOCX creation succeeds;
2. the DOCX is rendered to pages/PDF with an available local document renderer;
3. every page is visually inspected for clipping, overflow, missing images/glyphs, and broken tables;
4. fixes are re-rendered and re-inspected;
5. metadata records `status=READY`, `qa_status=PASS`, and `qa_sha256` for the exact approved file.

Package recomputes SHA-256. If the file changes after QA, fail with a stale-validation error.

## Structural safety gate

Package additionally verifies the DOCX is valid OOXML:

- ZIP container is valid;
- `[Content_Types].xml`, `_rels/.rels`, and `word/document.xml` exist and parse;
- the main document content type and officeDocument relationship are valid;
- `word/document.xml` contains a Word document/body;
- no `vbaProject.bin`, embedded payloads, or external OOXML relationships;
- member count, uncompressed size, and compression ratio remain under Package safety budgets.

Structural validation does not replace visual QA.

## Failure/degradation

If DOCX creation or QA cannot pass:

- in `MARKDOWN_AND_DOCX`, keep Markdown in `delivered_formats`, mark DOCX failed/unavailable, and continue packaging Markdown;
- in `DOCX`-only mode, report that no final DOCX delivery was produced;
- never package an unverified DOCX as final.

The Package gate rejects any unsafe external relationship in OOXML.
