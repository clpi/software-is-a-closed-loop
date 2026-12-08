#!/usr/bin/env python3
"""Nonauthor final gate: fresh detached checkout and independently pinned inputs."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time

SOURCE = Path('/workspace/scratch/fdf08bb121e5/strengthening/wave6-source')
OUTPUT = Path('/workspace/scratch/fdf08bb121e5/strengthening/wave6-independent-review')
LEAN = Path('/workspace/scratch/fd71d82d18da/recovered-toolchains/independent/lean-4.19.0-linux/bin/lean')


def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def git(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('pin')
    args = parser.parse_args()
    assert re.fullmatch('[0-9a-f]{40}', args.pin)
    folder = OUTPUT / ('pin-' + args.pin[:12])
    folder.mkdir()
    temporary = Path(tempfile.mkdtemp(prefix='compiler-policy-independent-' + args.pin[:12] + '-'))
    checkout = temporary / 'checkout'
    subprocess.run(['git', 'clone', '--no-local', '--no-checkout', str(SOURCE), str(checkout)], check=True)
    subprocess.run(['git', '-C', str(checkout), 'checkout', '--detach', args.pin], check=True)
    assert git(checkout, 'rev-parse', 'HEAD').decode().strip() == args.pin
    assert git(checkout, 'status', '--porcelain') == b''
    started = utc()
    execution = {
        'reviewer': 'fresh nonauthor final_independent_review',
        'pin': args.pin,
        'tree': git(checkout, 'rev-parse', 'HEAD^{tree}').decode().strip(),
        'parents': git(checkout, 'show', '-s', '--format=%P', 'HEAD').decode().strip().split(),
        'checkout': str(checkout),
        'clone_command': ['git', 'clone', '--no-local', '--no-checkout', str(SOURCE), str(checkout)],
        'lean': str(LEAN),
        'lean_sha256': hashlib.sha256(LEAN.read_bytes()).hexdigest(),
        'toolchain': subprocess.check_output([str(LEAN), '--version'], text=True).strip(),
        'command': ['sh', 'check.sh'],
        'started_utc': started,
        'clean_before': True,
    }
    (folder / 'started.json').write_text(json.dumps(execution, indent=2) + '\n')
    env = os.environ.copy()
    env['LEAN'] = str(LEAN)
    env['PATH'] = str(LEAN.parent) + os.pathsep + env.get('PATH', '')
    clock = time.monotonic()
    with (folder / 'full-gate.log').open('w') as log:
        process = subprocess.Popen(['sh', 'check.sh'], cwd=checkout, env=env,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
        for line in process.stdout:
            log.write(line)
            log.flush()
            print(line, end='', flush=True)
        code = process.wait()
    execution.update(finished_utc=utc(), elapsed_seconds=time.monotonic() - clock,
                     exit_code=code, clean_after=git(checkout, 'status', '--porcelain') == b'')
    gate = checkout / '.gate'
    if gate.exists():
        shutil.copytree(gate, folder / 'gate-logs')
    receipt = gate / 'receipt.json'
    if code == 0:
        data = json.loads(receipt.read_text())
        assert data['verdict'] == 'PASS'
        comparison = {}
        for name, expected in data['inputs'].items():
            blob_hash = hashlib.sha256(git(checkout, 'show', args.pin + ':' + name)).hexdigest()
            local_hash = hashlib.sha256((checkout / name).read_bytes()).hexdigest()
            assert blob_hash == local_hash == expected, name
            comparison[name] = {'receipt': expected, 'pinned_blob': blob_hash, 'checkout': local_hash}
        (folder / 'input-comparison.json').write_text(json.dumps(comparison, indent=2) + '\n')
        execution.update(
            receipt_sha256=hashlib.sha256(receipt.read_bytes()).hexdigest(),
            full_gate_sha256=hashlib.sha256((folder / 'full-gate.log').read_bytes()).hexdigest(),
            gated_inputs=len(data['inputs']), lean_files=data['lean_files'],
            explicit_theorems_and_lemmas=data['declared_theorems_and_lemmas'],
            safe_constants=data['safe_constants'], theorem_constants=data['theorem_constants'],
            rejected_controls=len(data['negative_controls']), input_reconciliation='PASS')
    (folder / 'execution.json').write_text(json.dumps(execution, indent=2) + '\n')
    print(json.dumps(execution), flush=True)
    raise SystemExit(code)


if __name__ == '__main__':
    main()
