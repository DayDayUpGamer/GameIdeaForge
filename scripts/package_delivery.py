#!/usr/bin/env python3
"""Validate and package a Game Idea Forge delivery directory.

Runtime uses only the Python standard library. The package gate is intentionally
strict: only declared delivery artifacts are accepted, symlinks are rejected,
QA statuses are bound to file hashes, and ZIP contents are re-verified against
MANIFEST.sha256 after creation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile

SKILL_ROOT = Path(__file__).resolve().parents[1]
VERSION = (SKILL_ROOT / "VERSION").read_text(encoding="utf-8").strip()
SCHEMA_VERSION = 1
REQUESTED_FORMATS = {"MARKDOWN_PACKAGE", "DOCX", "MARKDOWN_AND_DOCX"}
DELIVERED_FORMATS = {"MARKDOWN_PACKAGE", "DOCX"}
DESIGN_STATUSES = {"SOURCE_CONFIRMED", "AI_DESIGN_PROPOSAL", "CONFIRMED_AI_PROPOSAL", "MIXED"}
VALIDATION_STATUSES = {"PASS", "NEEDS_REVISION", "NOT_VALIDATED", "N/A"}
DELIVERY_STATUSES = {"PACKAGED", "NOT_MATERIALIZED", "STATUS_ONLY"}
ARTIFACT_STATUSES = {"READY", "NOT_REQUESTED", "FAILED", "UNAVAILABLE"}
DOCX_QA_STATUSES = {"PASS", "FAIL", "NOT_RUN", None}
REFERENCE_STATUSES = {"ORIGINAL_GENERATED", "EXTERNAL_REFERENCE_ONLY", "REUSE_RIGHTS_VERIFIED", "NONE"}
RIGHTS_BASES = {"USER_AUTHORIZED", "LICENSE_VERIFIED", "PUBLIC_DOMAIN", "OWNED_ASSET"}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}
RUN_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$")
CANONICAL_IMAGE_RE = re.compile(r"!\[[^\]\r\n]*\]\((visuals/[A-Za-z0-9._/-]+)\)")
HTML_IMAGE_RE = re.compile(r"<\s*img\b", re.I)
REF_IMAGE_RE = re.compile(r"!\[[^\]]*\]\[[^\]]*\]")
MAX_FILE_BYTES = 100 * 1024 * 1024
MAX_TOTAL_BYTES = 500 * 1024 * 1024
MAX_VISUAL_COUNT = 100
DOCX_MAX_MEMBERS = 2000
DOCX_MAX_UNCOMPRESSED = 200 * 1024 * 1024
DOCX_MAX_COMPRESSION_RATIO = 200.0


class DeliveryError(RuntimeError):
    pass


def _is_within(path: Path, parent: Path) -> bool:
    try:
        path.relative_to(parent)
        return True
    except ValueError:
        return False


def _raw_resolve(path: Path) -> Path:
    return path.expanduser().resolve(strict=False)


def _safe_rel(raw: str, *, require_visuals: bool = False) -> Path:
    raw = str(raw).strip()
    if not raw or any(c in raw for c in ('"', "'", "\n", "\r", "\t", " ")):
        raise DeliveryError(f"unsupported or empty relative path: {raw!r}")
    if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", raw):
        raise DeliveryError(f"external/absolute path is not package-local: {raw}")
    p = Path(PurePosixPath(raw))
    if p.is_absolute() or ".." in p.parts or "." in p.parts:
        raise DeliveryError(f"unsafe relative path: {raw}")
    if require_visuals and (not p.parts or p.parts[0] != "visuals"):
        raise DeliveryError(f"visual asset must be under visuals/: {raw}")
    return p


def _read_file_nofollow(path: Path, max_bytes: int | None = None) -> bytes:
    flags = os.O_RDONLY
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    try:
        fd = os.open(path, flags)
    except OSError as exc:
        raise DeliveryError(f"cannot securely open file {path}: {exc}") from exc
    try:
        st = os.fstat(fd)
        if not stat.S_ISREG(st.st_mode):
            raise DeliveryError(f"delivery entry is not a regular file: {path}")
        if max_bytes is not None and st.st_size > max_bytes:
            raise DeliveryError(f"file exceeds size budget ({max_bytes} bytes): {path}")
        chunks: list[bytes] = []
        total = 0
        while True:
            chunk = os.read(fd, 1024 * 1024)
            if not chunk:
                break
            total += len(chunk)
            if max_bytes is not None and total > max_bytes:
                raise DeliveryError(f"file exceeds size budget ({max_bytes} bytes): {path}")
            chunks.append(chunk)
        return b"".join(chunks)
    finally:
        os.close(fd)



def _read_prefix_nofollow(path: Path, count: int) -> bytes:
    flags = os.O_RDONLY
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    try:
        fd = os.open(path, flags)
    except OSError as exc:
        raise DeliveryError(f"cannot securely open file {path}: {exc}") from exc
    try:
        st = os.fstat(fd)
        if not stat.S_ISREG(st.st_mode):
            raise DeliveryError(f"delivery entry is not a regular file: {path}")
        return os.read(fd, count)
    finally:
        os.close(fd)

def sha256_file(path: Path) -> str:
    return hashlib.sha256(_read_file_nofollow(path, MAX_FILE_BYTES)).hexdigest()


def validate_no_symlinks(root: Path) -> None:
    if root.is_symlink():
        raise DeliveryError("delivery root must not be a symlink")
    for base, dirs, files in os.walk(root, followlinks=False):
        b = Path(base)
        for name in dirs + files:
            p = b / name
            if p.is_symlink():
                raise DeliveryError(f"symlink is not allowed in delivery: {p.relative_to(root)}")


def _strict_keys(obj: dict, allowed: set[str], required: set[str], label: str) -> None:
    missing = required - set(obj)
    extra = set(obj) - allowed
    if missing:
        raise DeliveryError(f"{label} missing required fields: {sorted(missing)}")
    if extra:
        raise DeliveryError(f"{label} has unsupported fields: {sorted(extra)}")


def validate_metadata_contract(data: dict) -> None:
    if not isinstance(data, dict):
        raise DeliveryError("metadata root must be an object")
    _strict_keys(data, {"schema_version", "generator", "run_id", "export", "artifacts", "ideas", "extensions"}, {"schema_version", "generator", "run_id", "export", "artifacts", "ideas"}, "metadata")
    if data["schema_version"] != SCHEMA_VERSION:
        raise DeliveryError(f"metadata schema_version must be {SCHEMA_VERSION}")
    gen = data["generator"]
    if not isinstance(gen, dict):
        raise DeliveryError("generator must be an object")
    _strict_keys(gen, {"skill", "version"}, {"skill", "version"}, "generator")
    if gen["skill"] != "game-idea-forge" or gen["version"] != VERSION:
        raise DeliveryError(f"generator must identify game-idea-forge {VERSION}")
    run_id = data["run_id"]
    if not isinstance(run_id, str) or not RUN_ID_RE.fullmatch(run_id):
        raise DeliveryError("run_id contains unsupported filesystem characters")
    export = data["export"]
    if not isinstance(export, dict):
        raise DeliveryError("export must be an object")
    _strict_keys(export, {"requested_format", "delivered_formats"}, {"requested_format", "delivered_formats"}, "export")
    if export["requested_format"] not in REQUESTED_FORMATS:
        raise DeliveryError("invalid export.requested_format")
    delivered = export["delivered_formats"]
    if not isinstance(delivered, list) or len(delivered) != len(set(delivered)) or any(x not in DELIVERED_FORMATS for x in delivered):
        raise DeliveryError("export.delivered_formats must be a unique list of supported delivered formats")
    if export["requested_format"] == "MARKDOWN_PACKAGE" and delivered != ["MARKDOWN_PACKAGE"]:
        raise DeliveryError("MARKDOWN_PACKAGE request must deliver MARKDOWN_PACKAGE")
    if export["requested_format"] == "DOCX" and delivered not in (["DOCX"], []):
        raise DeliveryError("DOCX request may deliver DOCX or nothing on failure")
    if export["requested_format"] == "MARKDOWN_AND_DOCX" and "MARKDOWN_PACKAGE" not in delivered:
        raise DeliveryError("combined export must retain Markdown even if DOCX fails")
    artifacts = data["artifacts"]
    if not isinstance(artifacts, dict):
        raise DeliveryError("artifacts must be an object")
    _strict_keys(artifacts, {"markdown", "docx"}, {"markdown", "docx"}, "artifacts")
    for name in ("markdown", "docx"):
        a = artifacts[name]
        if not isinstance(a, dict):
            raise DeliveryError(f"artifacts.{name} must be an object")
        allowed = {"status", "file", "qa_status", "qa_sha256", "error"} if name == "docx" else {"status", "file", "error"}
        _strict_keys(a, allowed, {"status"}, f"artifacts.{name}")
        if a.get("status") not in ARTIFACT_STATUSES:
            raise DeliveryError(f"invalid artifacts.{name}.status")
        if name == "docx" and a.get("qa_status") not in DOCX_QA_STATUSES:
            raise DeliveryError("invalid artifacts.docx.qa_status")
    ideas = data["ideas"]
    if not isinstance(ideas, list) or not ideas:
        raise DeliveryError("ideas must be a non-empty list")
    seen_ideas: set[str] = set()
    seen_assets: set[str] = set()
    seen_files: set[str] = set()
    visual_count = 0
    for idx, idea in enumerate(ideas):
        if not isinstance(idea, dict):
            raise DeliveryError(f"ideas[{idx}] must be an object")
        _strict_keys(idea, {"idea_id", "name", "design_status", "visual_assets", "extensions"}, {"idea_id", "name", "design_status", "visual_assets"}, f"ideas[{idx}]")
        iid = idea["idea_id"]
        if not isinstance(iid, str) or not iid or iid in seen_ideas:
            raise DeliveryError(f"duplicate or invalid IdeaId: {iid!r}")
        seen_ideas.add(iid)
        if idea["design_status"] not in DESIGN_STATUSES:
            raise DeliveryError(f"invalid design_status for {iid}")
        assets = idea["visual_assets"]
        if not isinstance(assets, list):
            raise DeliveryError(f"visual_assets under {iid} must be a list")
        visual_count += len(assets)
        if visual_count > MAX_VISUAL_COUNT:
            raise DeliveryError(f"visual asset count exceeds budget ({MAX_VISUAL_COUNT})")
        for j, asset in enumerate(assets):
            if not isinstance(asset, dict):
                raise DeliveryError(f"visual asset {iid}[{j}] must be an object")
            allowed = {"id", "type", "file", "generation_status", "validation_status", "validated_sha256", "delivery_status", "reference_status", "rights_basis", "source_url", "license", "extensions"}
            required = {"id", "type", "file", "generation_status", "validation_status", "validated_sha256", "delivery_status", "reference_status", "rights_basis", "source_url", "license"}
            _strict_keys(asset, allowed, required, f"visual asset {iid}[{j}]")
            aid = asset["id"]
            if not isinstance(aid, str) or not aid or aid in seen_assets:
                raise DeliveryError(f"duplicate or invalid VisualAssetId: {aid!r}")
            seen_assets.add(aid)
            if asset["validation_status"] not in VALIDATION_STATUSES or asset["delivery_status"] not in DELIVERY_STATUSES or asset["reference_status"] not in REFERENCE_STATUSES:
                raise DeliveryError(f"invalid status on visual asset {aid}")
            file_value = asset["file"]
            if file_value is not None:
                rel = _safe_rel(file_value, require_visuals=True).as_posix()
                if rel in seen_files:
                    raise DeliveryError(f"duplicate visual file in metadata: {rel}")
                seen_files.add(rel)
            if asset["delivery_status"] == "PACKAGED":
                if asset["validation_status"] != "PASS" or not file_value or not asset["validated_sha256"]:
                    raise DeliveryError(f"PACKAGED visual must be PASS and hash-bound: {aid}")
                if asset["reference_status"] == "EXTERNAL_REFERENCE_ONLY":
                    raise DeliveryError(f"external reference-only visual cannot be packaged: {aid}")
                if asset["reference_status"] == "REUSE_RIGHTS_VERIFIED" and asset["rights_basis"] not in RIGHTS_BASES:
                    raise DeliveryError(f"reuse-rights visual requires rights_basis: {aid}")
            else:
                if file_value is not None:
                    raise DeliveryError(f"non-PACKAGED visual must not carry a file into formal delivery: {aid}")
            if asset["reference_status"] == "REUSE_RIGHTS_VERIFIED" and asset["rights_basis"] not in RIGHTS_BASES:
                raise DeliveryError(f"REUSE_RIGHTS_VERIFIED requires rights_basis: {aid}")


def load_metadata(root: Path) -> dict:
    path = root / "metadata.json"
    if not path.is_file() or path.is_symlink():
        raise DeliveryError("metadata.json is required and must be a regular file")
    try:
        data = json.loads(_read_file_nofollow(path, MAX_FILE_BYTES).decode("utf-8"))
    except DeliveryError:
        raise
    except Exception as exc:
        raise DeliveryError(f"invalid metadata.json: {exc}") from exc
    validate_metadata_contract(data)
    if data["run_id"] != root.name:
        raise DeliveryError(f"run_id must equal delivery directory name: {data['run_id']!r} != {root.name!r}")
    return data


def _image_magic_ok(path: Path) -> bool:
    head = _read_prefix_nofollow(path, 16)
    suffix = path.suffix.lower()
    if suffix == ".png":
        return head.startswith(b"\x89PNG\r\n\x1a\n")
    if suffix in {".jpg", ".jpeg"}:
        return head.startswith(b"\xff\xd8\xff")
    if suffix == ".webp":
        return len(head) >= 12 and head[:4] == b"RIFF" and head[8:12] == b"WEBP"
    return False


def validate_visual_file(root: Path, asset: dict) -> None:
    if asset["delivery_status"] != "PACKAGED":
        return
    rel = _safe_rel(asset["file"], require_visuals=True)
    path = root / rel
    if not path.is_file() or path.is_symlink():
        raise DeliveryError(f"packaged visual file missing or unsafe: {rel.as_posix()}")
    if path.suffix.lower() not in IMAGE_EXTS or not _image_magic_ok(path):
        raise DeliveryError(f"visual file is not a valid supported image: {rel.as_posix()}")
    actual = sha256_file(path)
    if actual != asset["validated_sha256"]:
        raise DeliveryError(f"VALIDATION_STALE for visual {asset['id']}: file hash no longer matches PASS validation")


def _docx_relationships_safe(zf: zipfile.ZipFile) -> None:
    rel_ns = "http://schemas.openxmlformats.org/package/2006/relationships"
    for name in zf.namelist():
        if not name.endswith(".rels"):
            continue
        root = ET.fromstring(zf.read(name))
        for rel in root.findall(f"{{{rel_ns}}}Relationship"):
            if rel.attrib.get("TargetMode") == "External":
                raise DeliveryError(f"DOCX contains external relationship: {name}")


def validate_docx_file(path: Path, expected_sha256: str) -> None:
    if not path.is_file() or path.is_symlink():
        raise DeliveryError("game-idea.docx is missing or unsafe")
    if sha256_file(path) != expected_sha256:
        raise DeliveryError("DOCX_VALIDATION_STALE: game-idea.docx no longer matches the QA-approved hash")
    try:
        with zipfile.ZipFile(path, "r") as zf:
            infos = zf.infolist()
            if len(infos) > DOCX_MAX_MEMBERS:
                raise DeliveryError("DOCX member count exceeds safety budget")
            total_uncompressed = 0
            for info in infos:
                p = PurePosixPath(info.filename)
                if p.is_absolute() or ".." in p.parts:
                    raise DeliveryError(f"unsafe DOCX member path: {info.filename}")
                total_uncompressed += info.file_size
                if total_uncompressed > DOCX_MAX_UNCOMPRESSED:
                    raise DeliveryError("DOCX uncompressed size exceeds safety budget")
                if info.file_size > 0 and info.compress_size > 0 and info.file_size / info.compress_size > DOCX_MAX_COMPRESSION_RATIO:
                    raise DeliveryError(f"DOCX member compression ratio is suspicious: {info.filename}")
                if info.filename.lower().endswith("vbaproject.bin") or "/embeddings/" in info.filename.lower():
                    raise DeliveryError(f"DOCX active/embedded content is not allowed: {info.filename}")
            required = {"[Content_Types].xml", "_rels/.rels", "word/document.xml"}
            if not required.issubset(set(zf.namelist())):
                raise DeliveryError("DOCX is missing required OOXML members")
            cts = ET.fromstring(zf.read("[Content_Types].xml"))
            ct_ns = "http://schemas.openxmlformats.org/package/2006/content-types"
            overrides = {x.attrib.get("PartName"): x.attrib.get("ContentType") for x in cts.findall(f"{{{ct_ns}}}Override")}
            expected_ct = "application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"
            if overrides.get("/word/document.xml") != expected_ct:
                raise DeliveryError("DOCX content types do not declare a valid main Word document")
            rels = ET.fromstring(zf.read("_rels/.rels"))
            rel_ns = "http://schemas.openxmlformats.org/package/2006/relationships"
            ok_rel = any(r.attrib.get("Type", "").endswith("/officeDocument") and r.attrib.get("Target") == "word/document.xml" for r in rels.findall(f"{{{rel_ns}}}Relationship"))
            if not ok_rel:
                raise DeliveryError("DOCX root relationships do not target word/document.xml")
            doc = ET.fromstring(zf.read("word/document.xml"))
            w_ns = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
            if doc.tag != f"{{{w_ns}}}document" or doc.find(f"{{{w_ns}}}body") is None:
                raise DeliveryError("DOCX word/document.xml is not a valid Word document body")
            _docx_relationships_safe(zf)
            if zf.testzip() is not None:
                raise DeliveryError("DOCX ZIP CRC validation failed")
    except DeliveryError:
        raise
    except (zipfile.BadZipFile, ET.ParseError, KeyError) as exc:
        raise DeliveryError(f"invalid DOCX/OOXML structure: {exc}") from exc


def asset_records(metadata: dict) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for idea in metadata["ideas"]:
        for asset in idea["visual_assets"]:
            if asset["delivery_status"] == "PACKAGED":
                out[PurePosixPath(asset["file"]).as_posix()] = asset
    return out


def allowed_files(metadata: dict) -> set[str]:
    allowed = {"README.md", "metadata.json"}
    delivered = set(metadata["export"]["delivered_formats"])
    if "MARKDOWN_PACKAGE" in delivered:
        allowed.add("game-idea.md")
    if "DOCX" in delivered:
        allowed.add("game-idea.docx")
    for rel in asset_records(metadata):
        allowed.add(rel)
    return allowed


def validate_markdown_images(root: Path, metadata: dict) -> None:
    if "MARKDOWN_PACKAGE" not in metadata["export"]["delivered_formats"]:
        return
    md_path = root / "game-idea.md"
    text = _read_file_nofollow(md_path, MAX_FILE_BYTES).decode("utf-8")
    if HTML_IMAGE_RE.search(text) or REF_IMAGE_RE.search(text):
        raise DeliveryError("formal Markdown permits only canonical local image syntax ![alt](visuals/file.ext)")
    matches = list(CANONICAL_IMAGE_RE.finditer(text))
    if text.count("![") != len(matches):
        raise DeliveryError("formal Markdown contains unsupported image syntax, title, whitespace path, or external image")
    records = asset_records(metadata)
    for m in matches:
        rel = PurePosixPath(m.group(1)).as_posix()
        if rel not in records:
            raise DeliveryError(f"Markdown image is not a packaged PASS metadata asset: {rel}")
        if not (root / Path(rel)).is_file():
            raise DeliveryError(f"broken Markdown image reference: {rel}")


def validate_documents(root: Path, metadata: dict) -> None:
    if not (root / "README.md").is_file():
        raise DeliveryError("README.md is required")
    delivered = set(metadata["export"]["delivered_formats"])
    md_meta = metadata["artifacts"]["markdown"]
    docx_meta = metadata["artifacts"]["docx"]
    if "MARKDOWN_PACKAGE" in delivered:
        if md_meta.get("status") != "READY" or md_meta.get("file") != "game-idea.md" or not (root / "game-idea.md").is_file():
            raise DeliveryError("delivered Markdown must be READY at game-idea.md")
    elif md_meta.get("status") == "READY":
        raise DeliveryError("Markdown cannot be READY when it is not in delivered_formats")
    if "DOCX" in delivered:
        if docx_meta.get("status") != "READY" or docx_meta.get("file") != "game-idea.docx" or docx_meta.get("qa_status") != "PASS" or not docx_meta.get("qa_sha256"):
            raise DeliveryError("delivered DOCX requires READY + qa_status PASS + qa_sha256")
        validate_docx_file(root / "game-idea.docx", docx_meta["qa_sha256"])
    elif docx_meta.get("status") == "READY":
        raise DeliveryError("DOCX cannot be READY when it is not in delivered_formats")


def _file_tree(root: Path) -> set[str]:
    out: set[str] = set()
    total = 0
    for base, dirs, files in os.walk(root, followlinks=False):
        b = Path(base)
        for d in dirs:
            p = b / d
            if p.is_symlink():
                raise DeliveryError(f"symlink is not allowed in delivery: {p.relative_to(root)}")
        for name in files:
            p = b / name
            if p.is_symlink():
                raise DeliveryError(f"symlink is not allowed in delivery: {p.relative_to(root)}")
            rel = p.relative_to(root).as_posix()
            if rel == "MANIFEST.sha256":
                continue
            size = p.stat().st_size
            if size > MAX_FILE_BYTES:
                raise DeliveryError(f"file exceeds per-file delivery budget: {rel}")
            total += size
            if total > MAX_TOTAL_BYTES:
                raise DeliveryError("delivery total size exceeds budget")
            out.add(rel)
    return out


def manifest_text(root: Path, files: set[str]) -> str:
    lines = []
    for rel in sorted(files):
        lines.append(f"{sha256_file(root / Path(rel))}  {rel}")
    return "\n".join(lines) + "\n"


def verify_manifest_file(root: Path, expected_files: set[str]) -> None:
    path = root / "MANIFEST.sha256"
    if not path.exists():
        return
    if path.is_symlink() or not path.is_file():
        raise DeliveryError("MANIFEST.sha256 must be a regular file")
    actual = _read_file_nofollow(path, MAX_FILE_BYTES).decode("utf-8")
    expected = manifest_text(root, expected_files)
    if actual != expected:
        raise DeliveryError("MANIFEST.sha256 is stale or does not match delivery contents")


def validate_delivery(source: Path, *, verify_manifest: bool = True) -> dict:
    if source.is_symlink():
        raise DeliveryError("delivery source must not be a symlink")
    root = source.expanduser().resolve(strict=True)
    if not root.is_dir():
        raise DeliveryError(f"delivery source is not a directory: {root}")
    if _is_within(root, SKILL_ROOT):
        raise DeliveryError("delivery source must be outside the installed Skill/repository directory")
    validate_no_symlinks(root)
    metadata = load_metadata(root)
    validate_documents(root, metadata)
    for idea in metadata["ideas"]:
        for asset in idea["visual_assets"]:
            validate_visual_file(root, asset)
    validate_markdown_images(root, metadata)
    actual_files = _file_tree(root)
    expected_files = allowed_files(metadata)
    extra = actual_files - expected_files
    missing = expected_files - actual_files
    if extra:
        raise DeliveryError(f"delivery contains files outside strict whitelist: {sorted(extra)}")
    if missing:
        raise DeliveryError(f"delivery is missing declared files: {sorted(missing)}")
    if verify_manifest:
        verify_manifest_file(root, expected_files)
    return metadata


def validate_output_path(source_root: Path, output: Path, force: bool) -> Path:
    if output.suffix.lower() != ".zip":
        raise DeliveryError("output path must end with .zip")
    if output.is_symlink():
        raise DeliveryError("output ZIP path must not be a symlink")
    resolved = _raw_resolve(output)
    parent = resolved.parent
    if _is_within(resolved, source_root) or resolved == source_root:
        raise DeliveryError("output ZIP must be outside the delivery source directory")
    if _is_within(resolved, SKILL_ROOT) or resolved == SKILL_ROOT:
        raise DeliveryError("output ZIP must not be written inside the installed Skill/repository directory")
    # Resolve existing parent symlinks before creating directories.
    nearest = parent
    while not nearest.exists() and nearest != nearest.parent:
        nearest = nearest.parent
    if nearest.is_symlink() or _is_within(nearest.resolve(), SKILL_ROOT) or _is_within(nearest.resolve(), source_root):
        raise DeliveryError("output path resolves through a protected source/Skill directory")
    if resolved.exists() and not force:
        raise DeliveryError(f"output ZIP already exists (use --force to replace): {resolved}")
    if resolved.exists() and resolved.is_dir():
        raise DeliveryError("output ZIP path points to a directory")
    return resolved


def _copy_file_secure(src: Path, dst: Path) -> None:
    data = _read_file_nofollow(src, MAX_FILE_BYTES)
    dst.parent.mkdir(parents=True, exist_ok=True)
    with dst.open("xb") as f:
        f.write(data)


def _verify_zip_manifest(zip_path: Path, run_id: str, expected_rel_files: set[str]) -> None:
    with zipfile.ZipFile(zip_path, "r") as zf:
        if zf.testzip() is not None:
            raise DeliveryError("ZIP CRC validation failed")
        file_names = {n for n in zf.namelist() if not n.endswith("/")}
        expected_names = {f"{run_id}/{rel}" for rel in expected_rel_files | {"MANIFEST.sha256"}}
        if file_names != expected_names:
            raise DeliveryError("ZIP members do not match strict delivery whitelist")
        manifest_raw = zf.read(f"{run_id}/MANIFEST.sha256").decode("utf-8")
        entries: dict[str, str] = {}
        for line in manifest_raw.splitlines():
            m = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
            if not m:
                raise DeliveryError("invalid MANIFEST.sha256 syntax inside ZIP")
            entries[m.group(2)] = m.group(1)
        if set(entries) != expected_rel_files:
            raise DeliveryError("ZIP manifest file list does not match package")
        for rel, digest in entries.items():
            actual = hashlib.sha256(zf.read(f"{run_id}/{rel}")).hexdigest()
            if actual != digest:
                raise DeliveryError(f"ZIP manifest hash mismatch for {rel}")


def build_zip(source: Path, output: Path, force: bool) -> None:
    if source.is_symlink():
        raise DeliveryError("delivery source must not be a symlink")
    root = source.expanduser().resolve(strict=True)
    metadata = validate_delivery(root, verify_manifest=False)
    if not metadata["export"]["delivered_formats"]:
        raise DeliveryError("cannot build a final ZIP when no delivery format passed its gate")
    output = validate_output_path(root, output, force)
    files = allowed_files(metadata)
    with tempfile.TemporaryDirectory(prefix="game-idea-forge-staging-") as td:
        stage_parent = Path(td)
        stage = stage_parent / metadata["run_id"]
        stage.mkdir()
        for rel in sorted(files):
            _copy_file_secure(root / Path(rel), stage / Path(rel))
        manifest = manifest_text(stage, files)
        (stage / "MANIFEST.sha256").write_text(manifest, encoding="utf-8", newline="\n")
        # Revalidate the immutable snapshot including the fresh manifest. It is outside SKILL_ROOT.
        validate_delivery(stage, verify_manifest=True)
        output.parent.mkdir(parents=True, exist_ok=True)
        tmp_out = output.with_name(output.name + ".tmp")
        if tmp_out.exists():
            tmp_out.unlink()
        try:
            with zipfile.ZipFile(tmp_out, "w", compression=zipfile.ZIP_DEFLATED) as zf:
                for p in sorted(stage.rglob("*")):
                    if p.is_file():
                        zf.write(p, f"{metadata['run_id']}/{p.relative_to(stage).as_posix()}")
            _verify_zip_manifest(tmp_out, metadata["run_id"], files)
            if output.exists():
                if not force:
                    raise DeliveryError(f"output ZIP already exists: {output}")
                output.unlink()
            tmp_out.replace(output)
        finally:
            if tmp_out.exists():
                tmp_out.unlink()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="exported delivery directory")
    parser.add_argument("--output", type=Path, help="output ZIP path")
    parser.add_argument("--validate-only", action="store_true")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    try:
        metadata = validate_delivery(args.source, verify_manifest=True)
        if args.validate_only:
            print("PASS")
            print(f"requested_format: {metadata['export']['requested_format']}")
            print(f"delivered_formats: {','.join(metadata['export']['delivered_formats'])}")
            return
        if not args.output:
            raise DeliveryError("--output is required unless --validate-only is used")
        build_zip(args.source, args.output, args.force)
        print("PASS")
        print(f"built: {_raw_resolve(args.output)}")
    except (DeliveryError, FileNotFoundError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
