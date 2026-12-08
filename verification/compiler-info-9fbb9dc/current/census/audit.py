import collections, datetime, hashlib, json, pathlib, re, subprocess, time

ROOT = pathlib.Path('/workspace/scratch/af1b200b54f8')
SOURCE = ROOT / 'software-compilers-lose-info'
OUT = ROOT / 'independent-census'
LEAN = pathlib.Path('/workspace/scratch/d199a892543d/lean-4.19.0-linux/bin/lean')
PIN = '9fbb9dc87409a0a18e637273c0e728fea81f68de'
TREE = 'fc6285500a2a2bce37edbf1ba06f5787c00b475b'

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    tree = json.loads((ROOT / 'evidence-recovery/source-tree.json').read_text())
    assert tree['sha'] == TREE and not tree['truncated']
    entries = {e['path']: e for e in tree['tree'] if e['type'] == 'blob'}
    lean_files = sorted(name for name in entries if name.endswith('.lean'))
    assert lean_files == sorted(p.relative_to(SOURCE).as_posix() for p in SOURCE.rglob('*.lean'))
    for name in lean_files + ['PROOF_STRENGTH.md']:
        b = (SOURCE / name).read_bytes()
        assert hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest() == entries[name]['sha'], name
    report = (SOURCE / 'PROOF_STRENGTH.md').read_text()
    inventory, fingerprints, rows = {}, {}, {}
    current = None
    for line in report.splitlines():
        m = re.fullmatch(r'### (.+\.lean) — (\d+) theorems', line)
        if m:
            current = m[1]
            assert current not in rows
            rows[current] = []
        m = re.fullmatch(r'\| `((?:theorem|lemma) .+)` \| ([^|]+) \| (.+) \|', line)
        if m:
            assert current
            rows[current].append({'statement':m[1].replace('\\|','|'), 'classification':m[2].strip(), 'strength_note':m[3].strip()})
        m = re.fullmatch(r'\| `(.+\.lean)` \| (\d+) \| (\d+) \| READ — .+ \|', line)
        if m:
            assert m[1] not in inventory
            inventory[m[1]] = (int(m[2]),int(m[3]))
        m = re.fullmatch(r'\| `(.+\.lean)` \| `([0-9a-f]{64})` \|', line)
        if m:
            assert m[1] not in fingerprints
            fingerprints[m[1]] = m[2]
    assert set(lean_files) == set(inventory) == set(fingerprints)
    assert set(rows) <= set(lean_files)
    source_hashes = {name: sha(SOURCE/name) for name in lean_files}
    assert source_hashes == fingerprints
    bundle = json.loads((ROOT / 'evidence-recovery/pr6-evidence.json').read_text())['files']
    historical = json.loads(bundle['independent/census/execution.json'])
    assert historical['source_sha256'] == source_hashes
    assert historical['report_sha256'] == sha(SOURCE/'PROOF_STRENGTH.md')
    names, attrs, private = [], [], []
    for name in lean_files:
        data = rows.get(name, [])
        assert inventory[name] == (len(data),0), name
        for item in data:
            assert item['classification'] and item['strength_note']
            assert ':' in item['statement']
        text = (SOURCE/name).read_text()
        for n, line in enumerate(text.splitlines(),1):
            m = re.match(r'\s*(@\[[^\]]+\]\s*)?(private\s+)?theorem\s+([^\s:{(]+)',line)
            if m:
                names.append((name,m[3]))
                if m[1]: attrs.append({'file':name,'line':n,'name':m[3]})
                if m[2]: private.append({'file':name,'line':n,'name':m[3]})
    assert len(names) == sum(len(v) for v in rows.values()) == 926
    assert len(attrs) == 6 and len(private) == 5
    extractor = bundle['independent/method/IndependentCensus.lean'].replace('/workspace/scratch/fd71d82d18da/recovered-toolchains/independent/lean-4.19.0-linux',str(LEAN.parent.parent))
    (OUT/'IndependentCensus.lean').write_text(extractor)
    generated = OUT/'headers'
    generated.mkdir(exist_ok=True)
    command = [str(LEAN),'-j1','-DwarningAsError=true','--run',str(OUT/'IndependentCensus.lean')]
    for i, name in enumerate(lean_files):
        output = generated/f'Headers{i:03}.lean'
        output.write_text('import Lean\nimport Std\n\n'+''.join(r['statement']+' := by exact True.intro\n' for r in rows.get(name,[])))
        command += [str(SOURCE/name),str(output)]
    start = time.monotonic()
    with (OUT/'parser.stdout.jsonl').open('w') as stdout, (OUT/'parser.stderr.log').open('w') as stderr:
        result = subprocess.run(command,cwd=SOURCE,stdout=stdout,stderr=stderr)
    assert result.returncode == 0, result.returncode
    parsed = [json.loads(line) for line in (OUT/'parser.stdout.jsonl').read_text().splitlines()]
    assert len(parsed) == len(lean_files)
    for name, item in zip(lean_files,parsed):
        assert item['file'] == str(SOURCE/name)
        assert len(item['declarations']) == len(rows.get(name,[]))
        assert [row['name'] for row in item['declarations']] == item['matching_rendered_signature_ASTs']
    assert source_hashes == {name:sha(SOURCE/name) for name in lean_files}
    counts = collections.Counter(r['classification'] for values in rows.values() for r in values)
    receipt = dict(schema='compiler-census-independent-recheck-v1',verdict='PASS',started_at_utc=started,finished_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),source_pin=PIN,source_tree=TREE,lean_files=len(lean_files),explicit_theorems=926,lemma_declarations=0,signature_AST_matches=sum(len(item['matching_rendered_signature_ASTs']) for item in parsed),missing_classification_rows=0,missing_strength_note_rows=0,source_unchanged=True,source_git_blob_identity='ALL MATCH',source_sha256=source_hashes,report_sha256=sha(SOURCE/'PROOF_STRENGTH.md'),historical_independent_census_hashes_match=True,watch_undercount_explanation='Six attribute-prefixed @[simp] theorem declarations in RobustPolicy.lean are omitted by the watch regex. Five private declarations are included in its 920 count.',watch_missing_declarations=attrs,private_declarations=private,classifications=dict(sorted(counts.items())),parser_method='Recovered Lean module parser with only toolchain path changed; source and displayed census signatures compared structurally; ignores source positions and optional Term.let semicolon child.',parser_method_sha256=sha(OUT/'IndependentCensus.lean'),runner_sha256=sha(pathlib.Path(__file__)),lean_sha256=sha(LEAN),lean_version=subprocess.check_output([str(LEAN),'--version'],text=True).strip(),parser_stdout_sha256=sha(OUT/'parser.stdout.jsonl'),parser_stderr_sha256=sha(OUT/'parser.stderr.log'),elapsed_seconds=time.monotonic()-start,boundary='Parsing and byte identity check only. This is not a new whole proof-gate execution; kernel and runtime results are separately recorded at their original revisions.')
    (OUT/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps({k:v for k,v in receipt.items() if k not in ['source_sha256','classifications']},indent=2))

if __name__ == '__main__': main()
