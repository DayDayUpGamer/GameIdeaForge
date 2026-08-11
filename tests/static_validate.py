#!/usr/bin/env python3
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []

try:
    import yaml
except Exception as exc:
    print('FAIL')
    print('- PyYAML is required:', exc)
    sys.exit(1)


class UniqueKeyLoader(yaml.SafeLoader):
    pass


def construct_mapping(loader, node, deep=False):
    mapping = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in mapping:
            raise yaml.constructor.ConstructorError(
                'while constructing a mapping', node.start_mark,
                f'found duplicate key: {key!r}', key_node.start_mark
            )
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, construct_mapping)

version = (ROOT / 'VERSION').read_text(encoding='utf-8').strip() if (ROOT / 'VERSION').exists() else ''
m = re.fullmatch(r'(\d+)\.(\d+)\.(\d+)', version)
if not m:
    errors.append(f'VERSION is not semver: {version!r}')
    major = minor = patch = '0'
else:
    major, minor, patch = m.groups()
short_tag = f'v{major}.{minor}'
full_tag = f'v{version}'
release_name = f'game-idea-forge-skill_{short_tag}.zip'
release_url = f'https://github.com/DayDayUpGamer/GameIdeaForge/releases/download/{full_tag}/{release_name}'

required_skill = [
    'SKILL.md', 'README.md', 'VERSION', 'LICENSE', 'PRIVACY.md', 'manifest.txt',
    'schemas/default.md', 'schemas/field-labels.md', 'schemas/compare.md', 'schemas/custom/README.md', 'schemas/delivery-metadata.schema.json',
    'overlays/pve.md', 'overlays/pvp.md', 'overlays/hybrid.md',
    'rules/core.md', 'rules/adoption.md', 'rules/idea-segmentation.md',
    'rules/intermediate-model.md', 'rules/gameplay-check.md',
    'rules/fusion-check.md', 'rules/scoring.md', 'rules/prototype-readiness.md',
    'rules/auto-visual-policy.md', 'rules/visual-status.md', 'rules/visual-provenance.md',
    'rules/visualization-gate.md', 'rules/imagegen-execution.md',
    'rules/gameplay-preview-image.md', 'rules/art-theme-image.md',
    'rules/reference-image-policy.md', 'visuals/visual-pack.md',
    'rules/export-policy.md', 'rules/package-policy.md', 'rules/docx-export.md',
    'exports/markdown-package.md', 'exports/docx.md', 'scripts/package_delivery.py',
    'examples/simple-input.md', 'examples/simple-output.md',
    'examples/hybrid-input.md', 'examples/hybrid-output.md',
    'examples/multi-idea-input.md', 'examples/multi-idea-output.md',
    'examples/visualize-input.md', 'examples/visualize-output.md', 'examples/pitch-pack-output.md',
    'examples/author-input.md', 'examples/author-output.md', 'examples/fork-output.md', 'examples/export-output.md',
    'docs/INSTALL.md',
]
required_repo = [
    'CHANGELOG.md', 'CONTRIBUTING.md', 'CODE_OF_CONDUCT.md', 'SECURITY.md', 'SUPPORT.md',
    '.gitignore', '.gitattributes', '.editorconfig',
    'docs/RELEASING.md', 'docs/GITHUB_SETUP.md', 'scripts/build_skill_zip.py',
    'tests/README.md', 'tests/requirements.txt', 'tests/acceptance-cases.md',
    'tests/acceptance-cases.jsonl', 'tests/live-codex-imagegen-eval.md',
    'tests/live-codex-imagegen-cases.jsonl', 'tests/fixtures/wrong-layout-fixture.png',
    'tests/live-codex-delivery-eval.md', 'tests/live-codex-delivery-cases.jsonl',
    'tests/test_delivery_scripts.py', 'tests/fixtures/delivery-good/README.md',
    'tests/fixtures/delivery-good/game-idea.md', 'tests/fixtures/delivery-good/metadata.json',
    'tests/fixtures/delivery-good/visuals/IDEA-001-VIS-GAMEPLAY-001_gameplay-preview_v001.png',
    'tests/static_validate.py',
    '.github/ISSUE_TEMPLATE/bug_report.yml', '.github/ISSUE_TEMPLATE/feature_request.yml',
    '.github/ISSUE_TEMPLATE/behavior_report.yml', '.github/ISSUE_TEMPLATE/config.yml',
    '.github/pull_request_template.md', '.github/workflows/validate.yml', '.github/dependabot.yml',
]
for rel in required_skill + required_repo:
    if not (ROOT / rel).is_file():
        errors.append(f'missing required file: {rel}')

# Parse repository YAML.
for yaml_path in list((ROOT / '.github').rglob('*.yml')) + list((ROOT / '.github').rglob('*.yaml')):
    try:
        yaml.load(yaml_path.read_text(encoding='utf-8'), Loader=UniqueKeyLoader)
    except Exception as exc:
        errors.append(f'invalid repository YAML {yaml_path.relative_to(ROOT)}: {exc}')

# SKILL frontmatter.
skill_path = ROOT / 'SKILL.md'
skill = skill_path.read_text(encoding='utf-8') if skill_path.exists() else ''
body = skill
frontmatter = None
if not skill.startswith('---\n'):
    errors.append('SKILL.md missing YAML frontmatter start delimiter')
else:
    end = skill.find('\n---\n', 4)
    if end < 0:
        errors.append('SKILL.md missing YAML frontmatter closing delimiter')
    else:
        raw = skill[4:end]
        body = skill[end + 5:]
        try:
            frontmatter = yaml.load(raw, Loader=UniqueKeyLoader)
        except Exception as exc:
            errors.append(f'invalid YAML frontmatter: {exc}')
if isinstance(frontmatter, dict):
    if frontmatter.get('name') != 'game-idea-forge':
        errors.append('frontmatter name must be game-idea-forge')
    desc = frontmatter.get('description')
    if not isinstance(desc, str) or len(desc.strip()) < 40:
        errors.append('frontmatter description must be meaningful')
    if '# Game Idea Forge' not in body:
        errors.append('SKILL.md display heading missing')
elif frontmatter is not None:
    errors.append('frontmatter must be a mapping')
if re.search(r'(?im)^Version\s*:', skill):
    errors.append('SKILL.md must not duplicate VERSION as a version fact')

# Referenced Skill resources.
refs = sorted(set(re.findall(r'`((?:rules|schemas|overlays|visuals|exports)/[A-Za-z0-9_./-]+\.md)`', skill)))
for rel in refs:
    if not (ROOT / rel).is_file():
        errors.append(f'SKILL.md references missing resource: {rel}')

# Default schema canonical IDs and localized label contracts.
canonical_ids = [
    'contributor', 'reference_games', 'one_line_pitch', 'game_type', 'fun_points',
    'core_mechanics', 'controls', 'win_loss', 'progression', 'art_theme', 'social', 'gameplay_preview'
]
default = (ROOT / 'schemas/default.md').read_text(encoding='utf-8') if (ROOT / 'schemas/default.md').exists() else ''
labels = (ROOT / 'schemas/field-labels.md').read_text(encoding='utf-8') if (ROOT / 'schemas/field-labels.md').exists() else ''
pos = -1
for cid in canonical_ids:
    new = default.find(f'`{cid}`', pos + 1)
    if new < 0:
        errors.append(f'default schema canonical field missing/out of order: {cid}')
        break
    pos = new
    if f'| {cid} |' not in labels:
        errors.append(f'field-label map missing canonical id: {cid}')
for label in ['创意提供者', '玩法预览', 'Contributor', 'Gameplay Preview']:
    if label not in labels:
        errors.append(f'localized field label missing: {label}')

# Semantic invariants.
checks = {
    'rules/core.md': ['CONFIRMED_AI_PROPOSAL', 'DESIGN_FORK', 'PROVISIONAL_FORK_DECISION', '/idea-suggest', '/idea-improve', '检查并优化', 'Adopt', 'COMPACT', 'REVIEW', 'DIAGNOSTIC', 'Visualize != ReferenceResearch'],
    'rules/adoption.md': ['CONFIRMED_AI_PROPOSAL', 'ADOPTED_AI_CHANGE', 'IDEA-001-VIS-GAMEPLAY-001', 'whole AI-authored proposal'],
    'rules/intermediate-model.md': ['RunId', 'GapRecords', 'DESIGN_FORK', 'CONFIRMED_AI_PROPOSAL', 'PROVISIONAL_FORK_DECISION', '<IdeaId>-VIS-GAMEPLAY-001', 'validation_status'],
    'rules/auto-visual-policy.md': ['Task-intent policy', 'Exploratory AI Design', 'Eligible, Not Generated', 'collection-level'],
    'rules/visual-status.md': ['Validation status', 'NEEDS_REVISION', 'IMAGEGEN_UNAVAILABLE'],
    'rules/visual-provenance.md': ['Generated Visual != Design Source', 'VisualAssetId', 'CONFIRMED_AI_PROPOSAL'],
    'rules/visualization-gate.md': ['Hard requirements', 'Player Action', 'Visible Feedback', 'AI-suggestion gameplay path'],
    'rules/imagegen-execution.md': ['Dependency preflight', 'Per collection/request', 'maximum `$imagegen` calls per idea', 'never overwrite'],
    'rules/gameplay-preview-image.md': ['<IdeaId>-VIS-GAMEPLAY-001', 'Exploratory AI Design', 'Validation Status'],
    'rules/art-theme-image.md': ['multi-idea AUTO', '<IdeaId>-VIS-ART-###', 'Validation Status'],
    'rules/scoring.md': ['Pre-visual scoring snapshot', 'CONFIRMED_AI_PROPOSAL', 'Generated images cannot increase or decrease these scores'],
    'rules/reference-image-policy.md': ['explicit', 'ReferenceResearch', 'not an automatic'],
    'rules/export-policy.md': ['MARKDOWN_PACKAGE', 'metadata.json', 'Export', 'Package', 'DOCX', 'private reasoning'],
    'rules/package-policy.md': ['scripts/package_delivery.py', 'PASS + PACKAGED', 'strict package whitelist', 'staging snapshot', 'MANIFEST.sha256', 'symlinks'],
    'rules/docx-export.md': ['normalized IdeaCollection', 'visual QA', 'qa_sha256', 'OOXML', 'external relationship'],
    'exports/markdown-package.md': ['game-idea.md', 'relative asset paths', 'validation_status', 'PASS'],
    'exports/docx.md': ['game-idea.docx', 'normalized IdeaCollection', 'render-and-visual-inspection'],
    'visuals/visual-pack.md': ['Validation Status', 'IDEA-001-VIS-GAMEPLAY-001', 'IDEA-001-VIS-ART-001'],
    'schemas/default.md': ['rules/core.md', 'Proposal-status block', 'DESIGN_FORK', '市场验证状态', 'MVP：不包含实时社交', 'IDEA-001-VIS-GAMEPLAY-001', 'English example'],
    'examples/author-output.md': ['AI Design Proposal', '局外：MVP 采用关卡推进 + 新单位解锁', '市场验证状态', 'MVP 不包含实时社交/PVP', 'CONFIRMED_AI_PROPOSAL'],
    'examples/fork-output.md': ['DESIGN_FORK', 'Recommended Working Default', 'PROVISIONAL_FORK_DECISION'],
    'examples/export-output.md': ['Export(MARKDOWN_PACKAGE)', 'metadata.json', 'Validation Status = PASS'],
    'tests/README.md': ['does **not** execute Codex', 'live Codex + ImageGen'],
}
for rel, needles in checks.items():
    text = (ROOT / rel).read_text(encoding='utf-8') if (ROOT / rel).exists() else ''
    for needle in needles:
        if needle.lower() not in text.lower():
            errors.append(f'{rel} missing expected current concept: {needle}')

# Consolidation guard: old always-load split rules must be removed.
for old in ['rules/source-integrity.md', 'rules/gap-resolution.md', 'rules/operations.md', 'rules/routing.md']:
    if (ROOT / old).exists():
        errors.append(f'legacy split core rule still present: {old}')

# Always-loaded context budget (SKILL + core + segmentation + default + labels).
always_load = ['SKILL.md', 'rules/core.md', 'rules/idea-segmentation.md', 'schemas/default.md', 'schemas/field-labels.md']
always_bytes = sum((ROOT / rel).stat().st_size for rel in always_load if (ROOT / rel).exists())
if always_bytes > 36_000:
    errors.append(f'always-loaded rule/schema footprint too large: {always_bytes} bytes > 36000')

# Author-mode anti-regression: designable gaps should not regress to generic pending markers.
author_output = (ROOT / 'examples/author-output.md').read_text(encoding='utf-8') if (ROOT / 'examples/author-output.md').exists() else ''
for bad in ['局外成长 ⚠ 待补充', '可市场化的主题（美术） | ⚠ 待补充', '社交功能/愿景 | ⚠ 待补充']:
    if bad in author_output:
        errors.append(f'author example regressed to generic pending marker: {bad}')

# Fixture sanity.
fixture = ROOT / 'tests/fixtures/wrong-layout-fixture.png'
if fixture.exists() and fixture.stat().st_size < 1000:
    errors.append('wrong-layout fixture unexpectedly small')

# Manifest.
manifest_entries = []
manifest_path = ROOT / 'manifest.txt'
if manifest_path.exists():
    for raw in manifest_path.read_text(encoding='utf-8').splitlines():
        rel = raw.strip()
        if not rel or rel.startswith('#'):
            continue
        manifest_entries.append(rel)
        if Path(rel).is_absolute() or '..' in Path(rel).parts:
            errors.append(f'unsafe manifest entry: {rel}')
        elif not (ROOT / rel).is_file():
            errors.append(f'manifest entry missing: {rel}')
for rel in required_skill:
    if rel not in manifest_entries:
        errors.append(f'installable required file not in manifest: {rel}')
if len(manifest_entries) != len(set(manifest_entries)):
    errors.append('manifest contains duplicate entries')

# Acceptance specs.
acc_md = ROOT / 'tests/acceptance-cases.md'
md_cases = len(re.findall(r'^## Case \d+', acc_md.read_text(encoding='utf-8'), re.M)) if acc_md.exists() else 0
json_cases = []
acc_jsonl = ROOT / 'tests/acceptance-cases.jsonl'
if acc_jsonl.exists():
    for i, line in enumerate(acc_jsonl.read_text(encoding='utf-8').splitlines(), 1):
        if not line.strip():
            continue
        try:
            json_cases.append(json.loads(line))
        except Exception as exc:
            errors.append(f'acceptance JSONL line {i} invalid: {exc}')
if md_cases != len(json_cases):
    errors.append(f'acceptance spec count mismatch: md={md_cases}, jsonl={len(json_cases)}')
ids = [obj.get('id') for obj in json_cases]
if len(ids) != len(set(ids)):
    errors.append('acceptance JSONL contains duplicate ids')
if md_cases < 133:
    errors.append(f'expected at least 133 behavioral acceptance specs, found {md_cases}')

# Live eval definitions.
live_cases = []
live_jsonl = ROOT / 'tests/live-codex-imagegen-cases.jsonl'
if live_jsonl.exists():
    for i, line in enumerate(live_jsonl.read_text(encoding='utf-8').splitlines(), 1):
        if not line.strip():
            continue
        try:
            obj = json.loads(line)
            live_cases.append(obj)
            if obj.get('status') not in {'NOT_RUN', 'PASS', 'FAIL'}:
                errors.append(f'live eval case {obj.get("id", i)} invalid status')
        except Exception as exc:
            errors.append(f'live eval JSONL line {i} invalid: {exc}')
if len(live_cases) < 16:
    errors.append('expected at least 16 live Codex/ImageGen eval cases')
live_ids = [obj.get('id') for obj in live_cases]
if len(live_ids) != len(set(live_ids)):
    errors.append('live eval JSONL contains duplicate ids')
live_md = (ROOT / 'tests/live-codex-imagegen-eval.md').read_text(encoding='utf-8') if (ROOT / 'tests/live-codex-imagegen-eval.md').exists() else ''
for phrase in ['wrong-layout-fixture.png', 'Multi-idea AUTO collection budget', 'English localized schema', 'Author-mode Gap Resolution', 'AI-authored exploratory visual', 'Natural-language imperative improvement routing', 'DESIGN_FORK working default', 'Whole AI proposal confirmation provenance', 'Compact vs diagnostic output']:
    if phrase not in live_md:
        errors.append(f'live eval protocol missing: {phrase}')

# Live Export & Delivery eval definitions.
delivery_live_cases = []
delivery_jsonl = ROOT / 'tests/live-codex-delivery-cases.jsonl'
if delivery_jsonl.exists():
    for i, line in enumerate(delivery_jsonl.read_text(encoding='utf-8').splitlines(), 1):
        if not line.strip():
            continue
        try:
            obj = json.loads(line)
            delivery_live_cases.append(obj)
            if obj.get('status') not in {'NOT_RUN', 'PASS', 'FAIL'}:
                errors.append(f'delivery live eval case {obj.get("id", i)} invalid status')
        except Exception as exc:
            errors.append(f'delivery live eval JSONL line {i} invalid: {exc}')
if len(delivery_live_cases) < 16:
    errors.append('expected at least 16 live Codex delivery eval cases')
delivery_ids = [obj.get('id') for obj in delivery_live_cases]
if len(delivery_ids) != len(set(delivery_ids)):
    errors.append('delivery live eval JSONL contains duplicate ids')
delivery_live_md = (ROOT / 'tests/live-codex-delivery-eval.md').read_text(encoding='utf-8') if (ROOT / 'tests/live-codex-delivery-eval.md').exists() else ''
for phrase in ['Markdown package happy path', 'ImageGen failure degradation', 'Combined Markdown + DOCX', 'No silent overwrite', 'Multi-idea package']:
    if phrase not in delivery_live_md:
        errors.append(f'live delivery eval protocol missing: {phrase}')

# Delivery-integrity implementation invariants.
package_script = (ROOT / 'scripts/package_delivery.py').read_text(encoding='utf-8') if (ROOT / 'scripts/package_delivery.py').exists() else ''
for phrase in ['validate_no_symlinks', 'validated_sha256', 'qa_sha256', 'delivery_status', 'rights_basis', 'MANIFEST.sha256', 'TemporaryDirectory', '_verify_zip_manifest', 'DOCX_MAX_UNCOMPRESSED', 'output ZIP must not be written inside the installed Skill/repository directory']:
    if phrase not in package_script:
        errors.append(f'package_delivery.py missing delivery-integrity invariant: {phrase}')

# Runtime/JSON-Schema parity smoke check for canonical fixture.
try:
    import jsonschema
    schema = json.loads((ROOT / 'schemas/delivery-metadata.schema.json').read_text(encoding='utf-8'))
    fixture_meta = json.loads((ROOT / 'tests/fixtures/delivery-good/metadata.json').read_text(encoding='utf-8'))
    jsonschema.Draft202012Validator(schema).validate(fixture_meta)
except Exception as exc:
    errors.append(f'delivery metadata JSON Schema validation failed: {exc}')

# README / release consistency.
readme = (ROOT / 'README.md').read_text(encoding='utf-8') if (ROOT / 'README.md').exists() else ''
if not readme.startswith('# Game Idea Forge\n'):
    errors.append('README.md heading invalid')
for phrase in [release_name, release_url, 'DayDayUpGamer/GameIdeaForge', 'DESIGN_FORK', 'CONFIRMED_AI_PROPOSAL', 'COMPACT', 'Validation Status', 'IDEA-001-VIS-GAMEPLAY-001', 'Export & delivery', 'MARKDOWN_PACKAGE', '/idea-export', 'package_delivery.py']:
    if phrase not in readme:
        errors.append(f'README.md missing: {phrase}')

# Build script must derive version.
builder = (ROOT / 'scripts/build_skill_zip.py').read_text(encoding='utf-8') if (ROOT / 'scripts/build_skill_zip.py').exists() else ''
for needle in ['VERSION_FILE', 'package_short_version', 'game-idea-forge-skill_{package_short_version()}']:
    if needle not in builder:
        errors.append(f'build script missing dynamic-version logic: {needle}')

# Workflow policy: verify actions are present, but do not freeze third-party major versions.
workflow = (ROOT / '.github/workflows/validate.yml').read_text(encoding='utf-8') if (ROOT / '.github/workflows/validate.yml').exists() else ''
for pattern, label in [
    (r'uses:\s*actions/checkout@[^\s]+', 'checkout action'),
    (r'uses:\s*actions/setup-python@[^\s]+', 'setup-python action'),
    (r'python tests/static_validate.py', 'static validation command'),
    (r'python -m unittest tests/test_delivery_scripts.py', 'delivery packaging tests'),
    (r'python scripts/build_skill_zip.py', 'build command'),
    (r'game-idea-forge-skill_v\*\.zip', 'artifact glob'),
]:
    if not re.search(pattern, workflow):
        errors.append(f'workflow missing expected configuration: {label}')

# Version drift: outside CHANGELOG, no old concrete release versions/package names.
text_exts = {'.md', '.txt', '.jsonl', '.yml', '.yaml', '.py'}
stale_patterns = [
    re.compile(r'game-idea-forge-skill_v(\d+)\.(\d+)\.zip'),
    re.compile(r'/releases/download/v(\d+)\.(\d+)\.(\d+)/'),
    re.compile(r'/tree/v(\d+)\.(\d+)\.(\d+)'),
]
for path in ROOT.rglob('*'):
    if not path.is_file() or path.suffix not in text_exts:
        continue
    rel = path.relative_to(ROOT)
    if rel.as_posix() == 'CHANGELOG.md':
        continue
    text = path.read_text(encoding='utf-8', errors='ignore')
    company_name = ''.join(chr(c) for c in (27867, 36259))
    if company_name in text:
        errors.append(f'company-specific name found in {rel}')
    legacy_slug = '-'.join(['game', 'idea', 'collector'])
    if legacy_slug in text.lower():
        errors.append(f'legacy project name found in {rel}')
    # catch accidental double-prefixed IDs from migrations
    doubled_id = 'IDEA-001-' + 'IDEA-001-VIS-'
    if doubled_id in text:
        errors.append(f'double-prefixed VisualAssetId found in {rel}')
    for pat in stale_patterns:
        for match in pat.finditer(text):
            nums = match.groups()
            if len(nums) == 2:
                if nums != (major, minor):
                    errors.append(f'stale package version reference in {rel}: {match.group(0)}')
            elif nums != (major, minor, patch):
                errors.append(f'stale release/tag version reference in {rel}: {match.group(0)}')

# Repository hygiene: generated/cache artifacts must not be committed to source package.
for bad_dir in ['dist', '__pycache__']:
    for found in ROOT.rglob(bad_dir):
        if found.is_dir():
            errors.append(f'generated/cache directory present in repository source: {found.relative_to(ROOT)}')
for found in ROOT.rglob('*.pyc'):
    errors.append(f'compiled Python artifact present in repository source: {found.relative_to(ROOT)}')

# Review overlay files must remain separate from schemas.
for old in ['schemas/pve.md', 'schemas/pvp.md', 'schemas/hybrid.md']:
    if (ROOT / old).exists():
        errors.append(f'review overlay incorrectly remains under schemas/: {old}')

if errors:
    print('FAIL')
    for err in errors:
        print('-', err)
    sys.exit(1)

print('PASS')
print('skill: game-idea-forge')
print(f'version: {version}')
print(f'repository files: {sum(1 for p in ROOT.rglob("*") if p.is_file())}')
print(f'installable manifest files: {len(manifest_entries)}')
print(f'skill resource refs checked: {len(refs)}')
print(f'behavioral acceptance specs defined: {md_cases}')
print(f'live Codex/ImageGen eval cases defined: {len(live_cases)}')
print(f'live Codex delivery eval cases defined: {len(delivery_live_cases)}')
print('live Codex/ImageGen eval cases executed by static CI: 0')
print('live Codex delivery eval cases executed by static CI: 0')
