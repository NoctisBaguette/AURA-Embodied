#!/usr/bin/env python3
"""Check handoff integrity; never run a simulator, model, robot, or network call."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import sys
import zipfile
from pathlib import Path
from urllib.parse import unquote, urlsplit


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def check(root: Path) -> dict:
    manifest = json.loads((root / 'MANIFEST.json').read_text(encoding='utf-8'))
    files = manifest['files']
    for name, identity in files.items():
        path = root / name
        require(path.is_file(), f'Missing file: {name}')
        raw = path.read_bytes()
        require(len(raw) == identity['bytes'], f'Size mismatch: {name}')
        require(hashlib.sha256(raw).hexdigest() == identity['sha256'], f'Hash mismatch: {name}')
    expected_names = set(files) | {'MANIFEST.json', 'aura_week01_ai_handoff_v1.zip'}
    actual_names = {str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}
    require(not (actual_names - expected_names), f'Unexpected package files: {actual_names - expected_names}')

    source_index = json.loads((root / 'sources/index.json').read_text(encoding='utf-8'))
    source_ids = set()
    for item in source_index:
        source_ids.add(item['id'])
        raw = (root / item['local_path']).read_bytes()
        require(hashlib.sha256(raw).hexdigest() == item['sha256'], f"Source SHA-256: {item['id']}")
        git_hash = hashlib.sha1(b'blob ' + str(len(raw)).encode('ascii') + b'\0' + raw).hexdigest()
        require(git_hash == item['git_blob_sha'], f"Source Git blob: {item['id']}")
        require(item['ref'] in item['url'], f"Unpinned source: {item['id']}")

    notice_path = root / 'notices/source_index.json'
    notice_ids = set()
    if notice_path.exists():
        notices = json.loads(notice_path.read_text(encoding='utf-8'))
        notice_ids = {n['id'] for n in notices}
        require({'N01', 'N02', 'N03', 'N04'} <= notice_ids, 'Official notice provenance missing')
        for notice in notices:
            require(re.fullmatch('[0-9a-f]{64}', notice['sha256']) is not None, 'Invalid notice source identity')
            require(notice['original_bundled'] is False, 'Private notices/screenshots unexpectedly bundled')
        requirements = json.loads((root / 'notices/requirements.json').read_text(encoding='utf-8'))
        require(requirements['midterm']['deadline'] == '2026-12-14T23:59:00+08:00', 'Wrong official midterm deadline')
        require(requirements['midterm']['format'] == 'teacher_written_review', 'Midterm format drift')
        require(sum(requirements['midterm']['scoring'].values()) == 100, 'Rubric total mismatch')
        require(requirements['challenge_cup']['department_route_deadline'] is None, 'Unconfirmed local deadline invented')
        application_path = root / 'notices/original_application.json'
        if application_path.exists():
            application = json.loads(application_path.read_text(encoding='utf-8'))
            require('N05' in notice_ids, 'Original application source missing')
            require(application['support_approved_rmb'] is None and application['support_spent_rmb'] is None,
                    'Requested support confused with approval/spending')
            require(application['goal_status'] == 'application-stated; later reviewer/advisor adjustments not supplied',
                    'Application goals promoted to approval')
            require(application['registered_project_number'] is None, 'Unverified project identifier invented')

    facts = json.loads((root / 'facts.json').read_text(encoding='utf-8'))
    registry = json.loads((root / 'task_registry.json').read_text(encoding='utf-8'))
    tasks = registry['tasks']
    require(len(tasks) == 5 and len({t['id'] for t in tasks}) == 5, 'Exactly five distinct task IDs required')
    require(registry['version'] == manifest['version'], 'Registry version mismatch')
    require({s for f in facts for s in f['sources']} <= source_ids | notice_ids | {'O01', 'O02', 'O03', 'O04', 'P01'}, 'Unknown fact source ID')
    contract = (root / 'AI_CONTRACT.md').read_text(encoding='utf-8')
    contract_body = contract.split('## 1. 启动时先核对', 1)[1].replace('\n## ', '\n### ')
    for task in tasks:
        packet = (root / task['ai_packet']).read_text(encoding='utf-8')
        require(task['id'] in packet, f"Missing task ID: {task['id']}")
        require(task['version'] == manifest['version'], f"Task version mismatch: {task['id']}")
        require(f"版本：{manifest['version']}" in packet, f"Packet version mismatch: {task['id']}")
        require(task['status'] == 'PROPOSED_NOT_YET_ACCEPTED', 'Assignment acceptance invented')
        require(contract_body in packet, f"Shared contract drift: {task['id']}")
        for fact in facts:
            require(fact['text'] in packet, f"Fact drift: {task['id']} / {fact['id']}")
        for heading in ['最小交付', '建议顺序', '如何判断完成', '未知输入与边界', '交付记录骨架']:
            require(heading in packet, f"Missing task section: {task['id']} / {heading}")
        for field in ['minimum', 'steps', 'acceptance', 'unknowns']:
            for item in task[field]:
                require(item in packet, f"Task content drift: {task['id']} / {field}")
        require(set(task['sources']) <= source_ids, f"Unknown task sources: {task['id']}")
        require(task.get('continuation_required') is True, f"No continuation requirement: {task['id']}")
        require('next_20_min_action' in packet and 'next_options_with_inputs_effort_and_small_output' in packet,
                f"Nonportable continuation state: {task['id']}")
        for guide in ['AURA_FROM_ZERO.zh-CN.md', 'CONTINUE_RESEARCH.zh-CN.md']:
            guide_body = (root / guide).read_text(encoding='utf-8').split('\n', 1)[1].replace('## ', '### ')
            require(guide_body in packet, f"Missing beginner/continuation guide: {task['id']} / {guide}")

    open_entries = [t for t in tasks if t.get('member_choice_required')]
    require({t['id'] for t in open_entries} == {'AURA-W01-EXPLORE-NING', 'AURA-W01-EXPLORE-OPEN'},
            'Newcomer exploration choice missing')
    require({t['previous_task_id'] for t in open_entries} == {'AURA-W01-ROUTES', 'AURA-W01-EVIDENCE'},
            'Stable task alias missing')
    require('optional/M8_FROM_ZERO.zh-CN.md' in (root / 'START_HERE.zh-CN.md').read_text(encoding='utf-8'),
            'Optional M8 route missing')

    pairs = list(csv.DictReader(io.StringIO((root / 'sources/m8_pairs.csv').read_text(encoding='utf-8'))))
    subset_bytes = (root / 'sources/m8_pairs_subset.csv').read_bytes()
    reduced_reader = csv.DictReader(io.StringIO(subset_bytes.decode('utf-8')))
    fields = reduced_reader.fieldnames
    reduced = list(reduced_reader)
    require(len(pairs) == len(reduced) == 120, 'Paired data dimensions')
    require(len({r['seed'] for r in pairs}) == 20, 'Distinct scene count')
    require(len({r['point_id'] for r in pairs}) == 6, 'Condition count')
    require(len({(r['seed'], r['point_id']) for r in pairs}) == 120, 'Duplicate/missing pair keys')
    require(reduced == [{key: row[key] for key in fields} for row in pairs], 'Reduced CSV differs from original')
    packet = (root / 'optional/M8_FROM_ZERO.zh-CN.md').read_text(encoding='utf-8')
    embedded = re.search(r'```csv\n(.*?)```', packet, re.S)
    require(embedded is not None and embedded.group(1).encode('utf-8') == subset_bytes, 'Embedded data drift')
    cells = list(csv.DictReader(io.StringIO((root / 'sources/m8_cells.csv').read_text(encoding='utf-8'))))
    require(len(cells) == 18, 'Cell data dimensions')

    local_links = 0
    archive_name = 'aura_week01_ai_handoff_v1.zip'
    for md in root.rglob('*.md'):
        body = md.read_text(encoding='utf-8')
        for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)', body):
            if urlsplit(target).scheme or target.startswith('#'):
                continue
            target = unquote(target.split('#')[0])
            path = (md.parent / target).resolve()
            require(path.is_relative_to(root.resolve()), f'Nonportable local link: {md.name} -> {target}')
            require(path.exists() or path.name == archive_name, f'Broken local link: {md.name} -> {target}')
            local_links += 1

    archive = root / archive_name
    if archive.exists():
        with zipfile.ZipFile(archive) as zf:
            require(zf.testzip() is None, 'ZIP CRC failure')
            require(set(zf.namelist()) == set(files) | {'MANIFEST.json'}, 'ZIP membership mismatch')
            for name in zf.namelist():
                require(zf.read(name) == (root / name).read_bytes(), f'ZIP byte mismatch: {name}')
    return {'status': 'PASS', 'version': manifest['version'], 'files_hashed': len(files),
            'source_blobs_verified': len(source_index), 'task_packets': len(tasks),
            'matched_records': len(pairs), 'cell_records': len(cells),
            'relative_links_checked': local_links, 'zip_verified': archive.exists(),
            'scope': 'package_integrity_only_not_model_or_robot_validation'}


if __name__ == '__main__':
    try:
        print(json.dumps(check(Path(__file__).resolve().parents[1]), ensure_ascii=False, indent=2))
    except (ValueError, KeyError, OSError, json.JSONDecodeError, zipfile.BadZipFile) as exc:
        print(f'FAIL: {exc}', file=sys.stderr)
        sys.exit(1)
