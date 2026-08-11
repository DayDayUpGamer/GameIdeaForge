# DOCX Renderer Contract

DOCX is optional and follows `rules/docx-export.md`.

Input is the finalized normalized IdeaCollection. Output is `game-idea.docx`.

A DOCX enters `delivered_formats` only after:

- creation;
- page render + visual inspection;
- `qa_status=PASS`;
- `qa_sha256` recorded for the exact approved file;
- Package OOXML/security checks pass.

If combined export was requested and DOCX fails, Markdown may still be the sole delivered format.

DOCX readiness requires render-and-visual-inspection QA before packaging.
