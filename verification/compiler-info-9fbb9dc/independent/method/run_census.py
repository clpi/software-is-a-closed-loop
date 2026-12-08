#!/usr/bin/env python3
"""Independently reparse every source theorem and its displayed census signature."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
import time

HERE = Path(__file__).resolve().parent
LEAN = Path('/workspace/scratch/fd71d82d18da/recovered-toolchains/independent/lean-4.19.0-linux/bin/lean')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    argument_parser = argparse.ArgumentParser()
    argument_parser.add_argument('root', type=Path)
    argument_parser.add_argument('output', type=Path)
    args = argument_parser.parse_args()
    root = args.root.resolve()
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    report = root / 'PROOF_STRENGTH.md'
    report_before = sha(report)
    clean_before = subprocess.check_output(['git', '-C', str(root), 'status', '--porcelain']) == b''
    rows = {}
    inventory = {}
    fingerprints = {}
    current = None
    for line in report.read_text().splitlines():
        section = re.fullmatch(r'### (.+\.lean) — (\d+) theorems', line)
        if section:
            current = section.group(1)
            assert current not in rows, current
            rows[current] = []
        declaration = re.fullmatch(r'\| `((?:theorem|lemma) .+)` \| ([^|]+) \| (.+) \|', line)
        if declaration:
            assert current is not None
            rows[current].append(declaration.group(1).replace('\\|', '|'))
        item = re.fullmatch(r'\| `(.+\.lean)` \| (\d+) \| (\d+) \| READ — .+ \|', line)
        if item:
            assert item.group(1) not in inventory
            inventory[item.group(1)] = (int(item.group(2)), int(item.group(3)))
        fingerprint = re.fullmatch(r'\| `(.+\.lean)` \| `([0-9a-f]{64})` \|', line)
        if fingerprint:
            assert fingerprint.group(1) not in fingerprints
            fingerprints[fingerprint.group(1)] = fingerprint.group(2)
    files = sorted(str(path.relative_to(root)) for path in root.rglob('*.lean')
                   if path.relative_to(root).parts[0] != '.git')
    assert all((root / name).is_file() and not (root / name).is_symlink() for name in files)
    assert files and set(files) == set(inventory) == set(fingerprints)
    assert set(rows) <= set(files)
    before = {name: sha(root / name) for name in files}
    assert before == fingerprints
    for name in files:
        statements = rows.get(name, [])
        assert inventory[name][0] == sum(s.startswith('theorem ') for s in statements), name
        assert inventory[name][1] == sum(s.startswith('lemma ') for s in statements), name
        assert inventory[name][1] == 0, 'independent parser must be extended before claiming lemma coverage'
    temporary = Path(tempfile.mkdtemp(prefix='independent-census-signatures-'))
    command = [str(LEAN), '-j1', '-DwarningAsError=true', '--run', str(HERE / 'IndependentCensus.lean')]
    for index, name in enumerate(files):
        generated = temporary / f'Headers{index:03}.lean'
        # Only the parser runs on these bodies. No theorem is elaborated or claimed from them.
        generated.write_text('import Lean\nimport Std\n\n' + ''.join(
            statement + ' := by exact True.intro\n' for statement in rows.get(name, [])))
        command.extend([str(root / name), str(generated)])
    clock = time.monotonic()
    with (output / 'parser.stdout.jsonl').open('w') as stdout, (output / 'parser.stderr.log').open('w') as stderr:
        process = subprocess.run(command, cwd=root, stdout=stdout, stderr=stderr)
    result = {
        'reviewer': 'fresh nonauthor final_independent_review',
        'root': str(root),
        'head': subprocess.check_output(['git', '-C', str(root), 'rev-parse', 'HEAD'], text=True).strip(),
        'clean_before': clean_before,
        'clean_after': subprocess.check_output(['git', '-C', str(root), 'status', '--porcelain']) == b'',
        'source_identity': 'Per-file source hashes and report hash identify this read snapshot; HEAD identifies it only when the checkout is clean.',
        'report_sha256': report_before,
        'extractor_sha256': sha(HERE / 'IndependentCensus.lean'),
        'runner_sha256': sha(Path(__file__)),
        'lean': str(LEAN),
        'lean_sha256': sha(LEAN),
        'exit_code': process.returncode,
        'elapsed_seconds': time.monotonic() - clock,
        'method': 'Lean module parser, independent signature-tail and declaration-value ranges; every displayed one-line signature reparsed and compared structurally to the original signature AST',
        'ignored_AST_difference': 'Only source-position metadata and the optional semicolon child of a four-child Term.let are omitted from structural equality.',
        'source_sha256': before,
    }
    if process.returncode == 0:
        parsed = [json.loads(line) for line in (output / 'parser.stdout.jsonl').read_text().splitlines()]
        assert len(parsed) == len(files)
        for name, item in zip(files, parsed):
            assert item['file'] == str(root / name)
            assert len(item['declarations']) == inventory[name][0]
            assert len(item['matching_rendered_signature_ASTs']) == len(item['declarations'])
            assert [row['name'] for row in item['declarations']] == item['matching_rendered_signature_ASTs']
        assert {name: sha(root / name) for name in files} == before
        assert sha(report) == report_before
        result.update(verdict='PASS', lean_files=len(files),
                      theorem_statements=sum(len(item['declarations']) for item in parsed),
                      lemma_statements=0, unread_files=0, source_and_report_unchanged=True,
                      signature_AST_matches=sum(len(item['matching_rendered_signature_ASTs']) for item in parsed),
                      stdout_sha256=sha(output / 'parser.stdout.jsonl'))
    else:
        result['verdict'] = 'FAIL'
    (output / 'execution.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'source_sha256'}, indent=2), flush=True)
    raise SystemExit(process.returncode)


if __name__ == '__main__':
    main()
