# Gaps register — the software proof family

The single consolidated list of every open gap the census lanes have
found across the estate, with ownership and the autonomous lane that
covers or monitors each. The autonomous watch
(`scripts/estate_watch.py`, hourly via `.github/workflows/estate-watch.yml`)
monitors pin movement and expands the register 24/7 by discovering
new `software-*` repos. The CI gate in each proof repo
(e.g. `software-is-more-traceable-than-you-think/.github/workflows/check.yml`)
runs the repo's own gates on every push and twice daily, so receipts
cannot drift silently. Theorem-level census claims remain a human or
AI census lane; the watch never fabricates them.

## Open gaps

| # | Gap | Where | Owner | Autonomous coverage | Status |
|---|---|---|---|---|---|
| G1 | EXTERNAL_CAPTURE: connecting real executions to complete, truthful witnesses (the lifting/kernel-boundary-sensing obligation) is stated, never formalized | software-is-more-traceable-than-you-think | repo claim | CI gate keeps the boundary labels compiling; no workflow can close a sensing obligation | open by design — the claim's named premise |
| G2 | The frozen snapshot inputs (witnesses.json, steps.json, accounting.json) are out-of-tree: build.py's four-run byte-identity and extract.py's grain check are not reproducible from the repo | software-is-more-traceable-than-you-think | data lane | watch monitors the tree for landed inputs; census verifies artifacts' internal integrity at every pin (done: 0 mismatches) | open — artifact-integrity verified, reproduction blocked on data landing |
| G3 | Lane 9 census pin and 101-problem corpus: SOURCE_UNAVAILABLE, excluded from reproduction claims (79 synthetic pairs retained) | software-is-more-traceable-than-you-think | external corpus | CI subsumption campaign re-asserts the honest limits on every run | open — externally unavailable, honestly labeled |
| G4 | WEAKER_RECORDED_PROVENANCE: recorded identity, ordered prerequisites, contributor recovery proven; Python semantic refinement open | software-is-more-traceable-than-you-think | repo claim | standing counterexample retained in-tree; CI compiles it | open by design |
| G5 | idol-semi and semi-persistent gates: recorded green at 508d7c66 but UNVERIFIED by independent re-run (host disk quota blocked the toolchain extraction) | idol-semi lane | verification lane | watch monitors the repos; re-run blocked on environment | open — environment-blocked |
| G6 | Fresh-head re-census owed after every pin movement of every proof repo (the watch deltas) | estate-wide | census lanes | the autonomous watch records movements, appends owed marks, and opens the PR; theorem-level re-census stays the human/AI lane | automated movement detection live; census queue managed per movement |
| G7 | PR #8 (traceable declaration appendix) pending merge | software-is-a-closed-loop | maintainer | watch cannot merge (branch protection by design) | awaiting merge |
| G8 | Store-level snapshot evidence (hypergraph, grain map) is execution-verified, not Lean-proven | software-is-more-traceable-than-you-think | proof lane | CI gate; artifact integrity verified at every census | open by design — the repo says so plainly |
| G9 | GitHub Actions budget exhausted in the org: the gate CI runs on the target repo were not started ("an Actions budget is preventing further use"). The workflows are correct; they resume when budget lands. The estate-watch runs that did execute caught a real stale-lease push bug, now fixed | org-wide | maintainer (billing) | both workflows verified by execution in the census lane; the watch's first live runs exercised discovery, delta-append, and commit, and surfaced the push bug that is now fixed | environment-blocked — resumes on budget |

## Standing boundaries (not gaps — labeled by the repos themselves)

- QUERY_DOMAIN: finite-record query exactness ≠ equality of arbitrary
  characteristic functions (extra-bit counterexample in-tree).
- CURRENT_MONOTONICITY: active derived views need not grow
  monotonically (short-pin counterexample; retained history is the
  append-only object).
- Shared-diamond and subsumption bounds do not promise free output
  materialization or a universal wall-time speedup.

## Register

`watch-register.json` holds one entry per family repo with its
last-observed default-branch pin. The watch expands it autonomously:
new `clpi/software-*` repos are discovered and added on every run;
moved pins generate a census delta and an owed re-census mark.
