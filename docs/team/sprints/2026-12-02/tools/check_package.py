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

    facts = json.loads((root / 'facts.json').read_text(encoding='utf-8'))
    registry = json.loads((root / 'task_registry.json').read_text(encoding='utf-8'))
    tasks = registry['tasks']
    require(len(tasks) == 5 and len({t['id'] for t in tasks}) == 5, 'Exactly five distinct task IDs required')
    require(registry['version'] == manifest['version'], 'Registry version mismatch')
    require({s for f in facts for s in f['sources']} <= source_ids | {'O01', 'P01'}, 'Unknown fact source ID')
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
        require(set(task['sources']) <= source_ids, f"Unknown task sources: {task['id']}")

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
    packet = (root / 'packets/evidence.zh-CN.md').read_text(encoding='utf-8')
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
