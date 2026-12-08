import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('audit', Path(__file__).with_name('audit.py'))
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


class AuditTests(unittest.TestCase):
    def test_exhaustive_dependency_cones(self):
        names = 'abc'
        pairs = list(itertools.product(names, repeat=2))
        # Independent fixed point oracle; includes self edges and cycles.
        for mask in range(1 << len(pairs)):
            edges = {n: [] for n in names}
            for i, (a, b) in enumerate(pairs):
                if mask & (1 << i):
                    edges[a].append(b)
            for smask in range(1 << len(names)):
                seeds = {n for i, n in enumerate(names) if smask & (1 << i)}
                closure = set(seeds)
                for _ in names:
                    closure |= {n for n in names if set(edges[n]) & closure}
                self.assertEqual(audit.affected(edges, seeds), closure)

    def test_plan(self):
        old = {'src/a.lean': 'a', 'src/b.lean': 'b', 'docs/claim.md': 'd'}
        rules = {'parse': {'identity': 'p', 'prefixes': ['src/a.lean']},
                 'proof': {'identity': 'q', 'requires': ['parse'], 'prefixes': ['src/b.lean']},
                 'report': {'identity': 'r', 'requires': ['proof'], 'prefixes': ['docs']},
                 'independent': {'identity': 's', 'prefixes': ['other']},
                 'all': {'identity': 't'}}
        def plan(new, modified=None, context='ctx', verified=None):
            return audit.plan(old, new, rules, rules if modified is None else modified, 'ctx', context,
                              list(rules) if verified is None else verified)
        self.assertEqual(plan(old)['recheck'], [])
        self.assertEqual(plan({**old, 'src/a.lean': 'changed'})['recheck'], ['all', 'parse', 'proof', 'report'])
        self.assertEqual(plan({**old, 'docs/new.md': 'new'})['recheck'], ['all', 'report'])
        self.assertEqual(plan({k: v for k, v in old.items() if k != 'src/b.lean'})['recheck'], ['all', 'proof', 'report'])
        self.assertEqual(plan(old, context='other')['recheck'], sorted(rules))
        self.assertEqual(plan(old, verified=['all', 'proof', 'report', 'independent'])['recheck'], ['parse', 'proof', 'report'])
        self.assertEqual(plan(old, {**rules, 'parse': {**rules['parse'], 'identity': 'v2'}})['recheck'], ['parse', 'proof', 'report'])
        self.assertEqual(plan(old, {**rules, 'new': {'identity': 'n'}})['recheck'], ['new'])
        self.assertFalse(plan(old)['qualification_granted'])
        with self.assertRaises(audit.Rejected):
            plan(old, {**rules, 'bad': {'identity': 'x', 'requires': ['absent']}})
        # bool and int are not the same input identity.
        self.assertEqual(audit.plan({'x': True}, {'x': 1}, {'r': {'identity': 'r'}}, {'r': {'identity': 'r'}}, 'c', 'c', ['r'])['recheck'], ['r'])

    def test_checkout_attacks(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            def git(*args):
                return subprocess.check_output(['git', '-C', d, *args], stderr=subprocess.DEVNULL).decode().strip()
            git('init', '-q')
            (root / 'A.lean').write_text('theorem x : True := True.intro\n')
            (root / '.gitignore').write_text('hidden.lean\n')
            (root / 'PROOF_STRENGTH.md').write_text('report\n')
            git('add', '.')
            git('-c', 'user.name=Test', '-c', 'user.email=test@example.invalid', 'commit', '-qm', 'initial')
            pin = git('rev-parse', 'HEAD')
            tree = git('rev-parse', 'HEAD^{tree}')
            good = audit.snapshot(root, pin, tree)
            self.assertEqual(len(good['files']), 3)
            def rejects():
                with self.assertRaises(audit.Rejected):
                    audit.snapshot(root, pin, tree)
            (root / 'hidden.lean').write_text('axiom y : False\n')
            rejects()
            (root / 'hidden.lean').unlink()
            (root / 'other.lean').write_text('theorem y : True := True.intro\n')
            rejects()
            (root / 'other.lean').unlink()
            (root / 'PROOF_STRENGTH.md').write_text('forged report\n')
            rejects()
            git('checkout', '--', 'PROOF_STRENGTH.md')
            (root / 'A.lean').chmod(0o755)
            rejects()
            (root / 'A.lean').chmod(0o644)
            (root / 'A.lean').unlink()
            rejects()
            (root / 'A.lean').symlink_to(root / 'PROOF_STRENGTH.md')
            rejects()
            (root / 'A.lean').unlink()
            git('checkout', '--', 'A.lean')
            with self.assertRaises(audit.Rejected):
                audit.snapshot(root, '0' * 40, tree)
            with self.assertRaises(audit.Rejected):
                audit.snapshot(root, pin, '0' * 40)
            self.assertEqual(audit.snapshot(root, pin, tree), good)
            (root / 'later.md').write_text('new commit\n')
            git('add', '.')
            git('-c', 'user.name=Test', '-c', 'user.email=test@example.invalid', 'commit', '-qm', 'later')
            rejects()

    def test_frozen_manifest_and_complete_source(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / 'source'
            family = Path(d) / 'family'
            bundle = family / 'verification/compiler-info-9fbb9dc'
            root.mkdir()
            bundle.mkdir(parents=True)
            def git(*args):
                return subprocess.check_output(['git', '-C', str(root), *args], stderr=subprocess.DEVNULL).decode().strip()
            git('init', '-q')
            (root / 'A.lean').write_text('theorem x : True := True.intro\n')
            (root / 'PROOF_STRENGTH.md').write_text('report\n')
            git('add', '.')
            git('-c', 'user.name=Test', '-c', 'user.email=test@example.invalid', 'commit', '-qm', 'initial')
            pin, tree = git('rev-parse', 'HEAD'), git('rev-parse', 'HEAD^{tree}')
            identity = audit.snapshot(root, pin, tree)['files']
            def write(name, value):
                p = bundle / name
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(json.dumps(value) + '\n')
            write('current/input-reconciliation.json', {'A.lean': {'bytes': identity['A.lean']['bytes'], 'sha256': identity['A.lean']['sha256'], 'git_blob_sha1': identity['A.lean']['oid']}})
            write('current/census/receipt.json', {'source_sha256': {'A.lean': identity['A.lean']['sha256']}})
            (bundle / 'verify_bundle.py').write_text('print(\'{"verdict":"PASS","proof_gate_executed":false,"optional_source_inputs_verified":1,"exact_theorem_rows":1}\')\n')
            files = {p.relative_to(bundle).as_posix(): {'bytes': p.stat().st_size, 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()} for p in bundle.rglob('*') if p.is_file()}
            write('bundle-manifest.json', {'source_pin': pin, 'source_census_sha256': identity['PROOF_STRENGTH.md']['sha256'], 'files': files})
            raw = (bundle / 'bundle-manifest.json').read_bytes()
            blob = hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest()
            with patch.multiple(audit, SOURCE_PIN=pin, SOURCE_TREE=tree, MANIFEST_BLOB=blob):
                result = audit.frozen(family, root)
                self.assertEqual(result['tracked_files'], 2)
                self.assertFalse(result['proof_gate_executed'])
                original_walk = audit.os.walk
                def failed_walk(path, *args, **kwargs):
                    if path == bundle:
                        kwargs['onerror'](PermissionError('denied bundle traversal'))
                    return original_walk(path, *args, **kwargs)
                with patch.object(audit.os, 'walk', side_effect=failed_walk):
                    with self.assertRaises(PermissionError):
                        audit.frozen(family, root)
                (root / 'hidden.lean').write_text('extra')
                with self.assertRaises(audit.Rejected):
                    audit.frozen(family, root)
                (root / 'hidden.lean').unlink()
                (bundle / 'verify_bundle.py').write_text('raise Exception("must not execute")')
                with self.assertRaises(audit.Rejected):
                    audit.frozen(family, root)
                (bundle / 'bundle-manifest.json').write_text('{}')
                with self.assertRaises(audit.Rejected):
                    audit.frozen(family, root)

    def test_drift(self):
        a, b, c = ('a' * 40, 'b' * 40, 'c' * 40)
        pins = {'one': a, 'two': b, 'old': a, 'missing': b}
        observed = {'one': {'kind': 'default', 'commit': a, 'tree': c},
                    'two': {'kind': 'default', 'commit': a, 'tree': c},
                    'old': {'kind': 'historical', 'reason': 'branch only'},
                    'missing': {'kind': 'unavailable', 'reason': 'denied'}}
        self.assertEqual(audit.drift(pins, observed)['counts'], {'same-pin': 1, 'recensus-required': 1, 'historical': 1, 'unavailable': 1})
        for altered in ({k: v for k, v in observed.items() if k != 'two'}, {**observed, 'extra': observed['one']}, {**observed, 'one': {'kind': 'default', 'commit': a}}):
            with self.assertRaises(audit.Rejected):
                audit.drift(pins, altered)

    def test_strict_drift_replay(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            pins = {'one': 'a' * 40}
            obs = {'one': {'kind': 'default', 'commit': 'a' * 40, 'tree': 'b' * 40}}
            (root / 'pins').write_text(json.dumps({'census_pins': pins}))
            (root / 'obs').write_text(json.dumps(obs))
            result = audit.drift(pins, obs)
            expected = root / 'expected'
            expected.write_text(json.dumps(result))
            command = [__import__('sys').executable, '-I', str(Path(__file__).with_name('audit.py')), 'drift',
                       str(root / 'pins'), str(root / 'obs'), '--expect', str(expected)]
            self.assertEqual(subprocess.run(command, capture_output=True).returncode, 0)
            result['qualification_granted'] = 0
            expected.write_text(json.dumps(result))
            self.assertNotEqual(subprocess.run(command, capture_output=True).returncode, 0)
            expected.write_text('{"qualification_granted":true,"qualification_granted":false}')
            self.assertNotEqual(subprocess.run(command, capture_output=True).returncode, 0)

    def test_duplicate_and_nonfinite_json(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'x.json'
            for body in ('{"a":1,"a":2}', '{"a":NaN}', '{"a":1e999}'):
                path.write_text(body)
                with self.assertRaises(audit.Rejected):
                    audit.read(path)


if __name__ == '__main__':
    unittest.main(verbosity=2)
