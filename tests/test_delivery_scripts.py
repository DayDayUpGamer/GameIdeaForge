from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest
import zipfile

import jsonschema

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/package_delivery.py"
SCHEMA = json.loads((ROOT / "schemas/delivery-metadata.schema.json").read_text(encoding="utf-8"))
spec = importlib.util.spec_from_file_location("package_delivery", SCRIPT)
mod = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(mod)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_valid_docx(path: Path) -> None:
    ct = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
</Types>'''
    rels = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>'''
    doc = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body><w:p><w:r><w:t>Game Idea Forge</w:t></w:r></w:p><w:sectPr/></w:body></w:document>'''
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", ct)
        z.writestr("_rels/.rels", rels)
        z.writestr("word/document.xml", doc)


class DeliveryScriptTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="gif-delivery-test-"))
        self.source = self.tmp / "RUN-001"
        shutil.copytree(ROOT / "tests/fixtures/delivery-good", self.source)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def meta(self) -> dict:
        return json.loads((self.source / "metadata.json").read_text(encoding="utf-8"))

    def write_meta(self, data: dict) -> None:
        (self.source / "metadata.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def assertFails(self, fn, *args, **kwargs):
        with self.assertRaises(mod.DeliveryError):
            fn(*args, **kwargs)

    def test_01_good_delivery_validates_and_packages(self):
        meta = mod.validate_delivery(self.source)
        self.assertEqual(meta["export"]["delivered_formats"], ["MARKDOWN_PACKAGE"])
        out = self.tmp / "out.zip"
        mod.build_zip(self.source, out, force=False)
        self.assertTrue(out.is_file())
        with zipfile.ZipFile(out) as zf:
            self.assertIsNone(zf.testzip())
            names = set(zf.namelist())
            self.assertIn("RUN-001/MANIFEST.sha256", names)
            self.assertIn("RUN-001/game-idea.md", names)

    def test_02_duplicate_idea_id_rejected(self):
        d = self.meta(); d["ideas"].append(copy.deepcopy(d["ideas"][0])); self.write_meta(d)
        self.assertFails(mod.validate_delivery, self.source)

    def test_03_duplicate_visual_id_rejected(self):
        d = self.meta(); a = copy.deepcopy(d["ideas"][0]["visual_assets"][0]); a["file"] = None; a["delivery_status"] = "STATUS_ONLY"; a["validation_status"] = "NOT_VALIDATED"; a["validated_sha256"] = None; d["ideas"][0]["visual_assets"].append(a); self.write_meta(d)
        self.assertFails(mod.validate_delivery, self.source)

    def test_04_visual_hash_binding_rejected_when_changed(self):
        p = next((self.source / "visuals").glob("*.png")); p.write_bytes(p.read_bytes() + b"x")
        self.assertFails(mod.validate_delivery, self.source)

    def test_05_fake_png_rejected(self):
        p = next((self.source / "visuals").glob("*.png")); p.write_text("not a png", encoding="utf-8")
        d = self.meta(); d["ideas"][0]["visual_assets"][0]["validated_sha256"] = sha(p); self.write_meta(d)
        self.assertFails(mod.validate_delivery, self.source)

    def test_06_non_pass_visual_must_not_carry_file(self):
        d = self.meta(); a = d["ideas"][0]["visual_assets"][0]; a["validation_status"]="NEEDS_REVISION"; a["delivery_status"]="STATUS_ONLY"; self.write_meta(d)
        self.assertFails(mod.validate_delivery, self.source)

    def test_07_external_reference_only_file_rejected(self):
        d = self.meta(); a=d["ideas"][0]["visual_assets"][0]; a["reference_status"]="EXTERNAL_REFERENCE_ONLY"; self.write_meta(d)
        self.assertFails(mod.validate_delivery, self.source)

    def test_08_reuse_rights_requires_basis(self):
        d=self.meta(); a=d["ideas"][0]["visual_assets"][0]; a["reference_status"]="REUSE_RIGHTS_VERIFIED"; a["rights_basis"]=None; self.write_meta(d)
        self.assertFails(mod.validate_delivery, self.source)

    def test_09_html_image_rejected(self):
        (self.source/"game-idea.md").write_text('<img src="https://example.com/a.png">', encoding="utf-8")
        self.assertFails(mod.validate_delivery, self.source)

    def test_10_markdown_image_title_rejected_by_contract(self):
        p=next((self.source/"visuals").glob("*.png")); rel=p.relative_to(self.source).as_posix()
        (self.source/"game-idea.md").write_text(f'![x]({rel} "title")', encoding="utf-8")
        self.assertFails(mod.validate_delivery, self.source)

    def test_11_broken_markdown_image_rejected(self):
        next((self.source/"visuals").glob("*.png")).unlink()
        self.assertFails(mod.validate_delivery, self.source)

    def test_12_extra_credentials_file_rejected(self):
        (self.source/"credentials.txt").write_text("secret=abc", encoding="utf-8")
        self.assertFails(mod.validate_delivery, self.source)

    def test_13_missing_run_id_rejected(self):
        d=self.meta(); del d["run_id"]; self.write_meta(d)
        self.assertFails(mod.validate_delivery, self.source)

    def test_14_run_id_must_match_directory(self):
        d=self.meta(); d["run_id"]="OTHER"; self.write_meta(d)
        self.assertFails(mod.validate_delivery, self.source)

    def test_15_symlink_file_rejected(self):
        target=self.tmp/"outside.txt"; target.write_text("private", encoding="utf-8")
        (self.source/"extra-link").symlink_to(target)
        self.assertFails(mod.validate_delivery, self.source)

    def test_16_manifest_symlink_rejected(self):
        target=self.tmp/"outside.txt"; target.write_text("private", encoding="utf-8")
        (self.source/"MANIFEST.sha256").symlink_to(target)
        self.assertFails(mod.validate_delivery, self.source)

    def test_17_output_inside_source_rejected(self):
        self.assertFails(mod.build_zip, self.source, self.source/"package.zip", False)

    def test_18_output_non_zip_rejected(self):
        self.assertFails(mod.build_zip, self.source, self.tmp/"output.bin", False)

    def test_19_output_inside_skill_root_rejected(self):
        self.assertFails(mod.build_zip, self.source, ROOT/"should-not-write.zip", True)

    def test_20_no_silent_overwrite(self):
        out=self.tmp/"out.zip"; out.write_bytes(b"old")
        self.assertFails(mod.build_zip, self.source, out, False)

    def test_21_stale_source_manifest_rejected_validate_only_but_rebuild_refreshes(self):
        (self.source/"MANIFEST.sha256").write_text("deadbeef  README.md\n", encoding="utf-8")
        self.assertFails(mod.validate_delivery, self.source, verify_manifest=True)
        out=self.tmp/"out.zip"; mod.build_zip(self.source, out, False); self.assertTrue(out.exists())

    def test_22_zip_manifest_matches_zip_bytes(self):
        out=self.tmp/"out.zip"; mod.build_zip(self.source, out, False)
        with zipfile.ZipFile(out) as z:
            manifest=z.read("RUN-001/MANIFEST.sha256").decode()
            for line in manifest.splitlines():
                digest, rel=line.split("  ",1)
                self.assertEqual(hashlib.sha256(z.read("RUN-001/"+rel)).hexdigest(), digest)

    def test_23_combined_docx_failure_degrades_to_markdown(self):
        d=self.meta(); d["export"]={"requested_format":"MARKDOWN_AND_DOCX","delivered_formats":["MARKDOWN_PACKAGE"]}; d["artifacts"]["docx"]={"status":"FAILED","file":None,"qa_status":"FAIL","qa_sha256":None,"error":"render failed"}; self.write_meta(d)
        mod.validate_delivery(self.source)

    def test_24_fake_docx_rejected_even_if_qa_says_pass(self):
        d=self.meta(); d["export"]={"requested_format":"DOCX","delivered_formats":["DOCX"]}; d["artifacts"]["markdown"]={"status":"NOT_REQUESTED","file":None,"error":None}; (self.source/"game-idea.md").unlink(); docx=self.source/"game-idea.docx"; docx.write_text("not a docx", encoding="utf-8"); d["artifacts"]["docx"]={"status":"READY","file":"game-idea.docx","qa_status":"PASS","qa_sha256":sha(docx),"error":None}; self.write_meta(d)
        self.assertFails(mod.validate_delivery, self.source)

    def test_25_valid_docx_hash_bound_and_accepted(self):
        d=self.meta(); d["export"]={"requested_format":"DOCX","delivered_formats":["DOCX"]}; d["artifacts"]["markdown"]={"status":"NOT_REQUESTED","file":None,"error":None}; (self.source/"game-idea.md").unlink(); docx=self.source/"game-idea.docx"; write_valid_docx(docx); d["artifacts"]["docx"]={"status":"READY","file":"game-idea.docx","qa_status":"PASS","qa_sha256":sha(docx),"error":None}; self.write_meta(d)
        mod.validate_delivery(self.source)

    def test_26_docx_changed_after_qa_rejected(self):
        d=self.meta(); d["export"]={"requested_format":"DOCX","delivered_formats":["DOCX"]}; d["artifacts"]["markdown"]={"status":"NOT_REQUESTED","file":None,"error":None}; (self.source/"game-idea.md").unlink(); docx=self.source/"game-idea.docx"; write_valid_docx(docx); old=sha(docx); d["artifacts"]["docx"]={"status":"READY","file":"game-idea.docx","qa_status":"PASS","qa_sha256":old,"error":None}; self.write_meta(d); docx.write_bytes(docx.read_bytes()+b"x")
        self.assertFails(mod.validate_delivery, self.source)

    def test_27_docx_external_relationship_rejected(self):
        d=self.meta(); d["export"]={"requested_format":"DOCX","delivered_formats":["DOCX"]}; d["artifacts"]["markdown"]={"status":"NOT_REQUESTED","file":None,"error":None}; (self.source/"game-idea.md").unlink(); docx=self.source/"game-idea.docx"; write_valid_docx(docx)
        with zipfile.ZipFile(docx,"a",zipfile.ZIP_DEFLATED) as z:
            z.writestr("word/_rels/document.xml.rels", '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="r1" Type="x" Target="https://example.com" TargetMode="External"/></Relationships>')
        d["artifacts"]["docx"]={"status":"READY","file":"game-idea.docx","qa_status":"PASS","qa_sha256":sha(docx),"error":None}; self.write_meta(d)
        self.assertFails(mod.validate_delivery, self.source)

    def test_28_runtime_and_json_schema_accept_good_metadata(self):
        d=self.meta(); mod.validate_metadata_contract(d); jsonschema.Draft202012Validator(SCHEMA).validate(d)

    def test_29_runtime_and_schema_both_reject_unknown_metadata_field(self):
        d=self.meta(); d["private_notes"]="should not ship"
        self.assertFails(mod.validate_metadata_contract, d)
        with self.assertRaises(jsonschema.ValidationError): jsonschema.Draft202012Validator(SCHEMA).validate(d)

    def test_30_schema_and_runtime_reject_unknown_asset_field(self):
        d=self.meta(); d["ideas"][0]["visual_assets"][0]["debug_prompt"]="x"
        self.assertFails(mod.validate_metadata_contract, d)
        with self.assertRaises(jsonschema.ValidationError): jsonschema.Draft202012Validator(SCHEMA).validate(d)

    def test_31_non_packaged_status_only_visual_allowed_without_file(self):
        d=self.meta(); a=d["ideas"][0]["visual_assets"][0]; (self.source/Path(a["file"])).unlink(); a.update({"file":None,"validation_status":"NOT_VALIDATED","validated_sha256":None,"delivery_status":"STATUS_ONLY"}); (self.source/"game-idea.md").write_text("# no image\n",encoding="utf-8"); self.write_meta(d)
        mod.validate_delivery(self.source)

    def test_32_whitelist_does_not_package_unreferenced_bad_visual(self):
        (self.source/"visuals"/"bad.png").write_bytes(b"not png")
        self.assertFails(mod.validate_delivery, self.source)

    def test_33_manifest_tamper_detected(self):
        out=self.tmp/"out.zip"; mod.build_zip(self.source,out,False)
        tampered=self.tmp/"tampered.zip"
        with zipfile.ZipFile(out,"r") as src, zipfile.ZipFile(tampered,"w",zipfile.ZIP_DEFLATED) as dst:
            for info in src.infolist():
                data = b"tampered" if info.filename == "RUN-001/README.md" else src.read(info.filename)
                dst.writestr(info.filename, data)
        self.assertFails(mod._verify_zip_manifest, tampered, "RUN-001", mod.allowed_files(self.meta()))

    def test_34_file_size_budget_is_enforced(self):
        old = mod.MAX_FILE_BYTES
        try:
            mod.MAX_FILE_BYTES = 32
            self.assertFails(mod.validate_delivery, self.source)
        finally:
            mod.MAX_FILE_BYTES = old

    def test_35_total_size_budget_is_enforced(self):
        old = mod.MAX_TOTAL_BYTES
        try:
            mod.MAX_TOTAL_BYTES = 64
            self.assertFails(mod.validate_delivery, self.source)
        finally:
            mod.MAX_TOTAL_BYTES = old

    def test_36_source_inside_skill_root_rejected(self):
        local = Path(tempfile.mkdtemp(prefix="delivery-under-skill-", dir=ROOT))
        try:
            run = local / "RUN-001"
            shutil.copytree(ROOT / "tests/fixtures/delivery-good", run)
            self.assertFails(mod.validate_delivery, run)
        finally:
            shutil.rmtree(local, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
