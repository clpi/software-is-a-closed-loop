# Census — software-is-a-closed-loop (its own proof-bearing content)

Replaced at the 2026-12-15 20:05 re-synthesis, per the procedure in resynthesis.md. Earlier census text stands in the repo history, not as current claims here.

## Pin and identity

- Census pin and enumerated live head: fe72b0d4ddf895005edd2833325148c6b605220f
- Prior recorded head: c52b94635463f4a6fc7d4f45a4f2089f258537e5
- Visibility: public. Default branch: master.
- The five commits between the heads are the 19:05 watch landing itself; seven files changed, none added, none removed, no Lean file among them. Both whole trees were read: 190 entries and 162 files at each, neither truncated, and every Lean file is byte-identical blob for blob.
- This repo is the synthesis host. Theorem statements and verification artifacts it carries for other repos are counted at their homes, never here. This annex censuses only its own proof-bearing content.

## Theorems, premises, and axioms

Seventeen theorem declarations in three Lean files, read and parsed at the census pin with comments blanked, namespaces tracked, and binder groups and types split per declaration; a raw declaration scan agreed on the count. Thirteen carry binder groups, thirty groups in all. There is no standing variable declaration, no lemma, no custom axiom declaration, and no unfinished proof token; every theorem carries a proof body. The loom file uses undeclared type names in its pattern definitions, left to the language's implicit binding. Premises and side conditions are exactly the binder groups below, beside the scope premises named after the evidence. Sixteen axiom print lines stand in the sources and their values are recorded in the tree transcripts; the exact publication theorem has no printed axiom line, so its axiom state is unknown.

Declaration evidence, one line per theorem:

```text
examples/BatchTuning.lean:20 theorem BatchTuning.one_step | variables in scope: (none declared) | binders: (limit s : Size) (ok : feasible limit s = true) | type: feasible limit (step limit s) = true ∧ calls (step limit s) ≤ calls s | axioms in tree transcript: none
examples/BatchTuning.lean:24 theorem BatchTuning.fixed_optimum | variables in scope: (none declared) | binders: (limit start : Size) (ok : feasible limit start = true) | type: let winner := loop limit start 3; feasible limit winner = true ∧ step limit winner = winner ∧ ∀ q, feasible limit q = true → calls winner ≤ calls q | axioms in tree transcript: none
examples/BatchTuning.lean:35 theorem BatchTuning.before_after | variables in scope: (none declared) | binders: (none) | type: trace = [one,two,four,four] ∧ calls one = 8 ∧ calls four = 2 ∧ calls eight = 1 ∧ feasible four eight = false ∧ feasible two four = false | axioms in tree transcript: none
examples/loom/Loom.lean:21 theorem Loom.agrees | variables in scope: (none declared) | binders: (p : Pattern O F) (o : O) | type: accepts p o (row p o) | axioms in tree transcript: none
examples/loom/Loom.lean:26 theorem Loom.refuses | variables in scope: (none declared) | binders: (p : Pattern O F) (o : O) {stated : F} (h : stated ≠ p.derive o) | type: ¬ accepts p o stated | axioms in tree transcript: none
examples/loom/Loom.lean:31 theorem Loom.sampled | variables in scope: (none declared) | binders: (p : Pattern O F) (o : O) | type: sample p o = row p o | axioms in tree transcript: none
examples/loom/Loom.lean:45 theorem Loom.bar | variables in scope: (none declared) | binders: (none) | type: row gemm 431 = 647 | axioms in tree transcript: none
examples/loom/Loom.lean:48 theorem Loom.miss | variables in scope: (none declared) | binders: (none) | type: ¬ accepts gemm 431 646 | axioms in tree transcript: none
examples/loom/Loom.lean:51 theorem Loom.half | variables in scope: (none declared) | binders: (none) | type: row call 73 = 37 | axioms in tree transcript: none
examples/range-ledger/Settlement.lean:19 theorem RangeLedger.Settlement.publish_exact | variables in scope: (none declared) | binders: (p : Nat → Int) | type: publish (leftPage p) (midPage p) (rightPage p) = some (page 0 4096 (p 4096 - p 0)) | axioms in tree transcript: no printed axiom line in the tree transcript; axiom state unknown
examples/range-ledger/Settlement.lean:27 theorem RangeLedger.Settlement.external_publish | variables in scope: (none declared) | binders: (p : Nat → Int) (x y z : Int) (hx : valid p (page 0 3072 x)) (hy : valid p (page 1024 3072 y)) (hz : valid p (page 1024 4096 z)) | type: publish (page 0 3072 x) (page 1024 3072 y) (page 1024 4096 z) = some (page 0 4096 (LinearProvenance.eval p LinearProvenance.folded)) | axioms in tree transcript: propext, Quot.sound
examples/range-ledger/Settlement.lean:39 theorem RangeLedger.Settlement.release_reuse | variables in scope: (none declared) | binders: (p d : Nat → Int) | type: publish (leftPage (CertificateReuse.update p d)) (midPage (CertificateReuse.update p d)) (rightPage (CertificateReuse.update p d)) = publish (leftPage p) (midPage p) (rightPage p) ↔ d 0 = d 4096 | axioms in tree transcript: propext, Classical.choice, Quot.sound
examples/range-ledger/Settlement.lean:50 theorem RangeLedger.Settlement.ledger_determines | variables in scope: (none declared) | binders: (p q : Nat → Int) (same : Identifiable.agrees catalog p q) | type: Identifiable.total p 0 4096 = Identifiable.total q 0 4096 | axioms in tree transcript: propext, Classical.choice, Quot.sound
examples/range-ledger/Settlement.lean:59 theorem RangeLedger.Settlement.bank_venue | variables in scope: (none declared) | binders: (p : Nat → Int) (s : AdaptiveReads.Plan) (ok : AdaptiveReads.correct s) | type: (AdaptiveReads.run p AdaptiveReads.four).1 = LinearProvenance.eval p LinearProvenance.folded ∧ (AdaptiveReads.run p AdaptiveReads.four).2.length ≤ (AdaptiveReads.run p s).2.length | axioms in tree transcript: propext, Classical.choice, Quot.sound
examples/range-ledger/Settlement.lean:64 theorem RangeLedger.Settlement.overlap_is_essential | variables in scope: (none declared) | binders: (missing : OverlapPlan.Page) | type: (∀ j, j ≠ missing → OverlapPlan.read (fun _ => 0) j = OverlapPlan.read (OverlapPlan.other missing) j) ∧ OverlapPlan.other missing 4096 - OverlapPlan.other missing 0 ≠ 0 | axioms in tree transcript: none
examples/range-ledger/Settlement.lean:70 theorem RangeLedger.Settlement.validate_implementation | variables in scope: (none declared) | binders: (p : Nat → Int) (f : IntervalBasis.Answer) (shape : IntervalBasis.additive f) (units : IntervalBasis.singletons 4096 f (Identifiable.total p)) | type: publish (leftPage p) (midPage p) (rightPage p) = some (page 0 4096 (f 0 4096)) | axioms in tree transcript: propext, Quot.sound
examples/range-ledger/Settlement.lean:80 theorem RangeLedger.Settlement.build_amortization | variables in scope: (none declared) | binders: (queries : Nat) | type: 4096 + 3 + 3*queries < 4096*queries ↔ 2 ≤ queries | axioms in tree transcript: propext, Classical.choice, Quot.sound
```

## Controls, refusals, and disproofs

No standalone disproof of a family claim stands in this repo. Refusal content stands inside the theorems: a figure differing from its derivation is refused, the concrete drifted figure is refused, sizes beyond the cap are infeasible in the trace theorem, and a missing overlap page is shown essential by a second world agreeing on every other page. Controls in the tree: the tuning transcript records a rejected control advancing beyond the cap; the range runner applies a mutation removing the orientation reversal and requires the checker to refuse it, beside an independent replay; the loom gate regenerates its artifacts, requires byte-identical regeneration, reproduces standing verdicts, checks rows and held-out cases by an independent decimal path, and runs drift controls in both directions.

## Scope premises and non-claims

The tuning example uses batch width as the latency bound, exactly eight records, and the four named divisors; it establishes no wall-clock result and does not authorize reuse across a changed contract. The range example counts logical row reads and writes under named catalogs; a persisted final-answer cache is a different contract, and filesystem pages, database time, provenance validation, and elapsed time carry different costs. The loom premises are the five cells' standing verdicts as recorded elsewhere, and its projection is over the contract value only, never over measured results. Nothing here proves anything about any other repo.

## State

Proven at the census pin as complete Lean source with the runs recorded in the tree transcripts on Lean 4.19.0, warnings as errors in the check runners, at the axiom states above. This watch did not rerun a checker or a repo build gate, so the gate state is the recorded transcript state, not a fresh verification by this watch. No declaration was lost or gained since the prior recorded head.

## Watch delta — 2026-12-26, 22:13 UTC, the autonomous lane

The auto watch recorded the live head of clpi/software-is-a-closed-loop moved from `bf853f51e9f73b1025ce6b20efbeb1908069ddf8` to `9b57c50fc989c6e2457fb3ced9c99b6323c3ba3c`. Mechanical counts at the fresh head by the auto watch: 162 files in the tree, 3 of them Lean. A full theorem-level re-census at the fresh head is owed; the pin in the ledger moves with it or the run record says why not.
