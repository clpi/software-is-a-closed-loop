#!/usr/bin/env python3
"""Independently bind remote merge identity to the previously checked inputs."""
import datetime
import hashlib
import json
from pathlib import Path
import re
import subprocess

CHECKOUT = Path('/tmp/compiler-policy-independent-4d36367d545a-vbhsd_f2/checkout')
REVIEW = Path('/workspace/scratch/fdf08bb121e5/strengthening/wave6-independent-review')
OUT = Path(__file__).resolve().parent
CANDIDATE = '4d36367d545a0c4d96ffe12e11f84bd0a16a9f97'
MERGE = '9fbb9dc87409a0a18e637273c0e728fea81f68de'
BASE = 'fcf0ca2d6deb8cd0cc10cdac154c07a2b1e2775e'
TREE = 'fc6285500a2a2bce37edbf1ba06f5787c00b475b'
PIN_FOLDER = REVIEW / ('pin-' + CANDIDATE[:12])

def need(ok, message):
    if not ok:
        raise RuntimeError(message)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def git(*args):
    return subprocess.check_output(['git', '-C', str(CHECKOUT), *args])

remote_head = json.loads((OUT / 'remote-default_branch.json').read_text())
remote_merge = json.loads((OUT / 'remote-merge_commit.json').read_text())
need(remote_head['name'] == 'master' and remote_head['commit']['sha'] == MERGE, 'Remote default head mismatch')
need(remote_merge['sha'] == MERGE, 'Wrong remote merge commit')
need(remote_head['commit']['commit']['tree']['sha'] == remote_merge['tree']['sha'] == TREE, 'Remote tree mismatch')
need([p['sha'] for p in remote_merge['parents']] == [BASE, CANDIDATE], 'Remote parents mismatch')
need(remote_merge['verification']['verified'] is True and remote_merge['verification']['reason'] == 'valid', 'GitHub did not report a valid signature')
need(git('rev-parse', 'HEAD').decode().strip() == CANDIDATE, 'Candidate checkout HEAD moved')
need(git('status', '--porcelain') == b'', 'Candidate checkout dirty')
need(git('rev-parse', CANDIDATE + '^{tree}').decode().strip() == TREE, 'Candidate tree mismatch')
need(git('rev-parse', MERGE + '^{tree}').decode().strip() == TREE, 'Local merge tree mismatch')
need(git('show', '-s', '--format=%P', MERGE).decode().strip().split() == [BASE, CANDIDATE], 'Local parents mismatch')

raw_commit = git('cat-file', 'commit', MERGE)
framed = b'commit ' + str(len(raw_commit)).encode() + b'\0' + raw_commit
need(hashlib.sha1(framed).hexdigest() == MERGE, 'Git object hash mismatch')
headers, body = raw_commit.decode().split('\n\n', 1)
unsigned_headers, signature, in_signature = [], [], False
for line in headers.split('\n'):
    if line.startswith('gpgsig '):
        need(not signature, 'Multiple signature headers')
        signature.append(line[len('gpgsig '):])
        in_signature = True
    elif line.startswith(' ') and in_signature:
        signature.append(line[1:])
    else:
        in_signature = False
        unsigned_headers.append(line)
unsigned = '\n'.join(unsigned_headers) + '\n\n' + body
need(unsigned == remote_merge['verification']['payload'], 'Local unsigned payload differs from remote signed payload')
need('\n'.join(signature) == remote_merge['verification']['signature'], 'Local signature differs from remote signature')
(OUT / 'merge-commit.raw').write_bytes(raw_commit)

receipt_path = PIN_FOLDER / 'gate-logs/receipt.json'
receipt = json.loads(receipt_path.read_text())
need(receipt['verdict'] == 'PASS' and len(receipt['inputs']) == 136, 'Candidate receipt mismatch')
comparisons = {}
for name, expected in sorted(receipt['inputs'].items()):
    candidate_hash = sha(git('show', CANDIDATE + ':' + name))
    merge_hash = sha(git('show', MERGE + ':' + name))
    checkout_hash = sha((CHECKOUT / name).read_bytes())
    need(expected == candidate_hash == merge_hash == checkout_hash, 'Gate input differs: ' + name)
    comparisons[name] = {'receipt': expected, 'candidate_blob': candidate_hash, 'merge_blob': merge_hash, 'clean_candidate_checkout': checkout_hash}
(OUT / 'gate-input-comparison.json').write_text(json.dumps(comparisons, indent=2) + '\n')

report_candidate = git('show', CANDIDATE + ':PROOF_STRENGTH.md')
report_merge = git('show', MERGE + ':PROOF_STRENGTH.md')
need(report_candidate == report_merge == (CHECKOUT / 'PROOF_STRENGTH.md').read_bytes(), 'Census bytes changed')
need(sha(report_merge) == '18d078723ba7e1e2536da8967c868b22565c040a691e321544a13fe9adfa17f5', 'Census fingerprint changed')
fingerprint_rows = re.findall(r'^\| `([^`]+\.lean)` \| `([0-9a-f]{64})` \|$', report_merge.decode(), re.M)
source_fingerprints = dict(fingerprint_rows)
need(len(source_fingerprints) == len(fingerprint_rows) == 71, 'Census source count changed')
pinned_names = git('ls-tree', '-r', '-z', '--name-only', MERGE).decode().split('\0')
need({p for p in pinned_names if p.endswith('.lean')} == source_fingerprints.keys(), 'Merge Lean inventory differs')
for name, expected in source_fingerprints.items():
    need(sha(git('show', MERGE + ':' + name)) == expected, 'Merge source hash differs: ' + name)
theorem_rows = [line for line in report_merge.decode().splitlines() if re.match(r'^\| `(?:(?:private|protected|noncomputable) )*(?:theorem|lemma) ', line)]
need(len(theorem_rows) == 926, 'Theorem row count changed')

review_rows = json.loads((PIN_FOLDER / 'review-source-comparison.json').read_text())['files']
for row in review_rows:
    need(sha(git('show', MERGE + ':' + row['path'])) == row['pinned_sha256'], 'Reviewed input differs: ' + row['path'])
need(git('status', '--porcelain') == b'', 'Checkout changed during reconciliation')

record = {
    'scope': 'Independent remote/default-head and merge-tree/input reconciliation. The independent full gate, AST check and cold public wrapper executed at the candidate, not the merge commit.',
    'status': 'PASS',
    'recorded_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'repository': 'clpi/software-compilers-lose-info',
    'default_branch': 'master',
    'observed_remote_default_head': MERGE,
    'candidate_checked_pin': CANDIDATE,
    'actual_merge_pin': MERGE,
    'tree': TREE,
    'identical_tree': True,
    'parents': [BASE, CANDIDATE],
    'remote_signature_status': 'GitHub reports verified=true, reason=valid; local raw object exactly matches its payload/signature and commit hash.',
    'merge_raw_object_sha256': sha(raw_commit),
    'candidate_gate_receipt_sha256': sha(receipt_path.read_bytes()),
    'gate_inputs_compared': len(comparisons),
    'lean_source_hashes_compared': len(source_fingerprints),
    'theorem_rows_preserved': len(theorem_rows),
    'reviewed_fingerprints_compared': len(review_rows),
    'census_sha256': sha(report_merge),
    'candidate_checkout_unchanged_and_clean': True,
    'remote_urls': {
        'default_branch': 'https://api.github.com/repos/clpi/software-compilers-lose-info/branches/master',
        'merge_commit': 'https://api.github.com/repos/clpi/software-compilers-lose-info/git/commits/' + MERGE
    },
    'source_fingerprints': source_fingerprints,
    'remaining_evidence': 'Actual merge-pin hosted CI is separate and was in progress when this reconciliation began; the six-file family adoption must use this actual merge pin.'
}
path = OUT / 'reconciliation.json'
path.write_text(json.dumps(record, indent=2) + '\n')
print(json.dumps({k: v for k, v in record.items() if k != 'source_fingerprints'}, indent=2))
print('receipt_sha256=' + sha(path.read_bytes()))
