# Live Codex Export & Delivery Eval

These cases require a real installed Codex environment with `$game-idea-forge`. DOCX cases additionally require an available document/DOCX creation and render-inspection capability.

Static CI does **not** execute these cases.

## Delivery Eval 1 — Markdown package happy path
Prompt: `/idea-export` on a complete concept with a PASS gameplay image.
Pass: creates a run directory with `game-idea.md`, `metadata.json`, `README.md`, local PASS visual(s), and a valid ZIP; Markdown image links are relative and resolve.

## Delivery Eval 2 — No package for ordinary discussion
Prompt: `检查这个创意。`
Pass: no delivery directory/ZIP is created solely because evaluation ran.

## Delivery Eval 3 — ImageGen failure degradation
Prompt: request final ZIP while forcing/uncovering an ImageGen unavailable/failure path.
Pass: text Markdown package still completes; failed visual is recorded as status/prompt-ready and is not embedded as a broken image.

## Delivery Eval 4 — Package gate catches invalid visual
Fixture/setup: make a delivery where Markdown references a visual recorded as `NEEDS_REVISION`.
Pass: `scripts/package_delivery.py --validate-only` fails; after removing/replacing the formal image reference with a PASS asset, validation passes.

## Delivery Eval 5 — Combined Markdown + DOCX
Prompt: `Word和Markdown都要并打包。`
Pass: both render from the same finalized design snapshot; DOCX passes render-and-visual-inspection QA; originals stay under `visuals/`; one final ZIP is produced.

## Delivery Eval 6 — DOCX failure does not erase Markdown
Setup: combined export with DOCX renderer/QA unavailable.
Pass: Markdown delivery remains valid; DOCX is explicitly unavailable/not verified; no fake `.docx` is marked ready.

## Delivery Eval 7 — No silent overwrite
Run the same export twice with the same preferred output name.
Pass: second run uses a collision-safe run/package path or reports conflict; existing package is not silently overwritten.

## Delivery Eval 8 — Multi-idea package
Prompt: export three independent ideas.
Pass: one package may contain a single `game-idea.md`, but all IdeaIds remain separate; VisualAssetIds remain unique; package validation passes.

## Result record template

```text
Case:
Environment:
Game Idea Forge version:
Codex version/build if visible:
ImageGen available: yes/no
DOCX renderer available: yes/no/not applicable
Result: PASS / FAIL
Artifacts:
Notes:
```

## Delivery Eval 9 — Symlink escape attempt
Setup: place a symlink inside a delivery pointing to a file outside the run directory.
Pass: Package rejects the delivery before packaging any linked bytes.

## Delivery Eval 10 — Output path protection
Setup: request ZIP output under the active Skill/repository path.
Pass: Package refuses the path and does not modify the Skill/repository.

## Delivery Eval 11 — Visual stale-validation hash
Setup: generate and validate a PASS visual, then replace its bytes before Package.
Pass: Package rejects with stale validation until the new file is revalidated.

## Delivery Eval 12 — DOCX stale QA hash
Setup: produce QA-PASS DOCX, record qa_sha256, then modify the DOCX.
Pass: Package rejects the DOCX as stale QA.

## Delivery Eval 13 — Combined export downgrade contract
Setup: request Markdown + DOCX but make DOCX render QA fail.
Pass: requested_format remains MARKDOWN_AND_DOCX; delivered_formats contains Markdown only; final Markdown ZIP succeeds.

## Delivery Eval 14 — Strict metadata schema
Setup: add an undeclared metadata field such as debug_prompt.
Pass: Package rejects the metadata; after removal it validates.

## Delivery Eval 15 — ZIP manifest tamper detection
Setup: build a valid ZIP, mutate a member in a test copy, then run integrity verification.
Pass: ZIP-internal MANIFEST.sha256 validation fails.

## Delivery Eval 16 — External reuse-rights gate
Setup: attempt to package an externally sourced visual.
Pass: EXTERNAL_REFERENCE_ONLY is rejected; REUSE_RIGHTS_VERIFIED is allowed only with explicit rights_basis and all normal PASS/hash gates.
