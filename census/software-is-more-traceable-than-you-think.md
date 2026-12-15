Fresh-head re-census — pin af06d67 (master, 2026-12-14; the owed re-census the watch deltas below demand)
=============================================================================================

The target repo's head moved from the census pin 8f6a1280 through its
own two-voice return-proof repair, the HeadedReturn development, the
cumulative incremental hypergraph pipeline, stable provenance, active
queries, component subsumption, and the merge of this census's own
control fixes (PR #11, commit b4b7e24, merged as af06d67). This
section is the full mechanical re-census at that head, executed by the
same census that wrote the 8f6a1280 census below.

**Files and declarations.** 89 Lean files: 20 in proof/ (322 authored
theorem/lemma declarations), 3 authored in examples/ (14 declarations)
plus 11 generated receipt files, 1 in incremental/ (a schema file, 0
declarations), 10 authored in subsumption/ (225 declarations) plus 45
generated receipt files. Authored declarations total 561; the
kernel-level inventory (generated and private included, by the repo's
own audit) is 3,347; source-text theorem/lemma statements across all
89 files total 2,242 by this census's mechanical extraction — the
difference between 2,242 and 3,347 is declarations the kernel counts
beyond source-text statements (programmatically generated ones).
Every one of the 2,242 source-text declarations is enumerated with
its one-line statement in the appendix file
census/software-is-more-traceable-than-you-think-declarations.md,
file by file, as the standing census order demands.

**Hygiene, rescanned by this census over all 89 files:** zero sorry,
zero axiom declarations, zero native_decide / implemented_by / extern
/ unsafe / admit tokens. The repo's own gate agrees: "Gate passed: 89
Lean files, warnings as errors, fresh imports, no prohibited proof
tokens", "Kernel theorem audit: 3347 theorem declarations", "Axiom
subset check passed: every repository theorem uses only [propext,
Quot.sound]" — executed by this census at the fresh head with the
pinned toolchain (Lean 4.19.0), not relayed. The full examples gate
also ran green end to end, including the subsumption campaign: both
evidence verifications report status PASS, with the campaign's own
honest limits recorded verbatim ("lane9_101_reproduction":
"SOURCE_UNAVAILABLE", "native_execution_repeated_by_this_check":
false, 79 synthetic pairs, 162 recorded native runs checked as
receipts).

**The return-premise repair, verified against this census's earlier
finding.** The repo's own two-voice review (proof/REPORT.md) removed
the old returns_head — citing this census's dominated-point finding
and the boundary its counterexample established — and replaced it
with: an unconditional executable-extraction theorem with no
propositional hypotheses (`contributor_isSome`: the recursive union
fold and the first-success stream search agree, for every supplied
lifting, stream, and derivation); an explicitly named weaker
recorded-edge recovery theorem (`returns_recorded_edge_weaker`);
a head-recovery theorem for the concrete `recordLift` construction
(`returns_recorded_head`); and the HeadedReturn closure development
under explicit per-event headed/closed/grounded conditions, with ten
standing return controls attacking each condition. The unrestricted
naive strengthening is stated in-repo as false, exactly matching this
census's independent counterexample. This is the family's improving
bar met in full: stronger conclusions, weaker hypotheses, the premise
labels explicit.

**Named weaker/open labels the repo now carries in its own reports**
(each a standing boundary, not an overclaim): WEAKER_RECORDED_PROVENANCE
(recorded identity, ordered prerequisites, contributor recovery —
Python semantic refinement open); QUERY_DOMAIN (finite-record query
exactness is not equality of arbitrary characteristic functions;
extra-bit counterexample); CURRENT_MONOTONICITY (active derived views
need not grow monotonically; short-pin counterexample; retained
history is the append-only object); EXTERNAL_CAPTURE (no theorem
authenticates an observation, proves an instrumenter complete, or
makes recorded premises causally necessary, sufficient, or truthful).

**Manifest verification, executed by this census:** the repo's
source-manifest receipt (proof/SOURCE-SHA256.txt) was verified entry
by entry against the tree. Finding at af06d67: the two example gates
changed by merged PR #11 hash-mismatched their manifest entries, and
the new examples/mutation.patch was absent from audit.py's manifest
list (the range-ledger patch was listed; the invoice patch was not) —
the receipts had not been regenerated when PR #11 landed. Fix landed
as the target repo's PR #12 (branch vibe/receipt-refresh-3b6486,
commit 551676a, verified green by this census: gate exit 0 over all
89 files, 243 manifest entries all re-verified, platform audit PASS).

**Dead-premise scan at the fresh head:** every theorem and lemma
signature across all authored files scanned for underscore-named
(unread) hypotheses — zero, so no returns_head-class decoration
remains in the tree. **Data artifacts at the fresh head:** the
landed hypergraph.json still hashes to the verified content address
a847fb54…29ea5, and results.json is byte-unchanged since the
integrity recheck.

**Work orders from the 8f6a1280 census: all four closed.** Dominated
point — closed by the two-voice repair above. Gate coverage — closed
by proof/audit.py (fresh-build compile of every file, escape scan,
kernel-level enumeration, per-theorem axiom audit), independently run
green by this census. patch-binary dependency and the un-reproducible
invoice control — closed by merged PR #11, verified firing under this
census's runs ("Rejected control: omit the signature from an override
trace (Lean exit 1).", "Rejected control: use the wrong middle bridge
for the chain decoder.").

**Name verdict at the fresh head:** still a weaker statement than the
name, but wider and more honest than at the first pin — the fold
model's losslessness, order/duplication/time independence, and
retraction exactness stand (now plus the executable contributor
equivalence), and the executed lane has grown an incremental
implementation with byte-exact legacy agreement and Lean provenance
receipts; but the real-execution lifting remains an explicitly named
open obligation (EXTERNAL_CAPTURE), the recorded-provenance result is
explicitly weaker than semantic provenance, and the store-level
snapshot evidence remains execution-verified, not proven. No
dishonest overclaim: the repo now labels every boundary itself.

**Ledger row at the fresh head:** pin af06d67 · 89 Lean files (all
scanned; census read the authored proof set in full and the
generated receipts mechanically) · 561 authored theorem/lemma
declarations (322 proof + 14 examples + 225 subsumption); 3,347
kernel-level including generated · hygiene 0 sorry / 0 custom axioms /
0 escapes (audit gate + census scan agree) · gate GREEN under this
census's independent full run at the fresh head (audit.py: 89 files,
warnings as errors, axiom subset {propext, Quot.sound}; all example
gates incl. the subsumption campaign PASS with controls firing) ·
work orders: all four census orders closed (two in-repo stronger, two
via merged PR #11) · name: weaker statement proven, now with the
lifting premise and every weaker-than-it-looks result labeled by the
repo itself (WEAKER_RECORDED_PROVENANCE, QUERY_DOMAIN,
CURRENT_MONOTONICITY, EXTERNAL_CAPTURE).

---

The sections below are the 2026-11-18 census at pin 8f6a1280, kept as
the record of that pin.

Sweep re-census at the landed head. It supersedes the first census of
this repo, taken at pin 4420fb1e before the proof landed: that census
recorded the thesis as not landed, with only the invoice example in
tree. Between 4420fb1e and the current head the repo gained its
witness-store hypergraph, its grain map, its Lean proof of platform
independence with adversarial controls, and the range-ledger
bridge-repair example.

## Pin and identity

- Live head (local clone, branch master, in sync with origin/master): `8f6a128069d0e68e97c4a69d78689c84350b0d2f`
- Visibility: private; default branch master. Archive description: the historical witness hypergraph of software at symbol grain — exact time, order independent, with a Lean proof that it holds independent of operating system, software, and language.
- Toolchain pin: `proof/lean-toolchain` = `leanprover/lean4:v4.19.0`. The examples carry no toolchain file; their recorded transcripts also say Lean 4.19.0.
- Files at the pin: README.md; `hypergraph/` (build.py, REPORT.md, hypergraph.json — the 10.9 MB built hypergraph over the frozen snapshot); `returns/` (extract.py, GRAINMAP.md, results.json); `proof/` (Traceability.lean, Controls.lean, check.sh, CHECK.log, REPORT.md, platform-audit.py, PLATFORM-AUDIT.log, lean-toolchain); `examples/` (InvoiceTrace.lean, check.sh, README.md, verification.txt, range-ledger/ with BridgeRepair.lean, check.sh, mutation.patch, README.md, verification.txt). Four Lean files, 726 lines total. A sibling-repo division of labor is stated in the README: this repo proves the witness-stream level and platform independence; the fold at the accounting level lives in software-is-quantifiable, the incremental hypergraph semantics in software-optimality.
- This census read all four Lean files in full. No file is UNREAD.

## The thesis, one sentence

Every execution appends witnesses to an append-only ledger, the accounting is a pure fold, so the historical witness hypergraph is a function of the witness set alone — independent of arrival order and of time, at symbol grain refined to the derivation step where a provable return needs it — and a return is provable when the exact premise set of any witnessed outcome is derivable from the hypergraph alone, the construction holding independent of operating system, software, and language.

## The two evidence lanes

The repo's claim splits into an executed lane and a proven lane, and
the README says plainly which is which.

- Executed, not proven: the hypergraph establishment over the frozen witness store (2,509 witnesses, 8,482 recorded join edges in; 20,480 nodes, 9,356 hyperedges out; construction run four times with byte-identical output including a shuffled and a duplicated feed; 719 classes re-derived from the hypergraph alone, identical) and the grain map (1,526 accounting entries: 1,522 provable returns at symbol grain, 4 at derivation-step grain, none failing). These are verified by running Python over a snapshot; nothing in the Lean imports or touches the store. The README also concedes the store's records carry no timestamp field: exact time in this store is the batch and its step index.

**This census re-verified the executed lane from the in-tree artifacts,
independently of the README's claims:** (a) `sha256sum hypergraph/hypergraph.json`
= `a847fb5465f743700f90b34b423444fa8441660b6854c53cd8f62aea58829ea5`, the
exact content address the README claims, and the JSON holds 20,480 nodes and
9,356 edges as claimed; (b) the node-kind histogram recomputed from
hypergraph.json matches hypergraph/REPORT.md line for line (witness 2509,
state 8555, join 8467, fact 180, class 719, procedure 16, batch 15, venue 10,
project 9; total 20480); (c) the grain map recomputed from
returns/results.json: `checked: 1526`, verdict histogram 1,522 `exact at symbol
grain` and 4 `exact at step grain`, 0 failing, exactly as the README states;
(d) the 4 step-grain entries are one class (`260b73ef…`, project idol, fact
`execution: idol-prof battery`) — GRAINMAP.md's "one refinement site" claim
confirmed in the data. What could NOT be re-executed: `build.py` and
`extract.py` themselves — their inputs (witnesses.json, steps.json,
accounting.json) are out-of-tree, so the four-run byte-identity claim and the
grain-checking logic rest on the reports and the landed artifacts, not on
reproducible in-tree evidence. That is the executed lane's standing gap.

**Artifact integrity, recomputed over the whole file (not relayed):**
(e) every one of the 20,480 node addresses and all 9,356 edge addresses
recomputes exactly from its own fields under the canonical encoding the
REPORT defines — 0 mismatches; the file is a byte-identical round trip of
the canonical writer, and both lists are sorted by address, so the sha256
is a function of content alone; (f) referential integrity over the whole
file: 0 dangling premises or conclusions; (g) the 719 class nodes carry
1,526 accounting-entry addresses, each exactly once, and the edge-kind
histogram (join 8467, derivation 719, boundary 170) matches the REPORT's
link table line for line; (h) cross-artifact consistency: the 1,526 entry
addresses in returns/results.json are the identical set the class nodes
carry, every result class label exists on a class node, and every result
entry is carried by its own class — the two lanes agree at full grain.
And (i): the executed lane's code implements the same fold the Lean
proves — build.py's join is a content-addressed set union (idempotent,
commutative by construction of the sorted serialization), time is marked
on nodes but never in an address, and the shuffled/duplicated feed modes
are the Python face of fold_ext/fold_append_self; extract.py path one
reads the hypergraph alone, which is the Python face of fold_edges.
- Proven: the witness-stream level — order independence, duplication independence, time independence, retraction exactness, and what the fold does and does not lose, quantified over arbitrary node, event, and time types and an arbitrary lifting; plus the invoice and range-ledger examples as checked worked instances. All 43 named theorems are listed below.

## Theorem census — 43 theorems, zero lemmas, four files

Strength columns: what each theorem concludes, what it assumes, and
whether any premise does the conclusion's work. A premise that
restates the conclusion is labeled PREMISE, per the family's
quantifiable claim-5 precedent. Axioms are as recorded in the repo's
committed gate log.

### proof/Traceability.lean — 20 theorems (the main construction)

Model: `Derivation Node` = a premise characteristic function plus a head, so a hyperedge carries its full premise set; `Graph Node` = node and derivation characteristic functions; `fold lift` = pointwise `join` over the stream under an arbitrary contribution assignment `lift : Ev → Graph Node`; `foldtimed` folds through the underlying events only, never reading time components.

| Theorem | Statement (one line) | Concludes / assumes / premise audit |
|---|---|---|
| bool_eq_of_agree | `(a = true ↔ b = true) → a = b` | Lemma-tool; assumes only the agreement. |
| graph_ext | pointwise node and edge agreement → `g = h` | Extensionality; no premises beyond the agreements. |
| join_assoc | `join (join a b) c = join a (join b c)` | Pure algebra; no premises. [Quot.sound] |
| join_comm | `join a b = join b a` | Pure algebra; no premises. [Quot.sound] |
| join_idem | `join a a = a` | Pure algebra; no premises. [Quot.sound] |
| join_empty_left | `join empty a = a` | Identity law; no premises. |
| join_empty_right | `join a empty = a` | Identity law; no premises. |
| fold_append | `fold lift (l₁ ++ l₂) = join (fold lift l₁) (fold lift l₂)` | Partition-recompute agreement; no premises. [propext, Quot.sound] |
| fold_nodes | node in fold ↔ some event of the stream contributes it | Losslessness, node face; no premises (quantified over arbitrary lift). [propext] |
| fold_edges | derivation in fold ↔ some event of the stream contributes it, premise set read off exactly as recorded | Losslessness, derivation face — the load-bearing theorem for premise-set recovery; no premises. [propext] |
| returns_head | `(fold lift l).nodes d.head = true → (∃ e, e ∈ l ∧ (lift e).edges d = true) → (fold lift l).edges d = true` | Concludes: a contributed derivation whose head is witnessed is present. Assumes: **PREMISE** — `contributed` restates the conclusion (presence of a contributed derivation is exactly fold_edges), and the proof is one line, `(fold_edges lift).mpr contributed`; the `_witnessed` hypothesis is not even read by the term. The "provable return" of a witnessed outcome is thus a corollary of losslessness, not an independent result. [propext] |
| fold_ext | `(∀ e, e ∈ l₁ ↔ e ∈ l₂) → fold lift l₁ = fold lift l₂` | **Order independence**: same membership (weaker than permutation) → equal hypergraphs; hypothesis is the intended grain. [propext, Quot.sound] |
| fold_perm | `l₁.Perm l₂ → fold lift l₁ = fold lift l₂` | Permutation independence; corollary of fold_ext. [propext, Quot.sound] |
| fold_append_self | `fold lift (l ++ l) = fold lift l` | Duplication independence; corollary. [propext, Quot.sound] |
| foldtimed_ext | timed streams with same underlying membership → equal timed folds | **Time independence, membership form**; time components never read. [propext, Quot.sound] |
| map_event | `(es.map fun e => Timed.mk e (t e)).map Timed.event = es` | Retraction identity; no premises. |
| foldtimed_retime | reassigning every time component (`f` vs `g`) leaves the fold unchanged | **Time independence, reassignment form**; no premises. [propext] |
| retract_nodes | node in filtered fold ↔ some surviving event contributes it | Retraction exactness, node face; no premises. [propext] |
| retract_edges | derivation in filtered fold ↔ some surviving event contributes it | Retraction exactness, derivation face; no premises. [propext] |
| retract_eq | `(∀ e, e ∈ s ↔ e ∈ l ∧ keep e = true) → fold lift (l.filter keep) = fold lift s` | Observables after retraction equal recomputation from survivors; hypothesis `h` defines `s` to be the survivor set, which is the theorem's meaning. [propext, Quot.sound] |

Independence reading: the theorems quantify over arbitrary `Node`,
`Ev`, `Time` and an arbitrary `lift`; no platform, language, OS or
mechanism is named in the proof terms (mechanically audited, see
hygiene below). The independence is real but thin: `lift` is
uninterpreted, so the theorems say the accounting is environment-free
*given* whatever the lifting records — not that real executions
produce informative witnesses.

### proof/Controls.lean — 12 theorems (adversarial controls, standing counterexamples)

Each weakens one axis of the construction and proves the weakened
claim false on kernel-checked concrete data; each `*_claim_fails`
theorem is a negation with a concrete witness.

| Theorem | Statement (one line) | Concludes / assumes / premise audit |
|---|---|---|
| count_once | `countfold [0] 0 = 1` | Control fixture; no premises. Kernel decide. |
| count_twice | `countfold ([0] ++ [0]) 0 = 2` | Control fixture; no premises. Kernel decide. |
| count_claim_fails | `¬∀ l, countfold (l ++ l) = countfold l` | **Duplication independence kills the counting join** (adds counts instead of union); counterexample `[0]`. Axiom-free. |
| swap_same_set | `x ∈ [0,1] ↔ x ∈ [1,0]` | Order-control fixture; premise for first_claim_fails. [propext] |
| first_claim_fails | `¬∀ l₁ l₂, same membership → firstfold ownlift l₁ = firstfold ownlift l₂` | **Order independence kills the first-event fold**; witnesses `[0,1]` vs `[1,0]`. [propext] |
| prem_differ | `fullprem ≠ noprem` | Grain-control fixture: same head, different premise sets. [propext] |
| grain_absent | `(fold grainlift [0]).edges noprem = false` | At exact grain the premise-less derivation is absent. [propext] |
| grain_coarse_present | `∃ d', present ∧ shares head with noprem` | At coarse (head) grain the same derivation reads present. [propext] |
| grain_claim_fails | `¬∀ d, (coarse presence) → exact presence` | **Symbol grain is necessary**: head-grain presence gives the wrong premise set; standing counterexample in-tree. [propext] |
| residue_survivor_absent | surviving fold lacks node 0 | Retraction-control fixture. [propext] |
| residue_present | residuefold has node 0 present | Retracted event leaves residue in the weakened variant. [propext] |
| residue_claim_fails | `residuefold ownlift keep [0,1] ≠ fold ownlift ([0,1].filter keep)` | **Retraction exactness kills the residue fold**; standing counterexample. [propext] |

### examples/InvoiceTrace.lean — 5 theorems (worked example: premise extraction from a fixed journal)

| Theorem | Statement (one line) | Concludes / assumes / premise audit |
|---|---|---|
| extraction_exact | `e ∈ evidence r events ↔ e ∈ events ∧ e ∈ needs r` | Extraction is exact filter; no premises. [propext, Quot.sound] |
| preserves_verdict | `supported r (evidence r events) = supported r events` | Evidence subset preserves the support verdict; no premises. [propext, Quot.sound] |
| least_support | `supported r alt = true → ∀ e ∈ evidence r journal, e ∈ alt` | Any alternative supporting list carries the extracted evidence; `ok` is load-bearing but legitimate (it is the meaning of "supports"). [propext, Quot.sound] |
| before_after | `journal.length = 8 ∧ evidence overridePath journal = [override,signature] ∧ evidence pricingPath journal = [quote,tax,currency]` | Checked before-and-after fixture. Axiom-free (kernel decide). |
| route_is_needed | `¬∃ f : Bool → List Event, ∀ r, f (supported r journal) = needs r` | **A route-free receipt cannot recover its premises** — the traceability of the example is necessary, not incidental. Axiom-free. |

### examples/range-ledger/BridgeRepair.lean — 6 theorems (restore tracing across disconnected telemetry islands)

Model: four ledger positions with independent unknown potential
offsets; wires observe pairwise differences; `blind ws` searches the
16 masks for a nontrivial potential making every observed wire read
zero.

| Theorem | Statement (one line) | Concludes / assumes / premise audit |
|---|---|---|
| returned_cut | `blind ws = some m → 0 < m ∧ m < 15 ∧ ∀ w ∈ ws, value (bit m) w = 0` | A returned cut is a genuine nontrivial cut; `found` does the work by hypothesis (it is the search's own output). [propext, Quot.sound] |
| cut_distinguishes | `0 < m.val ∧ m.val < 15 → ∃ i j, bit m i ≠ bit m j` | Every nontrivial cut separates positions. Kernel decide over the 16 masks. [propext, Quot.sound] |
| two_never_enough | `ws.length ≤ 2 → (blind ws).isSome = true` | Two wires never pin the offsets. [propext] |
| ambiguity | `ws.length ≤ 2 → ∃ p, (∀ w ∈ ws, value p w = 0) ∧ ∃ i j, p i ≠ p j` | **Disconnected telemetry leaves exact positions unrecoverable**; disjunction of the two above. [propext, Quot.sound] |
| three_suffice | `recover (value p ab) (value p bc) (value p cd) i = p i - p 0` | A spanning bridge chain restores every position exactly up to the global offset. [propext, Quot.sound] |
| bad_three | `(blind [ab,ac,bc]).isSome = true ∧ blind [ab,bc,cd] = none` | Not all three-wire sets work: the wrong middle bridge fails the decoder; checked against the must-fail mutation patch in-tree. Kernel decide. [propext] |

## Hygiene verdict — zero of each, with receipts

- **Zero `sorry`**: this census's word-boundary grep over all four Lean files: no hit. The committed `proof/CHECK.log` (`grep -Eq 'sorryAx|error:|warning:'` gate) contains none.
- **Zero custom axioms**: no `axiom` declaration in any file (the only `axiom` tokens are `#print axioms` audit commands). The gate's axiom-subset check receipt, quoted: `Axiom subset check passed: printed axioms are a subset of {propext, Classical.choice, Quot.sound}` / `Axioms printed: Quot.sound propext`. Across all 43 theorems the printed axioms are only `propext` and `Quot.sound`; the twelve control theorems include three axiom-free ones; `count_claim_fails` is axiom-free. Example files' transcripts print the same shape (`propext`, `Quot.sound`, or none).
- **Zero escapes**: no `native_decide`, no `implemented_by`, no `extern`, no `unsafe`, no `admit`, no `@and_all`-style attribute escapes in any of the four files (this census's scan plus the proof gate's own token scan). The `decide` occurrences (`before_after`, the control fixtures, `cut_distinguishes` over the 16 masks, `bad_three`) are kernel `decide`, not `native_decide` — allowed.
- **Mechanical platform audit**: `proof/platform-audit.py` + `PLATFORM-AUDIT.log` — 52 platform words (linux, windows, posix, java, rust, compiler…) scanned against every `#check`-printed statement, receipt: `Hits: 0` / `Platform audit: PASS`.
- PREMISE-labeled items: one, `returns_head`'s `contributed` (the hypothesis *is* fold_edges; the witnessed-head hypothesis is dead). Every other load-bearing hypothesis (`fold_ext` membership, `retract_eq` survivor-set definition, `least_support`'s `ok`, `returned_cut`'s `found`) is the theorem's intended grain, not a smuggled conclusion — recorded here as carried, not as defects.

**Independent counterexample attempt, executed in Lean at the pin**
(this census's own model, not the in-tree controls): the attempted
strengthening "witnessed head ⇒ derivation present" — i.e. returns_head
without its `contributed` premise — was written as a concrete
contribution assignment and refuted by the kernel: on the model, the
head node is present while a premise-less derivation with the same head
is absent, so the naive strengthening is false
(`naive_strengthening_fails`, compiles clean, propext only). Result:
`contributed` is load-bearing, the premise audit stands, and the in-tree
`grain_claim_fails` control is not vacuous — the same boundary was
reached independently. **Dominated point, open work order under the
improving bar:** `returns_head` is strictly dominated by `fold_edges`
(its statement is a specialization, its `_witnessed` hypothesis is
never read by the proof term, and the attempted replacement without
`contributed` is refuted) — the reachable improvement is to drop the
dead hypothesis or restate the theorem at its true strength.

## Work orders — status after the repo's own evolution

Between this census's pin 8f6a1280 and the present, the target repo
moved far ahead on its own (see the watch deltas below), and it closed
several of this census's work orders independently, in stronger forms
than the census's original fix PR:

- **Dominated point (`returns_head`), CLOSED IN-REPO:** the repo first
  replaced the premise-carrying head theorem with recorded-edge and
  recorded-head forms plus failure-form controls (the 85th watch
  flagged the lost name and demanded a premise re-trace), then landed
  the HeadedReturn development (PR #6, commit 03ed5be) with per-event
  Headed, Closed and Grounded conditions, and restated `returns_head`
  itself in pointwise form `(e : Ev) (he : e ∈ l) (hc : (lift e).edges d
  = true) → present` — the dead `_witnessed` premise is gone. The
  boundary this census's independent counterexample established
  (witnessed head alone does not select premises) is now carried by
  the repo's own failure-form controls; the census's counterexample
  stands as an independent confirmation of that boundary.
- **Gate widening, SUPERSEDED BY A STRONGER GATE:** the repo replaced
  check.sh with proof/audit.py — fresh-build compilation of every
  Lean file in the tree, escape-token scan, and kernel-environment
  enumeration of ALL theorem declarations (generated and private
  included) with per-theorem axiom audit — which covers everything
  this census asked the gate to cover.
- **Two items still open at the fresh master and re-landed as a
  focused PR (branch vibe/example-controls-patchfree-3b6486 in the
  target repo):** the range-ledger gate still depends on the `patch`
  binary, and the invoice mutation control recorded in
  examples/verification.txt still has no in-tree gate step. The PR
  replaces the patch dependency with an in-script python3 patcher in
  both example gates and lands examples/mutation.patch wired into
  examples/check.sh as a must-fail control; both controls verified
  firing under the pinned toolchain (Lean 4.19.0).
- The census's superseded fix PR (#10, branch
  vibe/traceable-hardening-3b6486) is closed as superseded: its
  returns_head and gate items were overtaken by the repo's own
  stronger work; its control items live on in the focused PR.

## Ledger row

pin 8f6a1280 · 4 Lean files (all read, none UNREAD) · 43 theorems (0 lemmas; 20 construction + 12 controls + 5 invoice + 6 bridge-repair) · hygiene 0 sorry / 0 custom axioms / 0 escapes (1 PREMISE: returns_head's `contributed`; platform audit 0 hits) · gate GREEN under independent re-run at the pin (proof gate exit 0, fresh log byte-identical to committed receipt; examples compiled warnings-as-errors; must-fail mutation control reproduced; platform audit reproduced) with caveats: escape scan/axiom-subset gate cover proof/ only, examples gate needs `patch`, 1 un-reproducible receipt line · executed lane re-verified from in-tree artifacts to full artifact integrity — all 20,480 node and 9,356 edge content addresses recomputed (0 mismatches), canonical round-trip byte-identical, 0 dangling references, class-entry partition exact (1,526 once), edge kinds match REPORT, cross-lane entry sets identical; build.py/extract.py not re-executable (snapshot inputs out-of-tree) · counterexample attempt executed in Lean: naive strengthening "witnessed head ⇒ present" kernel-refuted on a fresh model, `contributed` load-bearing; returns_head a dominated point (dead `_witnessed`), open work order · name: weaker statement proven — fold of an arbitrary witness stream is lossless, order/duplication/time-independent, retraction-exact, platform-free by universal quantification; store-level grain map execution-verified not proven; real-execution lifting a stated, unformalized PREMISE.

## Watch delta — 2026-11-21, the eighty-fifth hourly re-synthesis watch

The watch re-read this repo's live head at 2d35b503aa74b2ac2397d9cc6af0c4049c609b4e in the full enumeration and read the whole tree at that head (33 files, not truncated) and at the last recorded head 8f6a128069d0e68e97c4a69d78689c84350b0d2f (24 files). Mechanical count at the fresh head, by the watch method (every theorem or lemma declaration in every Lean file in the tree): 56 declarations across 5 Lean files, no sorry token and no custom axiom declaration in any file. The same method at the last recorded head counted 43 declarations across 4 Lean files. Name comparison, one mechanical method both times: 14 names gained and 1 lost. The count grew, so no proven-count regression is flagged; the one lost name is flagged here as a name loss at delta strength — the premise-carrying head theorem recorded in the ledger row above under the quoted foreign name "returns_head" no longer stands in the tree, and its premise must be re-traced against its replacements in the owed re-census. The movement is two commits deriving return contributors and constraining witnessed-head recovery, merged with standing counterexamples: nine files added — a new return controls Lean file carrying ten declarations, a receipts folder of recorded gate logs, an audit script, and a source hash record — and eight files changed, among them the main proof file, which gained three declarations, the readme, the check script, and the recorded check and audit logs. In plain terms the new results prove the contributor selection sound and order-sensitive, refuse a missing edge, and prove the failure forms — a head without a derivation, a derivation without a head, and that a witnessed head does not select its premises — beside the recorded-edge and recorded-head forms that replace the lost name. The gate evidence at the fresh head is the repo's recorded receipts, read firsthand and not re-run by this watch. The prose placements in this annex stand at the census pin 4420fb1e5422d965668c66f93d9d352cc3cec982; a full re-census at the fresh head is owed and the owed mark in the ledger stands.

## Watch delta — 2026-11-21, the eighty-seventh hourly re-synthesis watch

The watch re-read this repo's live head at f8424a64b319bad8888e6cb54d9a01e7d8a3dc7a in the full enumeration and read the whole tree at that head (65 files, not truncated) and at the last recorded head 2d35b503aa74b2ac2397d9cc6af0c4049c609b4e (33 files). Mechanical count at the fresh head, by the watch method (every theorem or lemma declaration in every Lean file in the tree): 284 declarations across 20 Lean files, no sorry token and no custom axiom declaration in any file. The same method at the last recorded head counted 56 declarations across 5 Lean files. Name comparison, one mechanical method both times: no name lost, so no regression is flagged, and the earlier lost name stays flagged at its own delta strength — this movement neither restores it nor loses another. The movement is six commits landing the cumulative incremental hypergraph pipeline: thirty-two files added — nine new proof Lean files carrying the incremental, pipeline, projection, provenance, sharing, evaluation, and families developments beside their controls, a new example Lean file with its five generated receipt files, the incremental runtime package with its tests, and the recorded campaign, gate, and test logs — and eight files changed, among them the readme, the report, the check log, and the source hash record. In plain terms the new results prove the cumulative pipeline sound and exact: reuse agrees with fresh computation, a hit costs zero work and a miss one, the shared diamond compresses stage work from the exponential form to the linear form, every binary selection is correct, and fabricated cached or captured values are refused, beside the recorded counts of retained compiler rows and value proofs across seven revisions stated in the repo record. The gate evidence at the fresh head is the repo's recorded receipts, read firsthand and not re-run by this watch. The prose placements in this annex stand at the census pin 4420fb1e5422d965668c66f93d9d352cc3cec982; a full re-census at the fresh head is owed and the owed mark in the ledger stands.

## Watch delta — 2026-11-22, the ninety-first hourly re-synthesis watch

The watch re-read this repo's live head at 03ed5be28011f26978350a90d16faa48e05324e7 in the full enumeration and read the whole tree at that head (67 files, not truncated) and at the last recorded head f8424a64b319bad8888e6cb54d9a01e7d8a3dc7a (65 files). The proven set grew: three hundred seven declarations, up from two hundred eighty-four, with twenty-three distinct names gained and none lost, counted by the watch method over the tree at each pin. The movement is one commit: two Lean files added, a headed return development and its controls development in the proof folder, and four files changed, the check log, the platform audit log, the report, and the source hash record in that folder. The census pin stands at 4420fb1e5422d965668c66f93d9d352cc3cec982, with the placements at that pin; a full theorem-level re-census at the fresh head is owed.

## Watch delta — 2026-11-23, the hundred-seventeenth hourly re-synthesis watch

The watch re-read the live head at 3f5050148f692b014a3a84f1c614d58ffbb2927b in the full enumeration and read the whole tree at that head (96 files, not truncated) and at the last recorded head 03ed5be28011f26978350a90d16faa48e05324e7 (67 files). The proven set grew: eight hundred twenty-nine declarations across thirty-four Lean files, up from three hundred seven across twenty-two, with three hundred seventy-one distinct names gained and none lost, counted by the watch method over the tree at each pin, with no sorry token at either head. The movement is two commits (one landing commit and its merge) deriving stable provenance, compatible environments, and incremental witness receipts: twelve Lean files added — the active selection, environment, and stable provenance developments beside their controls, and six generated provenance receipt files — five Lean receipt files changed in the incremental example, and the remaining added and changed files are the witness runtime and its tests, the cumulative receipt and witness records, the campaign and gate logs, and updates to the readme, the report, the check log, the platform audit log, and the source hash record. In plain terms the new results prove that a stable head returns its recorded provenance, that both parents of a merged value share one global environment with certified support, that conflicting captures are refused and cannot be forged, that selections are checked and sound, and that witness receipts for the incremental pipeline are exact. The gate evidence at the fresh head is the repo recorded receipts and logs, read firsthand and not re-run by this watch. The prose placements in this annex stand at the census pin 4420fb1e5422d965668c66f93d9d352cc3cec982; a full re-census at the fresh head is owed and the owed mark in the ledger stands.

## Watch delta — 2026-12-05, the three-hundred-ninety-third hourly re-synthesis watch

The watch re-read the live head at faa3ba89013559caff3d58a46dd1dc5b6376889b in the full enumeration and read the whole tree at that head (223 entries, not truncated) and at the last recorded head 3f5050148f692b014a3a84f1c614d58ffbb2927b (108 entries), and the compare between the heads. The proven set grew: one thousand three hundred sixty-four declarations across forty-four Lean files, up from eight hundred twenty-nine across thirty-four, with two hundred fifty-seven distinct names gained and none lost, counted by the watch method over the tree at each head, with no admitted-proof token and no custom axiom declaration in any new file. The movement is two commits landing a subsumption package: one hundred files added and ten changed, none removed. Ten of the added files are Lean — six proof developments carrying one hundred fifty-six declarations, on component subsumption and its controls, first order matching, the product space, singleton subsumption, and the subsumption order — beside four generated receipt files carrying three hundred seventy-nine declarations; the remaining additions and changes are the subsumption runtime, its tests and records, and updates to the repo's existing records. In plain terms the new results carry subsumption at the strengths the files state, read firsthand here and not re-run by this watch. The gate evidence at the fresh head is the repo's recorded receipts and logs, read firsthand and not re-run by this watch. The prose placements in this annex stand at the census pin 4420fb1e5422d965668c66f93d9d352cc3cec982; a full re-census at the fresh head is owed and the owed mark in the ledger stands.

## Watch delta — 2026-12-05, the four-hundred-fifth hourly re-synthesis watch

The watch re-read this repo's live head at db3776b013062e396b7ab75a477a8b1c77abb3b9 in the full enumeration and read the compare between the last recorded head faa3ba89013559caff3d58a46dd1dc5b6376889b and the fresh head, and read the whole tree at both heads (196 entries at the last recorded head and 307 at the fresh head, neither truncated). The proven set grew between the heads and lost nothing: 2,567 declarations at the fresh head against 1,364 at the last recorded head, counted by the watch method over the tree at each head, with one hundred forty-four distinct names gained, none lost, and no sorry token and no custom axiom declaration in the new or changed Lean files. The growth is forty-five new Lean files: four proof files carrying sixty-nine declarations — an active query controls development of twenty-seven, an active query development of nineteen, a delta join controls development of twelve, and a delta join development of eleven — two anchor attack evidence receipt files carrying thirty-four declarations between them, and thirty-nine generated receipt files under the receipts folder carrying the remainder of the new declarations, their generated names largely shared across files, which is why the declaration count grows far past the distinct name count; one further proof file changed, the stable provenance development, growing from thirty-nine to forty-one declarations with no name lost. The movement is two commits, the landing and its merge — retaining delta factors and certifying cumulative active query provenance, in the landing commit's own terms: one hundred thirty-one files in all, one hundred eleven added and twenty changed, with no file removed, the remaining additions and changes being runtime, evidence, and record files beside the proof work. The recorded gate evidence in the tree at the fresh head is the repo's own record, read firsthand here and not re-run by this watch. The census pin stands at 4420fb1e5422d965668c66f93d9d352cc3cec982, with a full re-census at the fresh head owed.

## Watch delta — 2026-12-13, the five-hundred-eighty-fifth hourly re-synthesis watch

The watch re-read this repo's live head at af06d670b19d7ab78fa52a231779262965c34051 in the full enumeration, read the compare between the last recorded head db3776b013062e396b7ab75a477a8b1c77abb3b9 and the fresh head, and read the whole tree at both heads (343 tree entries and 307 files at the last recorded head, 344 entries and 308 files at the fresh head, neither truncated). Every Lean file is byte-identical between the heads, the same blob for each of the eighty-nine files, so the proven set recorded here is unchanged at 2,567 declarations, no name gained and none lost. The movement is two commits over nine files, one added and eight changed with none removed: the invoice mutation control landed in tree as a must-fail control that omits the signature from an override trace and requires the mutated file to fail, both example gates made free of the patch binary by an in-script patcher, and the incremental and witness campaign receipts and gate and test logs regenerated, their changes in the compare being timings, venue paths, and the recorded runtime version with the recorded pass lines standing. The two example control items the re-verification record in this annex carried as still open are therefore landed in tree at implemented strength; the gate evidence is the repo's recorded receipts, read firsthand in the compare and not re-run by this watch, so a firsthand run of the new controls is still absent here. The census pin stands at 4420fb1e5422d965668c66f93d9d352cc3cec982, with a full re-census at the fresh head owed.

## Watch delta — 2026-12-14, the five-hundred-eighty-eighth hourly re-synthesis watch

The watch re-read this repo's live head at befdb25ce3f2bb403c13db51eb52574e4e4f4971 in the full enumeration, read the compare between the last recorded head af06d670b19d7ab78fa52a231779262965c34051 and the fresh head, and read the whole tree at both heads (344 tree entries and 308 files at each, neither truncated). Every Lean file is byte-identical between the heads, the same blob for each of the eighty-nine files, so the proven set is unchanged: 2,567 declarations by the watch method, and 561 authored declarations with a 3,347 declaration kernel inventory in the fresh head re-census at the last recorded head now standing at the head of this annex, that re-census and its recorded green gate read in tree and not re-run by this watch. The movement is two commits over four files, all changed with none added or removed: the source manifest completed to list the invoice mutation patch, the example gate hashes refreshed, the audit script manifest list widened to match, and the platform audit log regenerated from 513 to 515 statements, the two added statements being suffix lookup and suffix record return forms already present in the unchanged Lean. The gate evidence is the repo's recorded receipts, read firsthand in the compare and not re-run here. The census pin in the pins file is brought in this pass to af06d670b19d7ab78fa52a231779262965c34051, the pin of the merged fresh head re-census, which it had lagged; the head has since moved past that census pin by receipts alone, so a re-census at the fresh head is owed in form with no Lean change to census.

## Watch delta — 2026-12-14, the six-hundredth hourly re-synthesis watch

The watch re-read this repo's live head at d502e940fea4b88f98db5445eccebdaa943df3b2 in the full enumeration, read the compare between the last recorded head befdb25ce3f2bb403c13db51eb52574e4e4f4971 and the fresh head, and read the whole tree at both heads (344 entries and 308 files at the last recorded head, 347 entries and 309 files at the fresh head, neither truncated). Every Lean file is byte-identical between the heads, the same blob for each of the eighty-nine files, so the proven set is unchanged: 2,567 declarations by the watch method, and 561 authored declarations with a 3,347 declaration kernel inventory in the fresh head re-census at the census pin, that re-census read in tree and not re-run by this watch. The movement is two commits over one added file, a gate workflow, with no file changed or removed. This watch read the compare and the trees and ran neither that workflow nor any repo gate, so a firsthand run at the fresh head is still absent here and the workflow's claims are claimed-not-proven at this evidence level. The census pin stands at af06d670b19d7ab78fa52a231779262965c34051; the head has moved past that census pin with no Lean change to census.

## Watch delta — 2026-12-15, 03:48 UTC, the autonomous lane

The auto watch recorded the live head of clpi/software-is-more-traceable-than-you-think moved from `befdb25ce3f2bb403c13db51eb52574e4e4f4971` to `d502e940fea4b88f98db5445eccebdaa943df3b2`. Mechanical counts at the fresh head by the auto watch: 309 files in the tree, 89 of them Lean. A full theorem-level re-census at the fresh head is owed; the pin in the ledger moves with it or the run record says why not.
