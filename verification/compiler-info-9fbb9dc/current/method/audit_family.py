import datetime, difflib, hashlib, json, pathlib, re

ROOT = pathlib.Path('/workspace/scratch/af1b200b54f8')
FAMILY = ROOT/'software-is-a-closed-loop'
SOURCE = ROOT/'software-compilers-lose-info'
OUT = ROOT/'independent-census'
PIN = '9fbb9dc87409a0a18e637273c0e728fea81f68de'
BASE = '5fa40b2d45584e8a84f51d2833bd1c1b4d0abbae'
OLD = 'f531e31a4e647461a28228e4b9d64f40d1782908'
PRIMARY = ['README.md','census.md','census/software-compilers-lose-info.md','proof-strength.md','synthesis.md','synthesis-pins.json']

def sha(b): return hashlib.sha256(b).hexdigest()

def git_blob(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()

def theorem_rows(s):
    result = {}
    current = None
    for line in s.splitlines():
        m = re.fullmatch(r'### (.+\.lean) — (\d+) theorems',line)
        if m:
            current = m[1]
            assert current not in result
            result[current] = []
        if line.startswith('| `theorem ') or line.startswith('| `lemma '):
            assert current
            result[current].append(line)
    return result

def fingerprints(s): return dict(re.findall(r'^\| `(.+\.lean)` \| `([a-f0-9]{64})` \|$',s,re.M))

def main():
    entries = json.loads((ROOT/'evidence-recovery/family-base-files-latest.json').read_text())
    before = {e['path']:e['content'] for e in entries}
    for e in entries:
        assert git_blob(e['content'].encode()) == e['sha'], e['path']
    after = {name:(FAMILY/name).read_text() for name in PRIMARY}
    for name in PRIMARY: assert PIN in after[name],name
    src = (SOURCE/'PROOF_STRENGTH.md').read_text()
    adopted = after['census/software-compilers-lose-info.md']
    assert theorem_rows(src) == theorem_rows(adopted)
    count = sum(len(v) for v in theorem_rows(src).values())
    assert count == 926
    assert fingerprints(src) == fingerprints(adopted)
    assert len(fingerprints(src)) == 71
    historical = FAMILY/'census/history/software-compilers-lose-info-before-9fbb9dc.md'
    assert historical.read_bytes() == before['census/software-compilers-lose-info.md'].encode()
    oldpins=json.loads(before['synthesis-pins.json']); newpins=json.loads(after['synthesis-pins.json'])
    assert oldpins['census_pins']['software-compilers-lose-info'] == OLD
    assert newpins['census_pins']['software-compilers-lose-info'] == PIN
    assert newpins['heads']['software-compilers-lose-info'] == PIN
    newpins['census_pins']['software-compilers-lose-info'] = OLD
    assert newpins == oldpins
    assert before['synthesis-pins.json'].replace('"software-compilers-lose-info": "'+OLD+'"','"software-compilers-lose-info": "'+PIN+'"',1) == after['synthesis-pins.json']
    # Remove only the new target-specific README insertion; all original bytes remain.
    readme=after['README.md']; start=readme.index('## Current compiler-information census — 2026-12-07\n'); end=readme.index('## The closed loop, in one paragraph\n',start)
    assert readme[:start]+readme[end:] == before['README.md']
    # Identify changes independently by old and new compiler-only section boundaries.
    boundaries = {
        'proof-strength.md': ('## software-compilers-lose-info — pin ', '## software-is-more-traceable-than-you-think'),
        'synthesis.md': ('Stages 2, 4, and 5 — software-compilers-lose-info, ', 'Stages 3 and 4 — software-is-more-traceable-than-you-think,')}
    sections={}
    for name,(start_marker,end_marker) in boundaries.items():
        old,new=before[name],after[name]
        oa=old.index(start_marker);ob=old.index(end_marker,oa);na=new.index(start_marker);nb=new.index(end_marker,na)
        assert old[:oa] == new[:na] and old[ob:] == new[nb:], name
        sections[name]={'old_target_sha256':sha(old[oa:ob].encode()),'new_target_sha256':sha(new[na:nb].encode()),'unchanged_prefix_sha256':sha(old[:oa].encode()),'unchanged_suffix_sha256':sha(old[ob:].encode())}
    # Census changes consist only of an initial target notice and the old compiler entry.
    old=before['census.md'];new=after['census.md']
    opcodes=[op for op in difflib.SequenceMatcher(a=old.splitlines(keepends=True),b=new.splitlines(keepends=True),autojunk=False).get_opcodes() if op[0]!='equal']
    assert len(opcodes)==2, opcodes
    oldlines=old.splitlines(keepends=True);newlines=new.splitlines(keepends=True)
    additions=[]
    for tag,oa,ob,na,nb in opcodes:
        removed=''.join(oldlines[oa:ob]);added=''.join(newlines[na:nb])
        if tag=='insert':
            assert oa<=2 and '## Current targeted compiler recensus — 2026-12-07' in added
        else:
            assert tag=='replace' and removed.startswith('- software-compilers-lose-info (private)')
            assert removed.count('\n')==3 and added.startswith('- software-compilers-lose-info (private)')
        assert PIN in added
        additions.append({'kind':tag,'old_lines':[oa+1,ob],'new_lines':[na+1,nb],'removed_sha256':sha(removed.encode()),'added_sha256':sha(added.encode())})
    # No unresolved candidate self-reference or relative source-repository path remains.
    assert 'THIS COMMIT' not in adopted
    relative=[target for _,target in re.findall(r'\[([^\]]+)\]\(([^)]+)\)',adopted) if not re.match(r'^[A-Za-z]+:|^#',target)]
    assert set(relative)=={'history/software-compilers-lose-info-before-9fbb9dc.md','../verification/compiler-info-9fbb9dc/README.md'},relative
    evidence=FAMILY/'verification/compiler-info-9fbb9dc/README.md'
    receipt=dict(schema='compiler-family-adoption-independent-review-v1',verdict='PASS',checked_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),family_base=BASE,source_pin=PIN,source_tree='fc6285500a2a2bce37edbf1ba06f5787c00b475b',primary_files=PRIMARY,explicit_theorem_rows_preserved=count,source_fingerprints_preserved=71,source_census_sha256=sha(src.encode()),all_six_primary_placements_name_source_pin=True,only_machine_readable_change='census_pins.software-compilers-lose-info: '+OLD+' -> '+PIN,unrelated_pin_keys_and_values_unchanged=True,unrelated_pin_bytes_unchanged=True,unrelated_document_text_unchanged=True,dated_watch_history_unchanged=True,prior_annex_preserved_verbatim=True,prior_annex_sha256=sha(historical.read_bytes()),unresolved_source_self_references=0,evidence_readme_exists=evidence.is_file(),evidence_link_status='PRESENT' if evidence.is_file() else 'PENDING: root is populating evidence; primary-file review is complete',section_comparisons=sections,census_edits=additions,files={name:{'base_sha256':sha(before[name].encode()),'candidate_sha256':sha(after[name].encode())} for name in PRIMARY},review_scope='Six primary document placements, exact current source census/fingerprints, prior annex, unrelated text/pins, dated watch history, and source claim boundaries. Evidence directory and future remote publication are separate checks.',method_sha256=sha(pathlib.Path(__file__).read_bytes()))
    (OUT/'family-adoption-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps({k:v for k,v in receipt.items() if k not in ['section_comparisons','census_edits','files']},indent=2))

if __name__=='__main__': main()
