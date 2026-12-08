# Verification: exact inventory and incremental obligation planning

This is the standing executable continuation of the historical proof-strength reports. It does not change their claims, silently move their census pins, or equate a checksum with proof. A repository's source revision, evidence revision, execution context, rule identity, and qualification are different facts.

## Reproduce

From a trusted checkout of this repository:

```sh
python3 -I verification/live/test_audit.py
python3 -I -O verification/live/test_audit.py
# A specific historical scan, against its original census map:
git show 0936a921efd873bfbb54655713d1c41e4f242d3d:synthesis-pins.json > /tmp/census-pins.json
python3 -I verification/live/audit.py drift /tmp/census-pins.json verification/live/observations-2026-12-08.json
# A separately acquired, clean, immutable source checkout at a known pin:
python3 -I verification/live/audit.py snapshot /path/to/source FULL_COMMIT --tree FULL_TREE
# Compiler information loss: the old evidence bundle plus exact full checkout:
python3 -I verification/live/audit.py frozen . /path/to/software-compilers-lose-info
```

The snapshot command verifies all tracked regular files from the Git tree against raw checkout bytes and execution modes, and refuses missing or extra files (including ignored and untracked files), symlinks, submodules, special files, and unsupported paths. It is intentionally strict: acquire a separate checkout, not a dirty build directory. It supports SHA-1 and SHA-256 Git object formats and records SHA-256 byte digests in addition to Git blob identities. Git executable, object database, operating system, and a quiescent checkout are trusted inputs; this is not an atomic snapshot of an actively mutating adversarial filesystem. It does not execute repository code.

The frozen adapter binds the historical manifest to its published Git blob, validates the exact evidence inventory, validates the complete source checkout at the previously established immutable commit/tree, reconciles all 136 historical gate inputs and every Lean path/hash, and verifies the source report before invoking the byte-matched historical verifier. It explicitly returns no new parser or proof-gate execution. The historical archive is unchanged.

## Incremental planning

`audit.py plan request.json` consumes the following fields:

```json
{
  "old_files": {"src/A.lean": "old-identity", "docs/claim.md": "same-identity"},
  "new_files": {"src/A.lean": "new-identity", "docs/claim.md": "same-identity"},
  "old_rules": {
    "parse": {"identity": "parser-v1", "prefixes": ["src"]},
    "report": {"identity": "report-v1", "requires": ["parse"], "prefixes": ["docs"]}
  },
  "new_rules": {
    "parse": {"identity": "parser-v1", "prefixes": ["src"]},
    "report": {"identity": "report-v1", "requires": ["parse"], "prefixes": ["docs"]}
  },
  "old_context": "pinned-toolchain-and-environment",
  "new_context": "pinned-toolchain-and-environment",
  "verified": ["parse", "report"]
}
```

File maps may come from the files projection of separately verified snapshots. Repository paths can be prefixed by repository identity to express dependencies across several complete snapshots. Each rule defaults to the entire file inventory unless explicit prefixes narrow it; such narrowing is a premise, not a proof of dependency completeness. An unknown prerequisite rejects instead of silently disappearing. A changed execution context, new or changed rule, missing prior qualification, or changed input seeds invalidation. Added, removed and changed paths all participate. Reverse dependency reachability computes the least set containing these seeds and closed under the declared consumers, including cyclic graphs. Units outside that set are **eligible for reuse**, never automatically qualified. No proof result is created by this planner. For deterministic rules over complete declared dependencies with correct prior evidence and unchanged context, the closure is the minimal conservative recheck set under these rules: every seed must be included; every reachable consumer must be included by induction on path length; the returned set contains no other units. This is a mathematical argument and an executable finite-model check, not a new Lean theorem, a runtime optimum, or a universal semantic-change detector.

## Actual observations (UTC 2026-12-08)

The original census map at family commit `0936a921efd873bfbb54655713d1c41e4f242d3d` contains 42 labels. Every label was addressed, by individually reading 41 repository default commits and their trees from GitHub and retaining the single historical branch label separately. Observations are point-in-time reads, not an atomic estate snapshot. Of the 41 observed defaults, 13 match their census pin and 28 differ. The latter need a recensus or separately checked carryover; their previous proof evidence is not discarded or advanced on this basis. These are only the pre-existing census labels, not a fresh discovery of every repository or every Lean file in the estate.

- [Exact observations](observations-2026-12-08.json)
- [Computed drift report](drift-2026-12-08.json)
- [Fresh compiler source tree reconciliation](compiler-inventory-2026-12-08.json)

The compiler-information source head was `9fbb9dc87409a0a18e637273c0e728fea81f68de`; all 1,024 recursive tree entries (992 tracked regular files and 32 directories), all 136 historical input blob IDs/sizes, and all 71 Lean source paths match the preserved records. This uses fresh remote object metadata, not a fresh 992-file local byte rehash, Lean parse or kernel run. The prior 926-theorem census and proof-gate receipts retain their exact historical scope. The family head advanced after this observation; the drift report is tied to the original map rather than rewritten as if observed again.

## Falsification and boundaries

The seven test groups execute in ordinary and optimized isolated Python; the dependency-cone test compares 512 three-node directed graphs (including self-edges) times eight seed sets against an independently written fixed-point oracle, for 4,096 configurations per execution. Tests cover real temporary Git repositories, ignored/untracked Lean insertion, missing files, forged reports, mode changes, symlinks, wrong commits/trees, later commits, missing prior evidence, changed rule/context, invalid dependencies, duplicate and nonfinite JSON (including numeric overflow), strict typed replay, directory traversal failure, and anchored-manifest/evidence substitution. The frozen-adapter execution test uses a synthetic fixture; the live compiler repository's full source bytes are not locally available in this run. The live reconciliation above is separately measured.

The standing CI runs these tests and replays the dated report. It does not impersonate the source repository's proof gate. New source census validity still requires a current parser/signature census and proof execution at the intended pin; this repository cannot access the other private source repository through its default workflow token. No external credentials or workflow-secret changes are introduced.
