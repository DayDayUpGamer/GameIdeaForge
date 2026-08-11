#!/usr/bin/env python3
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []
warnings = []

try:
    import yaml
except Exception as exc:
    print('FAIL')
    print('- PyYAML is required for strict YAML validation:', exc)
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


UniqueKeyLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
    construct_mapping,
)

required_skill = [
    'SKILL.md', 'README.md', 'VERSION', 'LICENSE', 'PRIVACY.md', 'manifest.txt',
    'schemas/default.md', 'schemas/compare.md', 'schemas/custom/README.md',
    'overlays/pve.md', 'overlays/pvp.md', 'overlays/hybrid.md',
    'rules/operations.md', 'rules/adoption.md', 'rules/routing.md',
    'rules/idea-segmentation.md', 'rules/source-integrity.md',
    'rules/intermediate-model.md', 'rules/gameplay-check.md',
    'rules/fusion-check.md', 'rules/scoring.md', 'rules/prototype-readiness.md',
    'examples/simple-input.md', 'examples/simple-output.md',
    'examples/hybrid-input.md', 'examples/hybrid-output.md',
    'examples/multi-idea-input.md', 'examples/multi-idea-output.md',
    'docs/INSTALL.md',
]

required_repo = [
    'CHANGELOG.md', 'CONTRIBUTING.md', 'CODE_OF_CONDUCT.md', 'SECURITY.md',
    'SUPPORT.md', '.gitignore', '.gitattributes', '.editorconfig',
    'docs/RELEASING.md', 'docs/GITHUB_SETUP.md', 'scripts/build_skill_zip.py',
    'tests/README.md', 'tests/requirements.txt', 'tests/acceptance-cases.md',
    'tests/acceptance-cases.jsonl', 'tests/static_validate.py',
    '.github/ISSUE_TEMPLATE/bug_report.yml',
    '.github/ISSUE_TEMPLATE/feature_request.yml',
    '.github/ISSUE_TEMPLATE/behavior_report.yml',
    '.github/ISSUE_TEMPLATE/config.yml',
    '.github/pull_request_template.md',
    '.github/workflows/validate.yml',
    '.github/dependabot.yml',
]

for rel in required_skill + required_repo:
    if not (ROOT / rel).is_file():
        errors.append(f'missing required file: {rel}')

skill_path = ROOT / 'SKILL.md'
skill = skill_path.read_text(encoding='utf-8') if skill_path.exists() else ''
version = (ROOT / 'VERSION').read_text(encoding='utf-8').strip() if (ROOT / 'VERSION').exists() else ''

# Strict YAML frontmatter extraction + parsing.
frontmatter = None
body = skill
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

if frontmatter is not None:
    if not isinstance(frontmatter, dict):
        errors.append('frontmatter must be a mapping')
    else:
        if frontmatter.get('name') != 'game-idea-forge':
            errors.append('frontmatter name must be game-idea-forge')
        if '# Game Idea Forge' not in body:
            errors.append('SKILL.md must use the display name Game Idea Forge')
        desc = frontmatter.get('description')
        if not isinstance(desc, str) or len(desc.strip()) < 40:
            errors.append('frontmatter description must be a meaningful string')
        if isinstance(desc, str):
            if re.search(r'\b(review|improve)\s+game\s+(mechanic|balance|level)', desc, re.I):
                errors.append('description appears to over-broaden trigger scope')
            if 'standard' not in desc.lower() and 'collect' not in desc.lower():
                warnings.append('description does not explicitly mention standardization/collection')

if not re.fullmatch(r'\d+\.\d+\.\d+', version):
    errors.append(f'VERSION is not semver: {version!r}')
if re.search(r'(?im)^Version\s*:', skill):
    errors.append('SKILL.md should not duplicate VERSION as a version fact')

# Verify literal local resource paths referenced by SKILL.md exist.
refs = sorted(set(re.findall(r'`((?:rules|schemas|overlays)/[A-Za-z0-9_./-]+\.md)`', skill)))
for rel in refs:
    if not (ROOT / rel).is_file():
        errors.append(f'SKILL.md references missing resource: {rel}')

# Default schema field order.
canonical = [
    '创意提供者', '参考游戏', '游戏一句话概述', '游戏所属类型', '游戏乐趣点',
    '核心规则/机制', '操作方式', '胜负条件', '成长系统', '可市场化的主题（美术）',
    '社交功能/愿景', '玩法预览',
]
default = (ROOT / 'schemas/default.md').read_text(encoding='utf-8') if (ROOT / 'schemas/default.md').exists() else ''
pos = -1
for field in canonical:
    new = default.find(f'| {field} |', pos + 1)
    if new < 0:
        errors.append(f'default schema field missing/out of order: {field}')
        break
    pos = new

# Overlay/schema separation.
for old in ['schemas/pve.md', 'schemas/pvp.md', 'schemas/hybrid.md']:
    if (ROOT / old).exists():
        errors.append(f'review overlay incorrectly remains under schemas/: {old}')

# Removed v1.3 test names must not remain.
for old in ['tests/smoke-cases.md', 'tests/validate_package.py']:
    if (ROOT / old).exists():
        errors.append(f'deprecated v1.3 test file still present: {old}')

# v1.4 semantic invariants.
checks = {
    'rules/operations.md': ['Adopt', '优化后输出终稿', 'Adopt = false'],
    'rules/adoption.md': ['ADOPTED_AI_CHANGE', '本版AI修改'],
    'rules/routing.md': ['Active Base Schema', 'Custom-schema contract', 'coexist'],
    'rules/idea-segmentation.md': ['IdeaCollection', 'IDEA-001', 'separate ideas'],
    'rules/source-integrity.md': ['ADOPTED_AI_CHANGE', 'Negation', 'Conditional', 'Attribution', 'Evidence references'],
    'rules/intermediate-model.md': ['IdeaCollection', 'IdeaId', 'AdoptedChanges'],
    'rules/gameplay-check.md': ['Minimum core interaction', 'Essential-mechanic exception', 'deckbuilder'],
    'rules/fusion-check.md': ['Reciprocal Fusion', 'Integrated Coupling', 'Parallel or Serial'],
    'rules/scoring.md': ['Collection Completeness', 'Design Maturity', 'Core Gameplay Potential'],
    'overlays/pvp.md': ['Counterplay applicability gate', 'N/A'],
    'schemas/custom/README.md': ['Cannot override workflow', 'fallback'],
    'tests/README.md': ['not', 'executed behavioral tests'],
}
for rel, needles in checks.items():
    text = (ROOT / rel).read_text(encoding='utf-8') if (ROOT / rel).exists() else ''
    for needle in needles:
        if needle.lower() not in text.lower():
            errors.append(f'{rel} missing expected v1.4 concept: {needle}')

# Public-repository hygiene.
license_text = (ROOT / 'LICENSE').read_text(encoding='utf-8', errors='ignore') if (ROOT / 'LICENSE').exists() else ''
if 'MIT License' not in license_text or 'Permission is hereby granted' not in license_text:
    errors.append('LICENSE is not recognizable as the intended MIT license')

readme = (ROOT / 'README.md').read_text(encoding='utf-8') if (ROOT / 'README.md').exists() else ''
if not readme.startswith('# Game Idea Forge\n'):
    errors.append('README.md must start with the display name Game Idea Forge')
for phrase in ['game-idea-forge-skill_v1.4.zip', 'CONTRIBUTING.md', 'SECURITY.md', 'LICENSE', 'DayDayUpGamer/GameIdeaForge']:
    if phrase not in readme:
        errors.append(f'README.md missing public-repository guidance: {phrase}')
if 'https://github.com/DayDayUpGamer/GameIdeaForge/releases/download/v1.4.0/game-idea-forge-skill_v1.4.zip' not in readme:
    errors.append('README.md missing official v1.4.0 Skill download URL')
owner_placeholder = '<' + ''.join(chr(c) for c in (79, 87, 78, 69, 82)) + '>'
name_placeholder = 'YOUR' + '_NAME'
if owner_placeholder in readme or name_placeholder in readme:
    errors.append('README.md contains an unresolved GitHub account placeholder')

for path in ROOT.rglob('*'):
    if path.is_file() and path.suffix in {'.md', '.txt', '.jsonl', '.yml', '.yaml'}:
        text = path.read_text(encoding='utf-8', errors='ignore')
        if '泛趣' in text:
            errors.append(f'company-specific name found in {path.relative_to(ROOT)}')
        if 'SECURITY-PLACEHOLDER' in text:
            errors.append(f'unresolved repository placeholder found in {path.relative_to(ROOT)}')

# Prevent legacy branding from returning in repository content or tooling.
legacy_slug = '-'.join(['game', 'idea', 'collector'])
legacy_display = ' '.join(['Game', 'Idea', 'Collector'])
for path in ROOT.rglob('*'):
    if not path.is_file() or path == Path(__file__).resolve():
        continue
    try:
        text = path.read_text(encoding='utf-8')
    except UnicodeDecodeError:
        continue
    if legacy_slug.lower() in text.lower() or legacy_display.lower() in text.lower():
        errors.append(f'legacy project name found in {path.relative_to(ROOT)}')

# GitHub issue forms and community YAML should be syntactically valid.
def load_yaml_base(rel: str):
    path = ROOT / rel
    if not path.exists():
        return None
    try:
        return yaml.load(path.read_text(encoding='utf-8'), Loader=yaml.BaseLoader)
    except Exception as exc:
        errors.append(f'invalid YAML in {rel}: {exc}')
        return None

for rel in [
    '.github/ISSUE_TEMPLATE/bug_report.yml',
    '.github/ISSUE_TEMPLATE/feature_request.yml',
    '.github/ISSUE_TEMPLATE/behavior_report.yml',
]:
    obj = load_yaml_base(rel)
    if isinstance(obj, dict):
        for key in ['name', 'description', 'body']:
            if key not in obj:
                errors.append(f'{rel} missing GitHub issue-form key: {key}')
    elif obj is not None:
        errors.append(f'{rel} must contain a YAML mapping')

load_yaml_base('.github/ISSUE_TEMPLATE/config.yml')
load_yaml_base('.github/dependabot.yml')
load_yaml_base('.github/workflows/validate.yml')

workflow = (ROOT / '.github/workflows/validate.yml').read_text(encoding='utf-8') if (ROOT / '.github/workflows/validate.yml').exists() else ''
if 'pull_request_target' in workflow:
    errors.append('CI workflow must not use pull_request_target for untrusted contribution validation')
for needle in ['permissions:', 'contents: read', 'tests/static_validate.py', 'scripts/build_skill_zip.py']:
    if needle not in workflow:
        errors.append(f'CI workflow missing expected safety/build element: {needle}')

# Acceptance specification syntax; this does NOT execute model behavior.
jsonl = ROOT / 'tests/acceptance-cases.jsonl'
case_ids = []
if jsonl.exists():
    for lineno, line in enumerate(jsonl.read_text(encoding='utf-8').splitlines(), 1):
        if not line.strip():
            continue
        try:
            obj = json.loads(line)
        except Exception as exc:
            errors.append(f'acceptance-cases.jsonl line {lineno} invalid JSON: {exc}')
            continue
        for key in ['id', 'title', 'input', 'expected_invariants']:
            if key not in obj:
                errors.append(f'acceptance case line {lineno} missing key: {key}')
        if not isinstance(obj.get('input'), str) or not obj.get('input', '').strip():
            errors.append(f'acceptance case line {lineno} has empty input/scenario')
        if isinstance(obj.get('expected_invariants'), list) and not obj['expected_invariants']:
            errors.append(f'acceptance case line {lineno} has no expected invariants')
        case_ids.append(obj.get('id'))
    if len(case_ids) < 30:
        errors.append(f'expected at least 30 acceptance specs, found {len(case_ids)}')
    if len(case_ids) != len(set(case_ids)):
        errors.append('duplicate acceptance case IDs')

md_cases = ROOT / 'tests/acceptance-cases.md'
if md_cases.exists():
    human_count = len(re.findall(r'^## Case ', md_cases.read_text(encoding='utf-8'), re.M))
    if case_ids and human_count != len(case_ids):
        errors.append(f'acceptance case count mismatch: md={human_count}, jsonl={len(case_ids)}')

# manifest.txt defines the installable Skill archive, not the entire GitHub repository.
manifest_path = ROOT / 'manifest.txt'
manifest = []
if manifest_path.exists():
    manifest = [
        x.strip() for x in manifest_path.read_text(encoding='utf-8').splitlines()
        if x.strip() and not x.strip().startswith('#')
    ]
    if len(manifest) != len(set(manifest)):
        errors.append('manifest contains duplicate entries')

    for rel in manifest:
        p = Path(rel)
        if p.is_absolute() or '..' in p.parts:
            errors.append(f'manifest contains unsafe path: {rel}')
        elif not (ROOT / rel).is_file():
            errors.append(f'manifest entry does not exist: {rel}')

    runtime_roots = ['schemas', 'overlays', 'rules', 'examples']
    expected_runtime = {
        'README.md', 'SKILL.md', 'VERSION', 'LICENSE', 'PRIVACY.md', 'manifest.txt', 'docs/INSTALL.md'
    }
    for root_name in runtime_roots:
        root_dir = ROOT / root_name
        if root_dir.exists():
            expected_runtime.update(
                str(p.relative_to(ROOT)) for p in root_dir.rglob('*') if p.is_file()
            )

    missing = sorted(expected_runtime - set(manifest))
    extra = sorted(set(manifest) - expected_runtime)
    if missing:
        errors.append('manifest missing installable entries: ' + ', '.join(missing))
    if extra:
        errors.append('manifest contains repository-only/unexpected entries: ' + ', '.join(extra))

# Build script should construct a clean root-foldered ZIP from the manifest.
builder = (ROOT / 'scripts/build_skill_zip.py').read_text(encoding='utf-8') if (ROOT / 'scripts/build_skill_zip.py').exists() else ''
for needle in ['manifest.txt', 'game-idea-forge', 'zipfile', 'testzip']:
    if needle not in builder:
        errors.append(f'build_skill_zip.py missing expected packaging invariant: {needle}')

if errors:
    print('FAIL')
    for e in errors:
        print('-', e)
    if warnings:
        print('WARNINGS')
        for w in warnings:
            print('-', w)
    sys.exit(1)

print('PASS')
print('skill: game-idea-forge')
print(f'version: {version}')
print(f'repository files: {sum(1 for p in ROOT.rglob("*") if p.is_file())}')
print(f'installable manifest files: {len(manifest)}')
print(f'skill resource refs checked: {len(refs)}')
print(f'behavioral acceptance specs defined: {len(case_ids)}')
print('behavioral model tests executed: 0 (not part of static validation)')
if warnings:
    print('WARNINGS')
    for w in warnings:
        print('-', w)
