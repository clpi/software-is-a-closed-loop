#!/usr/bin/env python3
"""Exact checkout admission and conservative incremental evidence planning.

No result of this tool is a proof, a kernel run, or a claim of semantic equivalence.
"""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
from collections import deque


class Rejected(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Rejected(message)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f'duplicate key: {key}')
        result[key] = value
    return result


def read(path):
    def invalid(value):
        raise Rejected(f'nonfinite JSON: {value}')
    def finite_float(value):
        number = float(value)
        require(math.isfinite(number), f'nonfinite JSON: {value}')
        return number
    return json.loads(Path(path).read_text(encoding='utf-8'),
                      object_pairs_hook=unique, parse_constant=invalid, parse_float=finite_float)


def oid(value, size=40):
    return isinstance(value, str) and re.fullmatch(f'[0-9a-f]{{{size}}}', value) is not None


def validpath(name):
    return (isinstance(name, str) and bool(name) and not name.startswith('/')
            and all(part not in ('', '.', '..', '.git') for part in name.split('/'))
            and '\x00' not in name and '\\' not in name)


def git(root, *args):
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    env.update(GIT_NO_REPLACE_OBJECTS='1', GIT_CONFIG_NOSYSTEM='1',
               GIT_CONFIG_GLOBAL=os.devnull, GIT_OPTIONAL_LOCKS='0')
    return subprocess.check_output(['git', '-C', str(root), *args], env=env)


def snapshot(root, pin, tree=None):
    """Check ALL committed paths and ALL actual paths, including ignored files.

    A caller supplies the expected commit from a trusted independent observation.
    Reject symlinks, submodules, special files and incomplete checkouts rather than
    silently narrowing the claim. No repository code is executed.
    """
    root = Path(root).resolve(strict=True)
    require(Path(os.fsdecode(git(root, 'rev-parse', '--show-toplevel').rstrip(b'\n'))).resolve() == root,
            'not the checkout root')
    algorithm = git(root, 'rev-parse', '--show-object-format').decode().strip()
    require(algorithm in ('sha1', 'sha256'), 'unsupported Git object format')
    size = 40 if algorithm == 'sha1' else 64
    require(oid(pin, size), 'expected full immutable commit ID')
    head = git(root, 'rev-parse', 'HEAD').decode().strip()
    require(head == pin, f'head mismatch: {head} != {pin}')
    actual_tree = git(root, 'rev-parse', 'HEAD^{tree}').decode().strip()
    require(oid(actual_tree, size) and (tree is None or actual_tree == tree), 'tree mismatch')
    expected = {}
    for entry in git(root, 'ls-tree', '-r', '-z', '--full-tree', pin).split(b'\0'):
        if not entry:
            continue
        metadata, name = entry.split(b'\t', 1)
        mode, kind, identity = metadata.decode('ascii').split()
        name = name.decode('utf-8', errors='strict')
        require(validpath(name) and name not in expected, f'invalid/duplicate path: {name!r}')
        require(kind == 'blob' and mode in ('100644', '100755') and oid(identity, size),
                f'unsupported committed entry: {name} ({mode} {kind})')
        expected[name] = {'mode': mode, 'oid': identity}

    def scan():
        found = set()
        def fail(error):
            raise error
        for directory, dirs, files in os.walk(root, followlinks=False, onerror=fail):
            directory = Path(directory)
            if directory == root:
                dirs[:] = [d for d in dirs if d != '.git']
                files = [f for f in files if f != '.git']
            for name in dirs + files:
                path = directory / name
                mode = path.lstat().st_mode
                require(not stat.S_ISLNK(mode), f'symlink: {path.relative_to(root)}')
                require(stat.S_ISDIR(mode) if name in dirs else stat.S_ISREG(mode),
                        f'nonregular entry: {path.relative_to(root)}')
            found.update((directory / name).relative_to(root).as_posix() for name in files)
        require(found == set(expected), f'inventory mismatch: missing={sorted(set(expected)-found)} extra={sorted(found-set(expected))}')

    scan()
    for name, item in expected.items():
        path = root / name
        with path.open('rb') as stream:
            before = os.fstat(stream.fileno())
            digest = hashlib.new(algorithm)
            digest.update(f'blob {before.st_size}\0'.encode('ascii'))
            sha = hashlib.sha256()
            count = 0
            for block in iter(lambda: stream.read(1024 * 1024), b''):
                digest.update(block)
                sha.update(block)
                count += len(block)
            after = os.fstat(stream.fileno())
        require((before.st_size, before.st_mtime_ns, before.st_ctime_ns, before.st_ino) ==
                (after.st_size, after.st_mtime_ns, after.st_ctime_ns, after.st_ino), f'file changed during read: {name}')
        require(count == before.st_size and digest.hexdigest() == item['oid'], f'blob mismatch: {name}')
        require(bool(before.st_mode & stat.S_IXUSR) == (item['mode'] == '100755'), f'mode mismatch: {name}')
        item.update(bytes=count, sha256=sha.hexdigest())
    scan()
    require(git(root, 'rev-parse', 'HEAD').decode().strip() == pin, 'head changed during check')
    return {'schema': 'checkout-v1', 'commit': pin, 'tree': actual_tree,
            'object_format': algorithm, 'files': expected}


def affected(edges, seeds):
    """Least dependency-closed set containing seeds (edges consumer -> prerequisite)."""
    require(set(seeds) <= set(edges), 'seed not in graph')
    reverse = {key: set() for key in edges}
    for consumer, deps in edges.items():
        for dep in deps:
            require(dep in edges, f'unknown prerequisite: {consumer} -> {dep}')
            reverse[dep].add(consumer)
    dirty = set(seeds)
    todo = deque(dirty)
    while todo:
        for consumer in reverse[todo.popleft()] - dirty:
            dirty.add(consumer)
            todo.append(consumer)
    return dirty


def plan(old_files, new_files, old_rules, new_rules, old_context, new_context, verified):
    """Plan (not admission) from externally authenticated complete inventories.

    File identities are opaque comparable values. Rules default to all files;
    optional prefixes are a caller-supplied scope premise, never inferred to
    be complete. A context change forces fresh execution. A missing prior
    qualified result is dirty even if every byte is unchanged.
    """
    def validate(rules):
        require(isinstance(rules, dict), 'rules must be an object')
        for name, rule in rules.items():
            require(isinstance(name, str) and name and isinstance(rule, dict), 'bad rule')
            require(set(rule) <= {'requires', 'prefixes', 'identity'}, f'unknown rule field: {name}')
            require(isinstance(rule.get('identity'), str) and bool(rule['identity']), f'missing rule identity: {name}')
            deps = rule.get('requires', [])
            require(isinstance(deps, list) and all(isinstance(d, str) and d in rules for d in deps)
                    and len(set(deps)) == len(deps), f'invalid dependencies: {name}')
            if 'prefixes' in rule:
                prefixes = rule['prefixes']
                require(isinstance(prefixes, list) and bool(prefixes) and all(validpath(p) for p in prefixes)
                        and len(set(prefixes)) == len(prefixes), f'invalid prefixes: {name}')
    validate(old_rules)
    validate(new_rules)
    require(isinstance(verified, (list, set)) and all(isinstance(k, str) for k in verified)
            and set(verified) <= set(old_rules), 'unknown previously verified unit')
    require(isinstance(old_files, dict) and isinstance(new_files, dict)
            and all(validpath(k) for k in set(old_files) | set(new_files)), 'invalid file inventory')
    require(isinstance(old_context, str) and bool(old_context) and isinstance(new_context, str) and bool(new_context),
            'explicit execution context identities required')
    def canonical(value):
        return json.dumps(value, sort_keys=True, allow_nan=False, separators=(',', ':'))
    changed = {p for p in old_files.keys() | new_files.keys()
               if p not in old_files or p not in new_files or canonical(old_files[p]) != canonical(new_files[p])}
    reasons = {}
    for name, rule in new_rules.items():
        why = []
        if old_context != new_context:
            why.append('context changed')
        if name not in verified:
            why.append('prior qualification unavailable')
        if old_rules.get(name) != rule:
            why.append('rule or dependency declaration changed')
        prefixes = rule.get('prefixes')
        hits = sorted(p for p in changed if prefixes is None or
                      any(p == prefix or p.startswith(prefix + '/') for prefix in prefixes))
        if hits:
            why.append({'changed_inputs': hits})
        if why:
            reasons[name] = why
    dirty = affected({k: v.get('requires', []) for k, v in new_rules.items()}, reasons)
    return {'scope': 'planning only; reuse requires authenticated prior evidence and complete declared dependencies',
            'changed': sorted(changed), 'removed_units': sorted(old_rules.keys() - new_rules.keys()),
            'direct_reasons': reasons, 'recheck': sorted(dirty),
            'reuse_eligible': sorted(set(new_rules) - dirty),
            'qualification_granted': False}


def drift(pins, observations):
    """Coverage is exact over supplied census identities; historical != current."""
    require(isinstance(pins, dict) and isinstance(observations, dict) and set(pins) == set(observations),
            'observation/census coverage mismatch')
    rows = {}
    for name, prior in sorted(pins.items()):
        require(oid(prior), f'invalid census pin: {name}')
        row = observations[name]
        require(isinstance(row, dict), f'invalid observation: {name}')
        kind = row.get('kind')
        if kind == 'default':
            require(set(row) == {'kind', 'commit', 'tree'} and oid(row['commit']) and oid(row['tree']), f'invalid default observation: {name}')
            state = 'same-pin' if row['commit'] == prior else 'recensus-required'
        elif kind in ('historical', 'unavailable'):
            require(set(row) == {'kind', 'reason'} and isinstance(row['reason'], str) and bool(row['reason']), f'invalid refusal: {name}')
            state = kind
        else:
            raise Rejected(f'unknown observation kind: {name}')
        rows[name] = {'census': prior, **row, 'state': state}
    return {'scope': 'census keys only; not an estate-wide content sweep or proof rerun', 'rows': rows,
            'counts': {state: sum(r['state'] == state for r in rows.values())
                       for state in ('same-pin', 'recensus-required', 'historical', 'unavailable')},
            'qualification_granted': False}


# The historic verifier is kept byte-for-byte. This adapter adds a trust anchor
# and full source identity before invoking that checked, frozen entrypoint.
SOURCE_PIN = '9fbb9dc87409a0a18e637273c0e728fea81f68de'
SOURCE_TREE = 'fc6285500a2a2bce37edbf1ba06f5787c00b475b'
MANIFEST_BLOB = '222210e94d2c8f875e90d3c89a94bcd617a1e11c'


def frozen(family, source):
    family, source = Path(family).resolve(strict=True), Path(source).resolve(strict=True)
    identity = snapshot(source, SOURCE_PIN, SOURCE_TREE)
    bundle = family / 'verification/compiler-info-9fbb9dc'
    raw = (bundle / 'bundle-manifest.json').read_bytes()
    require(hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest() == MANIFEST_BLOB,
            'frozen manifest does not match the published Git blob')
    manifest = read(bundle / 'bundle-manifest.json')
    require(manifest['source_pin'] == SOURCE_PIN, 'manifest pin mismatch')
    expected = manifest['files']
    require(isinstance(expected, dict) and all(validpath(k) for k in expected), 'invalid manifest paths')
    found = set()
    def fail(error):
        raise error
    for directory, dirs, files in os.walk(bundle, followlinks=False, onerror=fail):
        for name in dirs + files:
            path = Path(directory) / name
            require(not path.is_symlink(), f'symlink in bundle: {path}')
            require(path.is_dir() if name in dirs else path.is_file(), f'nonregular bundle path: {path}')
        found.update((Path(directory) / name).relative_to(bundle).as_posix() for name in files)
    require(found == set(expected) | {'bundle-manifest.json'}, 'bundle inventory mismatch')
    for name, entry in expected.items():
        data = (bundle / name).read_bytes()
        require(len(data) == entry['bytes'] and hashlib.sha256(data).hexdigest() == entry['sha256'], f'bundle mismatch: {name}')
    inputs = read(bundle / 'current/input-reconciliation.json')
    for path, item in inputs.items():
        actual = identity['files'].get(path)
        require(actual is not None and actual['oid'] == item['git_blob_sha1'] and
                actual['bytes'] == item['bytes'] and actual['sha256'] == item['sha256'], f'input mismatch: {path}')
    census = read(bundle / 'current/census/receipt.json')
    lean_files = {p: v['sha256'] for p, v in identity['files'].items() if p.endswith('.lean')}
    require(lean_files == census['source_sha256'], 'complete Lean inventory differs from census')
    report = identity['files']['PROOF_STRENGTH.md']
    require(report['sha256'] == manifest['source_census_sha256'], 'source report changed')
    result = subprocess.check_output([sys.executable, '-I', str(bundle / 'verify_bundle.py'), '--source', str(source)])
    archived = json.loads(result, object_pairs_hook=unique)
    require(archived['verdict'] == 'PASS' and archived['proof_gate_executed'] is False and
            archived['optional_source_inputs_verified'] == len(inputs), 'unexpected archived check outcome')
    require(snapshot(source, SOURCE_PIN, SOURCE_TREE) == identity, 'source changed during verification')
    return {'verdict': 'PASS', 'scope': 'exact complete source checkout and frozen evidence integrity only',
            'commit': SOURCE_PIN, 'tree': SOURCE_TREE, 'tracked_files': len(identity['files']),
            'lean_files': len(lean_files), 'historical_inputs': len(inputs), 'bundle_files': len(expected),
            'historical_statement_rows': archived['exact_theorem_rows'], 'proof_gate_executed': False,
            'fresh_parser_executed': False, 'qualification_granted': False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cmds = parser.add_subparsers(dest='command', required=True)
    check = cmds.add_parser('snapshot')
    check.add_argument('root', type=Path)
    check.add_argument('pin')
    check.add_argument('--tree')
    diff = cmds.add_parser('plan')
    diff.add_argument('request', type=Path)
    frozen_check = cmds.add_parser('frozen')
    frozen_check.add_argument('family', type=Path)
    frozen_check.add_argument('source', type=Path)
    watch = cmds.add_parser('drift')
    watch.add_argument('pins', type=Path)
    watch.add_argument('observations', type=Path)
    watch.add_argument('--expect', type=Path, help='strictly replay a recorded drift result')
    args = parser.parse_args()
    if args.command == 'snapshot':
        result = snapshot(args.root, args.pin, args.tree)
    elif args.command == 'plan':
        result = plan(**read(args.request))
    elif args.command == 'frozen':
        result = frozen(args.family, args.source)
    else:
        result = drift(read(args.pins)['census_pins'], read(args.observations))
        if args.expect is not None:
            require(json.dumps(result, sort_keys=True, allow_nan=False) ==
                    json.dumps(read(args.expect), sort_keys=True, allow_nan=False),
                    'drift report differs from replay')
    print(json.dumps(result, indent=2, sort_keys=True, allow_nan=False))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, TypeError, KeyError, OSError, subprocess.SubprocessError) as error:
        print(f'REJECTED: {error}', file=sys.stderr)
        raise SystemExit(1)
