#!/usr/bin/env python3
"""Verify frozen source identities and independently refetched execution records.

This does not rerun the historical Lean build or runtime oracle. It verifies
their preserved receipts and the fresh GitHub execution records at exact pins.
"""
from __future__ import annotations
import datetime
import hashlib
import importlib.util
import json
from pathlib import Path
import re

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent
SOURCE = ROOT / 'software-compilers-lose-info'
PIN = '9fbb9dc87409a0a18e637273c0e728fea81f68de'
CANDIDATE = '4d36367d545a0c4d96ffe12e11f84bd0a16a9f97'
TREE = 'fc6285500a2a2bce37edbf1ba06f5787c00b475b'

def read(path):
    return json.loads((BASE / path).read_text())

def sha(data):
    return hashlib.sha256(data).hexdigest()

def git_hash(kind, data):
    return hashlib.sha1(kind.encode() + b' ' + str(len(data)).encode() + b'\0' + data).hexdigest()

def main():
    tree_doc = json.loads((ROOT / 'evidence-recovery/source-tree.json').read_text())
    assert tree_doc['sha'] == TREE and tree_doc['truncated'] is False
    entries = {x['path']: x for x in tree_doc['tree']}
    directories = {'': TREE} | {p: e['sha'] for p, e in entries.items() if e['type'] == 'tree'}
    for directory, expected in directories.items():
        children = [e for p, e in entries.items() if str(Path(p).parent).replace('.', '', 1) == directory] if directory == '' else [e for p, e in entries.items() if str(Path(p).parent) == directory]
        children.sort(key=lambda e: (Path(e['path']).name + ('/' if e['type'] == 'tree' else '')).encode())
        body = b''.join(e['mode'].lstrip('0').encode() + b' ' + Path(e['path']).name.encode() + b'\0' + bytes.fromhex(e['sha']) for e in children)
        assert git_hash('tree', body) == expected, ('tree object', directory)

    gate = read('independent/gate-receipt.json')
    execution = read('independent/execution.json')
    assert gate['verdict'] == 'PASS'
    assert execution['pin'] == CANDIDATE and execution['tree'] == TREE
    assert execution['exit_code'] == 0 and execution['clean_before'] and execution['clean_after']
    assert sha((BASE/'independent/gate-receipt.json').read_bytes()) == execution['receipt_sha256']
    assert sha((BASE/'independent/full-gate.log').read_bytes()) == execution['full_gate_sha256']
    assert gate['lean_files'] == 71 and gate['declared_theorems_and_lemmas'] == 926
    assert gate['theorem_constants'] == 1876 and gate['safe_constants'] == 3522
    assert gate['custom_axioms'] == gate['source_escapes'] == 0 and gate['warnings_as_errors']
    assert gate['allowed_standard_axioms'] == ['propext', 'Classical.choice', 'Quot.sound']
    assert len(gate['negative_controls']) == 145
    assert len({x['control'] for x in gate['negative_controls']}) == 145
    assert all(isinstance(x['result'], str) and x['result'] for x in gate['negative_controls'])
    assert len(gate['inputs']) == 136
    manifest = {}
    for name, expected in gate['inputs'].items():
        p = SOURCE/name
        if not p.is_file():
            p = BASE/'gate-inputs'/name
        data = p.read_bytes()
        entry = entries[name]
        assert sha(data) == expected, ('input sha256', name)
        assert git_hash('blob', data) == entry['sha'], ('input git blob', name)
        assert len(data) == entry['size'], ('input size', name)
        manifest[name] = {'sha256': expected, 'git_blob_sha1': entry['sha'], 'bytes': len(data)}
    source_files = {p for p, e in entries.items() if e['type'] == 'blob' and p.endswith('.lean')}
    assert len(source_files) == 71
    assert source_files == {x['path'] for x in gate['files']}
    assert source_files <= set(manifest)
    assert sum(x['declared_theorems_and_lemmas'] for x in gate['files']) == 926
    assert sum(x['theorem_constants'] for x in gate['files']) == 1876
    assert sum(x['constants'] for x in gate['files']) == 3522
    for name, item in read('independent/input-comparison.json').items():
        assert set(item.values()) == {manifest[name]['sha256']}
    for name, item in read('independent/merge/gate-input-comparison.json').items():
        assert set(item.values()) == {manifest[name]['sha256']}
    assert set(read('independent/input-comparison.json')) == set(manifest)
    assert set(read('independent/merge/gate-input-comparison.json')) == set(manifest)

    author_transfer = read('author-receipt-transfer.json')
    author_bytes = author_transfer['content'].encode()
    assert git_hash('blob', author_bytes) == entries['verification/policy-author/receipt.json']['sha'] == author_transfer['sha']
    author_comparison = read('independent/author-input-comparison.json')
    assert sha(author_bytes) == author_comparison['author_receipt_sha256']
    author = json.loads(author_bytes)
    assert author['inputs'] == gate['inputs'] and author['verdict'] == 'PASS'
    (BASE/'author-receipt.json').write_bytes(author_bytes)

    census = read('independent/census/execution.json')
    assert census['head'] == CANDIDATE and census['exit_code'] == 0 and census['verdict'] == 'PASS'
    assert census['theorem_statements'] == census['signature_AST_matches'] == 926
    assert census['lean_files'] == 71 and census['lemma_statements'] == census['unread_files'] == 0
    assert sha((SOURCE/'PROOF_STRENGTH.md').read_bytes()) == census['report_sha256']
    assert census['source_sha256'] == {name: manifest[name]['sha256'] for name in source_files}
    assert sha((BASE/'independent/method/IndependentCensus.lean').read_bytes()) == census['extractor_sha256']
    assert sha((BASE/'independent/method/run_census.py').read_bytes()) == census['runner_sha256']

    wrapper = read('independent/cold-wrapper/execution.json')
    assert wrapper['pin'] == CANDIDATE and wrapper['exit_code'] == 0 and wrapper['verdict'] == 'PASS' and wrapper['clean_after']
    assert wrapper['public_module_count'] == len(wrapper['public_modules']) == 37
    assert set(wrapper['public_modules']) <= source_files
    assert wrapper['wrapper_sha256'] == manifest['tools/repair.py']['sha256']
    assert sha((BASE/'independent/method/run_wrapper.py').read_bytes()) == wrapper['runner_sha256']
    for name, expected in wrapper['input_fixture_sha256'].items():
        assert manifest[name]['sha256'] == expected
    for path, key in [('stdout.json','stdout_sha256'),('stderr.log','stderr_sha256'),('batch-input.json','batch_sha256')]:
        assert sha((BASE/'independent/cold-wrapper'/path).read_bytes()) == wrapper[key]
    assert (BASE/'independent/cold-wrapper/stderr.log').read_bytes() == b''
    requests = read('independent/cold-wrapper/batch-input.json')
    answers = read('independent/cold-wrapper/stdout.json')
    assert type(answers) is list and len(answers) == len(requests) == len(wrapper['cases']) == 4
    for request, answer, case in zip(requests, answers, wrapper['cases']):
        assert answer['accepted'] is True and answer['kind'] == 'policy'
        assert answer['frontier_size'] == 1
        assert answer['frontier'] == [{'controller': case['expected_controller'], 'policy': case['expected_policy'], 'score': case['expected_score']}]
        assert answer['verified_frontier'] == [[case['expected_policy'], case['expected_score']]]
        if answer['operation'] == 'verify':
            assert answer['certificate'] == request['certificate']
        else:
            assert answer['certificate'][1] == answer['verified_frontier']

    live = read('live-raw.json')
    commit = live['commit']
    candidate = read('live-candidate-commit.json')
    assert commit['sha'] == PIN and commit['tree']['sha'] == TREE
    assert candidate['sha'] == CANDIDATE and candidate['tree']['sha'] == TREE
    assert [p['sha'] for p in commit['parents']] == ['fcf0ca2d6deb8cd0cc10cdac154c07a2b1e2775e', CANDIDATE]
    assert commit['verification']['verified'] and commit['verification']['reason'] == 'valid'
    raw = (BASE/'independent/merge/merge-commit.raw').read_bytes()
    assert git_hash('commit', raw) == PIN
    assert read('live-default-branch.json')['commit']['sha'] == PIN
    merged = read('independent/merge/reconciliation.json')
    assert merged['actual_merge_pin'] == PIN and merged['tree'] == TREE and merged['status'] == 'PASS'
    assert merged['gate_inputs_compared'] == 136 and merged['lean_source_hashes_compared'] == 71 and merged['theorem_rows_preserved'] == 926
    assert merged['source_fingerprints'] == census['source_sha256']

    ci = []
    preserved_runs = read('hosted/candidate-ci-receipt.json')['runs'] + [read('hosted/merge-ci-receipt.json')]
    fresh_runs = [read('live-candidate-run.json'), read('live-pr-run.json'), live['run']]
    for old, fresh in zip(preserved_runs, fresh_runs):
        assert fresh['id'] == old['run_id'] and fresh['head_sha'] == old['workflow_head_sha']
        assert fresh['status'] == old['status'] == 'completed'
        assert fresh['conclusion'] == old['conclusion'] == 'success'
        path = BASE/'hosted'/('merge-job-146566739825.log' if old['run_id'] == 47800999612 else f"job-{old['job_id']}.log")
        log_bytes = path.read_bytes()
        log = log_bytes.decode()
        assert sha(log_bytes) == old['raw_log_sha256'] and len(log_bytes) == old['raw_log_bytes']
        assert old['gate_result'] in log
        actual_checkout = re.search(r"\[command\]/usr/bin/git log -1 --format=%H\n[^\n]*?([a-f0-9]{40})", log)
        assert actual_checkout and actual_checkout.group(1) == old['actual_checkout'], ('checkout',old['run_id'])
        checked = re.findall(r'CHECKED (.+\.lean): (\d+) constants, (\d+) theorem constants', log)
        assert len(checked) == 71 and {x[0] for x in checked} == source_files
        assert sum(int(x[1]) for x in checked) == 3522 and sum(int(x[2]) for x in checked) == 1876
        ci.append({'run_id': old['run_id'], 'job_id': old['job_id'], 'event': fresh['event'], 'workflow_head_sha': fresh['head_sha'], 'actual_checkout': old['actual_checkout'], 'status': fresh['status'], 'conclusion': fresh['conclusion'], 'raw_log_bytes': len(log_bytes), 'raw_log_sha256': sha(log_bytes), 'checked_Lean_files': 71, 'run_url': fresh['html_url']})
    jobs = live['jobs']
    assert len(jobs) == 1 and jobs[0]['id'] == 146566739825
    assert jobs[0]['status'] == 'completed' and jobs[0]['conclusion'] == 'success'
    assert all(s['status'] == 'completed' and s['conclusion'] == 'success' for s in jobs[0]['steps'])

    spec = importlib.util.spec_from_file_location('frozen_gate', BASE/'gate-inputs/tools/check.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert {str(p.relative_to(SOURCE)) for p in module.inventory(SOURCE)} == source_files
    for name in sorted(source_files):
        module.scan(SOURCE/name)
    lane_names = ['runtime_validation','live_validation','trajectory_validation','certificate_validation','policy_validation','compiler_replay','contextual_compiler_replay']
    assert all(gate[n]['result'] == 'PASS' for n in lane_names)
    manifest_path = BASE/'current-input-reconciliation.json'
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + '\n')
    receipt = {
        'schema': 'compiler-source-evidence-recheck-v1',
        'verdict': 'PASS',
        'observed_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'repository': 'clpi/software-compilers-lose-info',
        'current_default_pin': PIN,
        'candidate_pin': CANDIDATE,
        'identical_candidate_and_merge_tree': TREE,
        'full_tree_object_hashes_recomputed': len(directories),
        'full_tree_entries': len(entries),
        'fresh_remote_input_blob_identity_and_sha256_matches': len(manifest),
        'fresh_source_hygiene_scanner_files': len(source_files),
        'census_statements': 926,
        'lean_files': 71,
        'historical_gate_safe_constants': 3522,
        'historical_gate_theorem_constants': 1876,
        'historical_gate_rejected_controls': 145,
        'historical_gate_allowed_standard_axioms': gate['allowed_standard_axioms'],
        'historical_gate_custom_axioms': 0,
        'historical_gate_source_escapes': 0,
        'historical_gate_warnings_as_errors': True,
        'historical_gate_lanes': {n: gate[n]['result'] for n in lane_names},
        'preserved_independent_candidate_gate_receipt_sha256': sha((BASE/'independent/gate-receipt.json').read_bytes()),
        'preserved_census_AST_execution_sha256': sha((BASE/'independent/census/execution.json').read_bytes()),
        'preserved_cold_wrapper_execution_sha256': sha((BASE/'independent/cold-wrapper/execution.json').read_bytes()),
        'preserved_cold_wrapper_cases_revalidated': 4,
        'preserved_merge_reconciliation_sha256': sha((BASE/'independent/merge/reconciliation.json').read_bytes()),
        'current_input_reconciliation_sha256': sha(manifest_path.read_bytes()),
        'fresh_remote_CI_metadata_and_raw_log_reconciliation': ci,
        'local_full_gate_rerun_this_session': False,
        'scope': 'Fresh independent source/tree/hash and recorded-evidence validation, plus a fresh run of the frozen lexical source scanner. Historical candidate build, AST execution, cold wrapper and hosted build executions are preserved evidence and are not represented as newly rerun local proof compilation.',
        'limits': ['The proof claims remain relative to declared observation/model semantics.', 'JSON text parsing, printing, process IO and physical compiler integration retain the proof boundaries documented in the source census.', 'GitHub reports the signature valid; this verifier recomputes the raw commit hash but does not perform separate GPG key verification.']
    }
    (BASE/'FINAL_EVIDENCE_RECHECK.json').write_text(json.dumps(receipt, indent=2, sort_keys=True)+'\n')
    print(json.dumps(receipt, indent=2))

if __name__ == '__main__':
    main()
