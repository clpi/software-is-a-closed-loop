#!/usr/bin/env python3
"""Check frozen census-adoption bytes and, optionally, an exact source snapshot.

This is evidence validation, not execution of the Lean proof/runtime gate.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re

BUNDLE = Path(__file__).resolve().parent
FAMILY = BUNDLE.parent.parent
PIN = '9fbb9dc87409a0a18e637273c0e728fea81f68de'

def digest(data):
    return hashlib.sha256(data).hexdigest()

def read(name):
    return json.loads((BUNDLE / name).read_text())

def rows(text):
    return [line for line in text.splitlines()
            if re.fullmatch(r'\| `(?:theorem|lemma) .+` \| [^|]+ \| .+ \|', line)]

def check():
    if not __debug__:
        raise SystemExit('Verification requires Python assertions; optimized execution is rejected.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path)
    args = parser.parse_args()
    manifest = read('bundle-manifest.json')
    assert manifest['source_pin'] == PIN
    assert manifest['scope'] == 'Frozen evidence and targeted census adoption; not a new proof-gate run.'
    actual = {p.relative_to(BUNDLE).as_posix() for p in BUNDLE.rglob('*')
              if p.is_file() and p.name != 'bundle-manifest.json' and '__pycache__' not in p.parts}
    assert actual == set(manifest['files']), 'Missing or unexpected evidence file'
    for name, expected in manifest['files'].items():
        data = (BUNDLE / name).read_bytes()
        assert len(data) == expected['bytes'] and digest(data) == expected['sha256'], name
    archive = read('archive-manifest.json')
    assert archive['raw_UTF8_files'] == len(archive['files']) == 27
    for name, entry in archive['files'].items():
        assert digest((BUNDLE / entry['stored_path']).read_bytes()) == entry['sha256'], name
    fresh = read('current/evidence-recheck.json')
    census = read('current/census/receipt.json')
    gate = read('independent/gate-receipt.json')
    execution = read('independent/execution.json')
    assert fresh['verdict'] == census['verdict'] == gate['verdict'] == 'PASS'
    assert fresh['current_default_pin'] == census['source_pin'] == PIN
    assert fresh['fresh_remote_input_blob_identity_and_sha256_matches'] == 136
    assert fresh['local_full_gate_rerun_this_session'] is False
    assert census['explicit_theorems'] == census['signature_AST_matches'] == 926
    assert census['lean_files'] == gate['lean_files'] == 71
    assert gate['declared_theorems_and_lemmas'] == 926
    assert gate['theorem_constants'] == 1876 and gate['safe_constants'] == 3522
    assert gate['custom_axioms'] == gate['source_escapes'] == 0
    assert len(gate['negative_controls']) == 145
    assert digest((BUNDLE / 'independent/gate-receipt.json').read_bytes()) == execution['receipt_sha256']
    assert digest((BUNDLE / 'independent/full-gate.log').read_bytes()) == execution['full_gate_sha256']
    assert digest((BUNDLE / 'hosted/merge-job-146566739825.log').read_bytes()) == 'a826acb50f68af8d71e5cf546a67b9b26e6bc4d2f2aebb3b6deac7fc2ec0dc7d'
    annex = (FAMILY / 'census/software-compilers-lose-info.md').read_text()
    annex_rows = rows(annex)
    assert len(annex_rows) == 926
    assert digest(('\n'.join(annex_rows) + '\n').encode()) == manifest['theorem_rows_sha256']
    assert PIN in annex and 'THIS COMMIT' not in annex
    fingerprints = dict(re.findall(r'^\| `(.+\.lean)` \| `([0-9a-f]{64})` \|$', annex, re.M))
    assert fingerprints == census['source_sha256'] and len(fingerprints) == 71
    pins = json.loads((FAMILY / 'synthesis-pins.json').read_text())
    assert pins['census_pins']['software-compilers-lose-info'] == PIN
    assert pins['heads']['software-compilers-lose-info'] == PIN
    history = (FAMILY / 'census/history/software-compilers-lose-info-before-9fbb9dc.md').read_bytes()
    assert digest(history) == manifest['historical_census_sha256']
    source_count = 0
    if args.source:
        inputs = read('current/input-reconciliation.json')
        for name, expected in inputs.items():
            data = (args.source / name).read_bytes()
            assert len(data) == expected['bytes'] and digest(data) == expected['sha256'], name
            blob = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
            assert blob == expected['git_blob_sha1'], name
        source_count = len(inputs)
        assert source_count == 136
        source_report = (args.source / 'PROOF_STRENGTH.md').read_bytes()
        assert digest(source_report) == manifest['source_census_sha256']
        assert rows(source_report.decode()) == annex_rows
    print(json.dumps({'verdict': 'PASS', 'source_pin': PIN,
                      'evidence_files': len(manifest['files']), 'archive_files': 27,
                      'lean_files': 71, 'exact_theorem_rows': 926,
                      'optional_source_inputs_verified': source_count,
                      'proof_gate_executed': False}, indent=2))

if __name__ == '__main__':
    check()
