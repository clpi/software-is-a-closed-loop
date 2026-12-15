# Census — idol-lib (its proof-bearing content)

## Pin and identity

- Census pin and live head (read in the twenty-fourth
  enumeration, 2026-11-19):
  ad22a681a497599fbe2ce96f96f48e17484439af
- Visibility: private. Default branch: master.
- Description (the repo's own): "Daily graph-native Idol
  rewrites of major open source codebases: one per day,
  minimum lines, minimum syntax, highest performance,
  proven against the incumbent."
- This repo is the library ports line of the Idol family
  and keeps that placement; this annex censuses only its
  proof-bearing content, which is new in this window.
- Landed in this window: at every earlier enumeration the
  repo was proof-free by the named check, and this pass
  re-verified that state by tree read at the last recorded
  head (f01da7ad) — no proof-assistant source stands in
  that tree. Ten commits then landed the Redundant
  empirical reconstruction campaign at the fresh head:
  behavioral hypergraphs for the libraries, per-symbol
  contract extraction with two-way search, the campaign
  itself with its checked proof kernel, and the measured
  reconstruction atlas with its witnesses. The movement
  adds 159 files and changes one (the readme); no file
  was removed. The tree stands at 1,152 files (was 993),
  115 of the added files under the campaign folder,
  including the three Lean files censused below.
- Toolchain: Lean 4.19.0, pinned in the campaign proof
  folder's toolchain file. The campaign kernel imports
  only the standard distribution; the atlas file imports
  the kernel. No Mathlib stands in the tree, and no Rust
  file stands in the tree, so no second proof system is
  present.
- Determination: proof-bearing by content — Lean sources,
  a checker, recorded receipts, and recorded gate logs
  stand in the tree, found by the content check on the
  enumeration that first saw them, not by the repo's
  name.

## Thesis, in plain English

The campaign turns optimization claims about open-source
software into inspectable source, contract, trace, proof,
and cost records: a claim is carried at its evidence
state — measured, constructed, proved, falsified, or
unknown — and never higher. Its Lean content proves the
abstract obligations the campaign's method rests on:
that reconstruction from retained evidence is faithful
only under a round trip, that intent axes preserve
observations only when observations factor through them,
that rewrites compose only under per-step preservation,
that a keyed ledger replays safely and refuses
collisions, that certified cost bounds compose into a
robust economic bound, that hypergraph derivations from
sound seeds and sound full-premise rules are sound and
stay reusable while their premises are retained, and
that selection over a finite declared candidate list is
optimal for that list and no larger universe. The repo's
own trust boundary, stated in the kernel's readme, is
part of the thesis as carried here: the theorems concern
the abstract model, and no theorem in the tree
establishes that an existing compiler, extracted symbol,
observed profile, effect summary, or monetary estimate
implements the model.

## Theorem census — 38 declarations in two Lean files, plus six checked examples

Counted by the watch method in this census: every
theorem declaration in every Lean file at the pin. No
admitted-proof token, no axiom declaration, and no
native-evaluation token stands in any of the three Lean
files, by this census's own scan.

### The campaign kernel — 25 theorems

One Lean file in the campaign proof folder (16,362
bytes), with a printed axiom audit for every theorem in
the file itself:

- Reconstruction (2): a decode-after-encode round trip
  makes the encoding injective; and the history
  obstruction — two different histories with identical
  retained evidence cannot both be uniquely recovered by
  one deterministic reconstructor (a proved negation).
- Intent axes (1): equal extracted axes give equal
  observations, when the observation factors through the
  axes.
- State space (2): a forward simulation carries every
  finite concrete execution to an abstract execution;
  safety of all abstract reachable states transfers to
  concrete reachable states.
- Effects (1): a union of observed effects stays below
  the union of their proved upper bounds.
- The rewrite composer (2): a finite plan of rewrites,
  each preserving the invariant and the observation on
  invariant states, preserves both as a whole; per-step
  non-increasing modeled cost composes the same way.
- Ordering (1): an adjacent swap inside a plan preserves
  the final state when the two transformations commute.
- Idempotence (3): two commuting idempotent
  transformations compose idempotently; each of the two
  concrete three-state transformations is idempotent;
  and the disproof — two idempotents need not compose
  idempotently without a compatibility condition, by the
  three-state counterexample (a proved negation, the
  kernel's standing control result).
- The keyed ledger (4): a keyed write reads back at its
  key; a keyed write preserves every other key; replay
  of an accepted keyed event is a no-op; a conflicting
  payload under an occupied key is rejected.
- Economics (2): weighted cost over a fixed axis list
  preserves componentwise domination; and the robust
  economic bound — a candidate under its certified upper
  bound, plus overhead, stays under a baseline above its
  certified lower bound, when the certificate inequality
  holds.
- Contract cover (1): a selected contract set implies
  every enumerated requirement, when each requirement
  has a selected provider and each provision derives the
  requirement.
- Hypergraph derivation (2): every derivation from sound
  seeds and sound full-premise rules is sound; a
  derivation stays valid when its seeds and rules are
  retained in a larger context.
- Finite optimization (3): the executable minimum over a
  nonempty finite list is a member of the list and costs
  no more than any member; if every member is feasible
  the minimum is feasible; if the list covers a declared
  universe, the minimum is optimal for that universe and
  that scalar objective.

Recorded evidence at the pin: the proof folder carries
its checker script, its raw run logs, and its receipt.
The receipt records kernel-checked status on Lean
4.19.0 with exit 0, the full 25-name inventory present
with none missing and none unexpected, the axiom audit
complete — 15 theorems depending on no axioms and 10 on
propositional extensionality only, with no other axiom
anywhere — the source gate clean, and no
native-evaluation axioms. This census verified the
binding firsthand: the receipt's recorded source hash
equals the hash of the kernel file in the tree at the
pin, and its recorded checker hash equals the hash of
the checker script in the tree at the pin.

### The atlas proofs — 13 theorems

One Lean file in the atlas folder (8,594 bytes),
importing the kernel:

- Gathering and composition (2): a lookup in the emitted
  table returns the per-key value for any key in the
  work order, under a faithful venue realization; the
  batch composer — a covering job list read through the
  gathered table returns the full output vector, in
  order and multiplicity.
- Work lower bound (1): a duplicate-free covering list
  is no longer than any covering list — deduplicated
  work uses the least possible number of evaluations
  among covering key lists, for opaque per-key contracts.
- Frontier exactness (1): membership in the computed
  frontier is exactly membership in the rows with no
  dominator among them.
- State abstraction (2): states with equal groupings
  keep equal observations under every continuation, when
  the grouping respects the observation and is stable
  under steps; and the distinguishing lower bound — a
  distinguishing continuation forces any such grouping to
  separate the two states.
- Scoring and break-even (2): the score update identity;
  and the break-even equivalence between a setup cost
  bound and the ceiling-division volume bound.
- The Adler development (3): the shifted scan law for
  the two unreduced accumulators; concatenation of two
  scans in closed form; and the modular residue
  arithmetic the extracted formula uses.
- Adaptive policy (2): the Bellman lower bound — any
  bound function satisfying the terminal and step
  conditions lower-bounds every policy's budget; and the
  minimax certificate pairing a witness policy at the
  bound with that lower bound over all budgets.

Axiom states from the recorded check text in the atlas
evidence folder, which prints 10 of the 13: 2 depend on
no axioms (sufficient state; the distinguishing lower
bound), 1 on propositional extensionality only (the
minimax certificate), 5 on propositional
extensionality and quotient soundness (the batch
composer, frontier exactness, the score update, and the
two Adler closed forms), and 2 on the full standard set
(the work lower bound; the break-even equivalence). The
remaining three (gathering, the shifted scan, the
Bellman lower bound) carry no printed audit in the
recorded text; their axiom states are unrecorded there.

### The witness file — six checked examples

One Lean file in the atlas evidence folder (6,738
bytes), generated and byte-compared by the atlas gate:
no theorems, and six examples each proved by decision —
for each of the two recorded snapshots, the frontier of
the 96 recorded rows is the single named plan, the
observation list has length 96, and the distinguishing
signatures of all 96 states are pairwise distinct.
These are kernel-checked finite witnesses at the
recorded data, counted as checked examples, not as
theorems.

## Premises and the absent set

- On named premises: the Lean developments carry no
  premise beyond their stated hypotheses. The campaign
  as a whole carries the kernel readme's trust boundary
  as its standing premise: every concrete application
  must supply the named hypotheses — the round trip, the
  factorization, the simulation, the per-step
  preservation and commutation witnesses, the effect
  upper bounds, the cost certificates — plus an
  implementation-to-model refinement witness.
- Absent: that refinement. No theorem in the tree
  connects the abstract model to the library's Idol
  ports, to the extracted upstream programs, or to the
  measured systems; the atlas readme states the same
  boundary from the measurement side. The campaign's
  wider program in its specification — the Ocean
  execution and economic model carried end to end, and
  the public campaign surface at its intended hostname —
  stands proposed at the repo's own states: the campaign
  readme states the addition does not deploy the domain
  and does not claim the full product is implemented.
  The atlas measurements are measured and constructed
  evidence at their recorded scopes, not proofs, and
  their unmeasured cells (human hours, power, peak
  memory, actual spend, remote venue performance) stand
  recorded as unmeasured in the atlas readme.

## Controls and gate state

- Controls in tree: five recorded negative controls for
  the kernel gate, each rejected as required — an empty
  proof file, a missing effect-bound family, a missing
  axiom audit, an admitted proof hole, and a custom
  axiom asserting falsity — recorded with their mutated
  source hashes in the gate controls record beside the
  receipt. The atlas gate carries its own controls
  script and receipt-mutation checks; the recorded
  campaign check log lists keyed error replay, refusal,
  state distinction, three economic boundaries, and four
  receipt mutations among its passed lines.
- Gate state: the kernel gate is green on its recorded
  receipt at the pin (kernel-checked, exit 0, hashes
  verified by this census as above). The atlas gate
  script compiles the kernel and the atlas file with
  warnings as errors on the pinned toolchain, regenerates
  the witness file and its verified record and compares
  both byte-for-byte with the recorded files, compiles
  the witness, scans the combined output for admitted
  proofs, warnings, and errors, and runs its native
  checks, its controls, and a clarification comparison;
  a recorded campaign check log stands in the tree. This
  census ran no build: a fresh gate run at this head by
  this watch is unrecorded, and the gate state stands on
  the recorded evidence in the tree.

State: PROVEN in source at the pin, on the recorded and
hash-bound evidence, for the 38 theorems at the axiom
states named above; the six witness examples CHECKED by
decision at the recorded data; the model-to-program
refinement ABSENT — an obligation the repo itself names,
not a result; the wider campaign program PROPOSED at the
repo's own states.

## Re-census — 2026-11-19, the twenty-fourth hourly re-synthesis watch (pin 4dee2311)

Three commits past the census pin ad22a681 landed the
campaign's Pareto release condition: a new proof package
requiring proved Pareto unimprovability for a qualified
optimal release, its specification section, its release
record, and its views. The watch read the trees at both
heads in full and compared every file: twenty-eight
files added, seventeen changed, none removed, and the
tree stands at 1,180 files (was 1,152). Of the three
Lean files at the census pin, every one is byte-identical
at the new head, so the thirty-eight theorems and the
six checked witness examples of the census above stand
unchanged; the kernel receipt and its controls record
were re-recorded in this window at a fresh time stamp
with the same source and checker hashes and the same
kernel-checked status. One Lean file was added, censused
in full below, and the census pin moves to the new head
on this re-census.

### The Pareto package — 27 theorems in one new Lean file

One Lean file in the campaign's Pareto folder (20,192
bytes, Lean 4.19.0, importing only the standard
distribution), with a printed axiom audit for every
theorem in the file itself. Its subject is Pareto
unimprovability: a candidate is optimal when it is
feasible and no feasible alternative is no worse on
every declared cost axis and strictly better on one.

- The strict relation (2): no candidate dominates
  itself, and domination cannot run in both directions
  between two candidates.
- The global witness (2): a feasible candidate with a
  certificate excluding every feasible dominator is
  optimal; and the per-alternative form, where each
  alternative is excluded by a worse axis or by equality
  on every axis.
- Coverage forms (4): optimality transfers from a
  finite enumeration when every feasible alternative
  stands in it; from an enumeration covering only the
  dominance cone, the alternatives no worse everywhere;
  from normal forms, when every feasible concrete
  alternative maps to a feasible normal form at no
  greater cost and the candidate's costs are preserved
  exactly; and from a finite cell cover, when every
  feasible alternative belongs to a cell and each cell
  excludes domination, in its direct form and in its
  lower-bound form, where valid cell lower bounds
  separate the candidate from every member.
- The weighted score (3): a weighted score over a
  finite axis list is monotone in the values; it is
  strict when every listed weight is positive and one
  value strictly improves; and a global minimum of such
  a score, over a list covering every axis with every
  weight positive, is Pareto optimal.
- The standing counterexamples (5, proved results at
  the strength stated): a scalar minimum under a zero
  weight exists by decision, yet that minimum is not
  Pareto optimal, because the ignored axis carries the
  domination (a proved negation, with the combined
  counterexample beside it: a singleton list internally
  free of domination whose candidate is still not
  optimal, its dominator omitted); and a standalone
  choice is optimal while the component optima need not
  compose — the jointly fused alternative dominates the
  composed candidate under the coupled cost (a proved
  negation).
- Bounded uncertainty (2): valid candidate upper bounds
  and competitor lower bounds that separate exclude
  domination; and a certificate for every admitted
  scenario proves optimality scenario by scenario.
- The retention model (8): normalization of a retention
  plan — dropping its extra evaluations and extra slots —
  stays feasible, is no worse on every axis (work,
  retained values, and the linear tariff), and its
  normal form stands in the finite representative list;
  a competitor no worse in both primary resources is
  the normal form itself, so the normal form is Pareto
  optimal in the model, with the concrete instance
  proved optimal at its exact recorded costs; the
  feasible domain carries arbitrary redundancy — plans
  with any extra work at all are feasible and distinct —
  so the domain is no finite search box; and the single
  batch case is a proved negation: with one batch the
  full retention plan can be dominated, so repeated use
  is load bearing.

Recorded evidence at the new pin: the package carries
its checker, its recorded receipt, its raw run output,
and its controls record. The receipt records
kernel-checked status on Lean 4.19.0 with exit 0, the
full twenty-seven name inventory present with none
missing and none unexpected, the axiom audit complete —
14 theorems depending on no axioms, 2 on propositional
extensionality only, 10 on propositional extensionality
and quotient soundness, and 1, the interval exclusion,
on the full standard set — the source gate clean, and
no native-evaluation axioms. This census verified the
binding firsthand: the receipt's recorded source hash
equals the hash of the Pareto file in the tree at the
pin, and its recorded checker hash equals the hash of
the package's checker script in the tree at the pin.
Five recorded negative controls for this package's gate
stand rejected as required: an empty proof file, a
missing robust scenario family, a missing axiom audit,
an admitted proof hole, and a custom axiom.

### Premises and the absent set, restated at the new pin

- On named premises: the package's own scope line is
  its standing premise — its theorems concern the
  natural-valued abstract models only, and no software
  or measured-cost refinement is proved there. Its
  retention results rest on the model's stated premises
  (a stationary retention discipline, at least two
  batches, the recorded cost equations), carried in its
  readme as model premises, not derived from any
  operational trace.
- Absent, at the repo's own states: the release
  admission of actual software under the new requirement
  stands open in the repo — its readme states the model
  certificates satisfy their named model obligations
  while actual-software release admission remains open
  and the release command refuses it. The refinement
  absence of the census above stands unchanged: no
  theorem connects any of these models to the library's
  ports or the measured systems.

State: PROVEN in source at the new pin, on the recorded
and hash-bound evidence, for 65 theorems in total across
the repo's three theorem files (the 38 of the census
above, unchanged, plus these 27), at the axiom states
named; the six witness examples CHECKED by decision, as
above; the model-to-program refinement and the
actual-software release admission ABSENT — obligations
the repo itself names, not results. The census pin
moves to the new head,
4dee23111e7d356c79958bd69e77c775faeecfbb, on this
re-census; the placements in the synthesis and the
ledger row are restated at the new pin in this same
pass.

## Watch delta — 2026-11-19, the fortieth hourly re-synthesis watch

The watch re-read the live head at 0052f16e6883620a77ab3cab067b8cdaf96ebdb1 in the full enumeration and read the tree at that head in full. The movement since the census pin is five commits: a realization route that runs five hash batteries without the compiler, a new entry for one further hash with its generator, its vectors, and its verifier, added edge coverage for one battery, and hardening that rejects a short transcript and an unrun differential. Twelve files were added and one changed, none removed; no tree read was truncated. Every one of the four Lean files is byte-identical between the census pin and the fresh head, blob for blob across the whole tree read, so the proof content this census records — the campaign kernel, the atlas development, the Pareto package, and the witness examples — stands unchanged at the fresh head: 65 declarations, the same name set at both heads, no name gained and none lost, counted by the watch method. The added files are realizations in a systems language, their supporting scripts, and a dated port note, and the one changed file is the ledger; none of them carries proof content beyond the four Lean files already censused. Premises, the absent set, and gate state stand as the census above records; a full census at the fresh head adds nothing while the proof files stand identical, and the census pin stands at 4dee23111e7d356c79958bd69e77c775faeecfbb with the fresh head recorded here.

## Re-census — 2026-11-20, the forty-fifth hourly re-synthesis watch (pin 578b8b3a)

Six commits past the last recorded head 0052f16e
landed a new proof package beside the campaign: the
space development — Lean proofs and falsifications
over the behavioral hypergraphs the repo carries for
its fourteen witnessed libraries. The watch read the
trees at both heads in full and compared every file:
twenty-five files added, none changed, none removed,
and the tree stands at 1,217 files (was 1,192). Every
one of the four Lean files at the last recorded head
is byte-identical at the new head, so the sixty-five
theorems and six checked witness examples of the
censuses above stand unchanged. Sixteen Lean files
were added under the space folder — two generated data
files, a core definitions file, ten theorem files, an
axioms audit file, and the package's build files —
censused in full below, and the census pin moves to
the new head on this re-census.

### The space package — 55 theorems in ten Lean files

One package on Lean 4.19.0, importing only the
standard distribution. Its data files are generated
from the repo's hypergraph records by the package's
own generators: the level two file carries the current
source projections of the fourteen libraries, and the
level one file carries the earlier version's graphs
frozen, so the two levels can be reconciled in the
kernel rather than by reading. Most data theorems are
proved by kernel decision over that generated data.
No escape token stands in any theorem file, by this
census's own scan; the data files' name strings are
data, as the package's check script itself records.

- The level two witnessed file (10): the filter chain
  nests — qualified inside measured inside source — at
  the definition level and at the count level; every
  node is a source record; nothing anywhere is
  measured or qualified, and no library carries an
  execution or proof receipt; the definition count,
  444 definitions over the fourteen libraries; one
  named library's 133 definitions stand none of them
  measured or qualified; 70 names are shared between
  libraries, 26 of them with an identical body in two
  or more homes and 44 with a different body in every
  home; and the joined graph is exactly the disjoint
  sum of its libraries, its counts the sums of theirs.
- The level one witnessed file (9): the same chain at
  the earlier level, with qualification read as
  observed plus the gate; qualification is exactly
  observation under the gate; 155 definitions are
  observed, 9 of them on substring matches only; the
  named library has no directly observed definition
  while its qualified node count stands at 1,320; 56
  names are shared and every one differs in shape
  across its homes; and 14 names leaked qualification
  through the old joined graph.
- The reconciliation file (8): the two levels carry
  the same library list and the level two names extend
  the level one names, within the packing bound the
  file states; the 155 definitions qualified at level
  one are all present at level two and all unqualified
  there — level two admits qualification only from a
  receipt, so the earlier status is retracted by the
  level change itself; 318 of the 321 level one keys
  are kept and 106 keys are new, the three missing keys
  recorded in the package readme as compiler evidence
  fixtures outside the source manifest; 29 level two
  definitions are nested bindings, and the named
  library's only one is its loop-local binding.
- The observer file (4): a reading is determined by a
  battery exactly when it factors through the battery's
  observations, in general; the helper of an observed
  root is not determined — a proved refutation; an
  unrecorded input of an observed root is not
  determined — a proved refutation carrying the
  coverage premise; and the observed root on its
  recorded input is determined.
- The host file (4): in the joined graph with host
  edges, a host change reaches every library; reach in
  the per-library relation alone forces the host
  itself, that relation being empty; the joined
  semantics is local; and the falsification package —
  per-library graphs miss the host: a quality reading
  that holds of the old host semantics and is preserved
  along per-library reach fails at the named symbol
  under the new host, while the joined reach stands.
- The merging file (4): the toy semantics is local;
  merging by name is unsound — a proved refutation;
  merging by identical body is unsound — a proved
  refutation, the callees differing; and merging by
  whole dependency closure is sound, given the
  locality premise the file names.
- The effects file (3): derived effects are monotone
  in the dependency relation; a symbol is free of an
  effect exactly when no symbol in its closure owns it;
  and joining effects over a list is order free, the
  joined reading invariant under permutation.
- The economics file (6): a constructed dominance
  transfers to a measured one when our constructed
  bounds stand above our measurements and theirs below
  theirs; the wrong direction fails — a proved
  refutation by decision; a serial pipeline's total is
  bounded below by the kept stages' costs under the
  stated keeping condition; every stage's cost is
  bounded by the total; money is monotone in the
  amount; and one named rewrite's measured loss — its
  own recorded readings are slower on every run, a
  measured loss printed as a loss and proved by
  decision over the record.
- The temporal file (3): an appended verdict stays at
  its recorded position — history is append only; no
  monotone verdict law holds — a pass followed by a
  failure history exists, a proved refutation; and a
  verdict carries to a later snapshot only when the
  closure is unchanged, under the locality premise.
- The realized file (4): the realized batteries pass
  on their receipts — 307 passed lines over five homes
  with no oracle or differential mismatch, the
  differential running for three of the homes; the
  realized counts and the cover of the library list
  are as recorded; and a realized run qualifies
  nothing — it executes a foreign implementation of
  the contract, not the library source, proved over
  the same data that shows nothing measured or
  qualified anywhere.

### Premises, gate, and the absent set at the new pin

- On named premises: the locality premise — a
  definition depends only on its declared closure —
  carried as a named hypothesis where the merging and
  temporal results use it, and unproven for the
  repo's graphs, whose edges are a name scan, as the
  package readme itself states; battery coverage; the
  price of compute; and which fields of an observation
  are public. Each enters as a named hypothesis in the
  files that use it.
- Gate evidence: the package's check script
  regenerates both data files and fails on any drift,
  builds with warnings as errors, and runs an axioms
  file printing lines for 44 of the 55 theorems — the
  eleven unprinted are the general helpers and model
  results the audit does not name. No recorded run of
  the script stands in the tree, so a passing gate at
  this pin is unrecorded; the receipts file in the
  package records the realized batteries' executed
  runs (five homes, every line passed, exit zero), which
  is executed evidence for those batteries, not a Lean
  gate log.
- Absent, at the repo's own states: per-symbol
  profiles and bottlenecks stand UNMEASURED — only
  whole-library benchmarks exist; the per-symbol
  contract extraction scaffolding is constructed and
  unexecuted, and this package does not read it. The
  refinement absence of the earlier censuses stands
  unchanged.

State: PROVEN in source at the new pin, on this
re-census's full reading, for 120 theorems in total
across the repo (the 65 of the earlier censuses,
unchanged, plus these 55), at the axiom states the
package's audit file names in source; the six witness
examples CHECKED by decision, as above; the gate at
this pin UNRECORDED — one step below the kernel and
Pareto packages' recorded, hash-bound strength; the
locality premise CARRIED as named; per-symbol profiles
UNMEASURED. The census pin moves to the new head,
578b8b3a7e212082bf0d1f8a5a582cca63af3a19, on this
re-census; the placements in the synthesis and the
ledger row are restated at the new pin in this same
pass.

## Watch delta — 2026-11-20, the forty-sixth hourly re-synthesis watch

The watch re-read the live head at a76bd4f922a4dc4737d49705248dfbeb9c380fa4 in the full enumeration and read the whole tree at that head (1,230 files, not truncated). Every Lean file in the tree is byte-identical between the census pin 578b8b3a7e212082bf0d1f8a5a582cca63af3a19 and the fresh head — the same blob for each of the twenty files, carrying the same one hundred twenty theorems with the same name set, counted by the watch method over the tree at each pin. The movement between the heads, in two commits, is a new port slice and its record: thirteen files added, all of one protocol buffers port — its battery, bench, reader and writer sources, vectors, and verification harness — and two files changed, the repo ledger recording a ruling flag on the space package and the space package's own readme, none of them Lean. The proven set this annex records is unchanged at the fresh head, at the strength and with the gate state the re-census above records: proven in source at the census pin, the gate at that pin unrecorded.

## Watch delta — 2026-11-20, the forty-seventh hourly re-synthesis watch

The watch re-read the live head at 0be14af8d63a749c5121dbf790665cf38593b077 in the full enumeration and read the whole tree at that head (1,242 files, not truncated). Every Lean file in the tree is byte-identical between the census pin 578b8b3a7e212082bf0d1f8a5a582cca63af3a19 and the fresh head — the same blob for each of the twenty files, carrying the same one hundred twenty theorems with the same name set, counted by the watch method over the tree at each pin. The movement between the heads, in eight commits, is the realization route extended to every verifier home: twelve files added — a realization source for each of ten library homes and a blocker record for the redundant home — and three files changed, the repo ledger, the dated port record, and the realization runner, none of them Lean. The proven set this annex records is unchanged at the fresh head, at the strength and with the gate state the re-census above records: proven in source at the census pin, the gate at that pin unrecorded.

## Watch delta — 2026-11-20, the sixty-first hourly re-synthesis watch

The watch re-read the live head at f8a45b4cced3def7ab2684bab0b7e629d5957f8f in the full enumeration and read the whole tree at that head (1,249 files, not truncated). Every Lean file in the tree is byte-identical between the census pin 578b8b3a7e212082bf0d1f8a5a582cca63af3a19 and the fresh head — the same blob for each of the twenty files, carrying the same one hundred twenty theorems with the same name set, counted by the watch method over the tree at each pin. The movement between the last recorded head and the fresh head, in twenty-one commits, is a new native port and its evidence: seven files added — the new hash port's battery, source, expected values, runner, and test verifier, beside a dated port record and its model — and eight files changed, the repo ledger, the base encoding and wire format sources and their records, and the hash port's generator, record, and verifier, none of them Lean. The proven set this annex records is unchanged at the fresh head, at the strength and with the gate state the re-census above records: proven in source at the census pin, the gate at that pin unrecorded.

## Watch delta — 2026-11-21, the seventieth hourly re-synthesis watch

The watch re-read this repo's live head at da0f414837a68e8e81246f1a04b33f6f4fa83424 in the full enumeration and read the whole tree at that head (1,262 files, not truncated) and at the last recorded head f8a45b4cced3def7ab2684bab0b7e629d5957f8f (1,249 files). Every Lean file is byte-identical between the heads, so the proven set is unchanged: the same one hundred twenty theorems with the same name set at both, counted by the watch method over the tree at each pin. The movement is one commit landing a new data format port: thirteen files added — the new format's source, battery, bench and its C reference, expected values, generator, verifier, runners, and dated port record — and one file changed, the repo ledger, none of them Lean. The proven set this annex records stands unchanged at the fresh head, at the strength and with the gate state the re-census above records.

## Watch delta — 2026-11-21, the seventy-first hourly re-synthesis watch

The watch re-read this repo's live head at c3ecf2652cf92d98480a2b1df82dca279b21721d in the full enumeration and read the whole tree at that head (1,270 files, not truncated) and at the last recorded head da0f414837a68e8e81246f1a04b33f6f4fa83424 (1,262 files). The proven set grew between the heads and lost nothing: one hundred twenty-eight theorems at the fresh head against one hundred twenty at the last recorded head, counted by the watch method over the tree at each pin, with eight names gained, none lost, and no sorry token and no axiom declaration at either head. The growth is one new Lean file, the level three development in the space package, carrying the eight new theorems — the level three counts and their total, the receipt facts for qualified definitions (each qualified definition has a receipt, none is nested, and the jq case has none), the first-version overlap fact, the level two unchanged fact, and the fact that the recorded Idol runs pass. Three further Lean files changed with no declaration change: the space package's axioms file (eight lines added), its root file (one line, the new module's import), and its data file (thirty-four lines added, the level three data the new theorems count). The movement is six commits qualifying one hundred six definitions from Idol execution receipts at level three: eight files added — the new Lean file, the qualification folder with its resolver, summarizer, audit script, and battery runner, and two recorded receipt files — and seven files changed, the repo ledger, the space readme, its check script, and its generator beside the three Lean files. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin and the fresh head's growth recorded here at delta strength; the gate at the fresh head stands as the re-census above records for the pin, unrecorded for the new file in this watch's reading.

## Watch delta — 2026-11-21, the eighty-fifth hourly re-synthesis watch

The watch re-read this repo's live head at c919ad409e112964ac2515216d849c780813ae48 in the full enumeration and read the whole tree at that head (1,272 files, not truncated) and at the last recorded head c3ecf2652cf92d98480a2b1df82dca279b21721d (1,270 files). Every Lean file is byte-identical between the heads, so the proven set is unchanged: the same one hundred twenty-eight theorems with the same name set at both, counted by the watch method over the tree at each pin, with no sorry token and no axiom declaration at either head. The movement is four commits: two files added, the exact battery subject file and its test in the space qualification folder, and four files changed, the space generator, the qualification folder's readme, and the toml port's record and source, none of them Lean. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin; the gate at the fresh head stands unrecorded in this watch's reading, as at the last recorded head.

## Watch delta — 2026-11-22, the ninety-first hourly re-synthesis watch

The watch re-read this repo's live head at f550d3aa8df7af9d9819d6a23830e3e728813781 in the full enumeration and read the whole tree at that head (1,297 files, not truncated) and at the last recorded head c919ad409e112964ac2515216d849c780813ae48 (1,272 files). Every Lean file is byte-identical between the heads, so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each pin. The movement is two commits: twenty-five files added, all a new kernel evidence folder with its controls, ingest and run files and recorded run logs, and one file changed, the repo ledger, none of them Lean. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-11-22, the ninety-fourth hourly re-synthesis watch

The watch re-read this repo's live head at 4ff0c5d2b21d88de09610d7e2a2bd29ebf5281be in the full enumeration and read the whole tree at that head (1,311 files, not truncated) and at the last recorded head f550d3aa8df7af9d9819d6a23830e3e728813781 (1,297 files). No Lean file stands among the changed files between the heads, so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each pin, with no sorry token and no axiom declaration at the fresh head. The movement is three commits: fourteen files added — a date civil core with its battery, bench, vectors, and verification files, a dated port record, and the exact campaign record in the space qualification folder — and four files changed, the repo ledger and the space qualification folder's readme, runner, and test, none of them Lean. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-11-22, the hundred-twelfth hourly re-synthesis watch

The watch re-read this repo's live head at 111b9f4fe3b3e2c120d9f498f4b68baf3620fdd5 in the full enumeration. No Lean file stands among the changed files between the last recorded head 4ff0c5d2b21d88de09610d7e2a2bd29ebf5281be and the fresh head, so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each pin. The movement is thirteen commits of port work: three files added — a dated port record, its model, and one audit verifier — and nine files changed, the repo ledger and the port sources and records of three library homes, none of them Lean. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-11-22, the hundred-fourteenth hourly re-synthesis watch

The watch re-read this repo's live head at f9a80f40151f83ea5b86651a04e499cf927b8ac7 in the full enumeration and read the whole tree at that head (1,446 entries, not truncated) and at the last recorded head 111b9f4fe3b3e2c120d9f498f4b68baf3620fdd5 (1,446 entries). No Lean file stands among the changed files between the heads, so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each pin, with no sorry token and no axiom declaration at the fresh head. The movement is four commits of port work (two landing commits and their merges): no file added or removed, and four files changed — the date source and its record, and the toml source and its record — the toml landing localizing parser state in the remaining scanner faces and the date landing building result tables by direct assignment, none of them Lean. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-11-23, the hundred-seventeenth hourly re-synthesis watch

The watch re-read the live head at 13a5f8787e6ce1152158f63cc72260628e0d749e in the full enumeration and read the whole tree at that head (1,327 entries, not truncated) and at the last recorded head f9a80f40151f83ea5b86651a04e499cf927b8ac7 (1,314 entries). No Lean file stands among the added or changed files between the heads, so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both heads, counted by the watch method over the tree at each pin, with no sorry token at the fresh head. The movement is one commit of port work, the day thirteen text face port: thirteen files added — a dated port record, the ledger change beside it, and the new text face folder with its battery, benchmarks, sources, vectors, and verification scripts — and one file changed, the repo ledger, none of them Lean. Its own record states the battery green on the C and Wasm routes with a measured speed loss and its entry open; that record is read firsthand here and not re-run by this watch. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-11-23, the hundred-nineteenth hourly re-synthesis watch

The watch re-read this repo's live head at acf32d7916f73501ab156d1d5f251d848223adfd in the full enumeration and read the compare between the last recorded head 13a5f8787e6ce1152158f63cc72260628e0d749e and the fresh head. No Lean file stands among the added or changed files between the heads, and the Lean file list is the same twenty-one paths at both heads, so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each pin. The movement is seven commits of port work: four landings — the day fourteen hash face port, span-local readers in the flatbuffer port, integer fast paths in the protobuf port, and an inlined per-byte append in the toml port — and three merges. Twelve files were added, the new hash face folder with its battery, benchmarks, sources, vectors, and verification scripts, and a dated port record, and seven files changed, the repo ledger and the sources and records of the flatbuffer, protobuf, and toml ports, none of them Lean. The hash face landing's own message states its battery green on the C and Wasm routes with a measured speed loss and its entry open; that statement is read firsthand here and not re-run by this watch. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-11-23, the hundred-twenty-ninth hourly re-synthesis watch

The watch re-read this repo's live head at 7bab75175ac0f4c20f6d9efd10bd2b5a4706426e in the full enumeration and read the whole tree at that head (1,342 files, not truncated) and at the last recorded head acf32d7916f73501ab156d1d5f251d848223adfd (1,340 files). Every Lean file is byte-identical between the heads, so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each pin, with no sorry token and no axiom declaration at either head. The movement is nine commits of port work and its evidence, landing as one merged pull: two files added, a dated three-source port record and its independent model, and four files changed, the repo ledger and the text, base encoding, and hash port sources, none of them Lean. The landings reuse a validated span in text decoding, render encoded output with linear-time aggregation, and realize fixed working and output buffers in the hash port, beside deterministic independent model controls for the three sources; their own record states the qualification gates unmeasured, read firsthand here and not re-run by this watch. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-11-23, the hundred-thirtieth hourly re-synthesis watch

The watch re-read this repo's live head at 7108c776be1525d58c61d93db2a39a65f4d2f0d4 in the full enumeration and read the whole tree at that head (1,428 files, not truncated) and at the last recorded head 7bab75175ac0f4c20f6d9efd10bd2b5a4706426e (1,342 files). Every Lean file is byte-identical between the heads, so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each pin, with no sorry token and no axiom declaration at either head. The movement is nine commits: eight day fifteen port landings — seven new port entries, hash faces, a base thirty-two codec, and a stream cipher face, each with its battery, benchmarks, sources, vectors, and verification scripts, beside the selection record and ledger commit — and one commit qualifying a direct gather through the atlas batch adapter. Eighty-six files were added, the new port folders and the atlas and port records, and six files changed, the repo ledger, the port record, and the atlas readme and scripts, none of them Lean. The landings' own messages state their batteries green on both routes with measured speed losses and their entries open; those statements are read firsthand here and not re-run by this watch. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-11-24, the hundred-thirty-ninth hourly re-synthesis watch

The watch re-read this repo's live head at bf391fc0e26d38e4e2f49f7e752e4c206a995516 in the full enumeration and read the whole tree at that head (1,476 files, not truncated) and at the last recorded head 7108c776be1525d58c61d93db2a39a65f4d2f0d4 (1,428 files). Every Lean file is byte-identical between the heads, so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each pin. The movement is four commits of port work: forty-eight files added and none changed or removed — four new port folders, a message authentication code port, a variable length integer encoding port, a quoted printable encoding port, and a thirty-two bit hash port, each with its battery, benchmarks, sources, vectors, and verification scripts beside its record — none of them Lean. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-11-24, the hundred-fortieth hourly re-synthesis watch

The watch re-read this repo's live head at f203d0f295ab2a59383d36d42c8595fd9489d457 in the full enumeration and read the whole tree at that head (1,649 entries, not truncated) and at the last recorded head bf391fc0e26d38e4e2f49f7e752e4c206a995516 (1,621 entries). Every Lean file is byte-identical between the heads, so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each pin. The movement is four commits of day sixteen port work: twenty-six files added — two new port folders, the shake extendable output port and the blake2s hash port, each with its battery, benchmarks, sources, vectors, and verification scripts beside its record, and a dated port record — and one file changed, the repo ledger, none of them Lean. The landings' own messages state their batteries green on both routes with measured speed losses and their entries open; those statements are read firsthand here and not re-run by this watch. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-11-24, the hundred-fifty-third hourly re-synthesis watch

The watch re-read this repo's live head at 5b39f683a7411dd3785e6b1373b82e1181b8c282 in the full enumeration and read the compare between the last recorded head f203d0f295ab2a59383d36d42c8595fd9489d457 and the fresh head. No Lean file stands among the added or changed files between the heads, so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each pin. The movement is seven commits of port work: forty-nine files added — four new port folders, a base eighty-five codec, a sixty-four bit cyclic redundancy check, a half precision float face, and a punycode codec, each with its battery, benchmarks, sources, vectors, and verification scripts beside its record, and a dated port record — and one file changed, the repo ledger, none of them Lean. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-11-24, the hundred-fifty-seventh hourly re-synthesis watch

The watch re-read this repo's live head at fc351afc83221d04cd5b1cb0de14ee425f64caad in the full enumeration and read the whole tree at that head (1,755 entries, not truncated) and at the last recorded head 5b39f683a7411dd3785e6b1373b82e1181b8c282 (1,702 entries), and the compare between the heads. Every Lean file is byte-identical between the heads, so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each pin. The movement is five commits of day eighteen port work: forty-nine files added — four new port folders, a sixteen bit cyclic redundancy check, a Fletcher sixteen checksum, a base sixteen encoding, and a percent encoding, each with its battery, benchmarks, sources, vectors, and verification scripts beside its record, and a dated port record — and one file changed, the repo ledger, none of them Lean. The landings' own messages state their batteries green on both routes with measured speed losses and their entries open; those statements are read firsthand here and not re-run by this watch. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-11-24, the hundred-fifty-ninth hourly re-synthesis watch

The watch re-read this repo's live head at 610547321f1c0937b02a6e711735c96c6fdc8dc5 in the full enumeration and read the whole tree at that head (1,600 files, not truncated) and at the last recorded head fc351afc83221d04cd5b1cb0de14ee425f64caad (1,600 files), and the compare between the heads. Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each pin. The movement is one commit: no file added or removed, and three files changed, the repo ledger and the shake port record and its source, none of them Lean. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-11-26, the two-hundred-fifth hourly re-synthesis watch

The watch re-read this repo's live head at 61eb7159744d7b84a0d91a3154d3daf5c92f3ec8 in the full enumeration and read the whole tree at that head (1,808 entries, not truncated) and at the last recorded head 610547321f1c0937b02a6e711735c96c6fdc8dc5 (1,755 entries), and the compare between the heads. Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each pin. The movement is five commits of port work: forty-nine files added — four new port folders, a base fifty-eight encoding, an eight bit cyclic redundancy check, a thirty-two bit Fletcher checksum, and a Luhn check digit port, each with its battery, benchmarks, sources, vectors, and verification scripts beside its record, and a dated port record — and one file changed, the repo ledger, none of them Lean. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-11-27, the two-hundred-ninth hourly re-synthesis watch

The watch re-read this repo's live head at eb89726954f8c032b6dd05daa1c5cd6caf4f2d10 in the full enumeration and read the whole tree at that head (1,861 entries, not truncated) and at the last recorded head 61eb7159744d7b84a0d91a3154d3daf5c92f3ec8 (1,808 entries), and the compare between the heads. Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each pin. The movement is five commits of day twenty port work: forty-nine files added — four new port folders, an encoding port, a hash port, an error-correcting code port, and a check digit port, each with its battery, benchmarks, sources, vectors, and verification scripts beside its record, and a dated port record — and one file changed, the repo ledger, none of them Lean. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-11-28, the two-hundred-thirty-fourth hourly re-synthesis watch

The watch re-read this repo's live head at 0f72e8f32d8ed7554ca7dd7ad2ee0a19bbc82203 in the full enumeration and read the whole tree at that head (1,875 entries, not truncated) and at the last recorded head eb89726954f8c032b6dd05daa1c5cd6caf4f2d10 (1,861 entries), and the compare between the heads. Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each pin. The movement is five commits of port and gate work: eleven files added — a foreign-file gate with its baseline, ceiling, and orders records, and a dated continuation record with its evidence folder — and seventeen files changed, among them the base eighty-five, sixty-four bit cyclic redundancy check, and half precision port sources, vectors, records, and verification scripts, and the repo ledger, none of them Lean. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-11-29, the two-hundred-sixty-fifth hourly re-synthesis watch

The watch re-read this repo's live head at a746be60071c25c2bcb52b1f744264dfe4a552d3 in the full enumeration and read the whole tree at that head (1,758 files, not truncated) and at the last recorded head 0f72e8f32d8ed7554ca7dd7ad2ee0a19bbc82203 (1,709 files), and the compare between the heads. Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each pin. The movement is five commits of port work: forty-nine files added — four new port folders, the Damm, GTIN, Koopman, and Verhoeff check digit ports, each with its battery, benchmarks, sources, vectors, and verification scripts beside its record, and a dated port record — and one file changed, the repo ledger, none of them Lean. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-11-30, the two-hundred-eighty-eighth hourly re-synthesis watch

The watch re-read this repo's live head at 8d12e666f788396d05335a4d3b01a7dda2cde75a in the full enumeration and read the whole tree at that head (1,758 files, not truncated) and at the last recorded head a746be60071c25c2bcb52b1f744264dfe4a552d3 (1,758 files), and the compare between the heads. Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each pin. The movement is two commits of gate work: no file added or removed, and one file changed, the foreign-file gate script, which now requires exactly one elimination order per admitted foreign path, none of it Lean. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-01, the three-hundred-seventeenth hourly re-synthesis watch

The watch re-read this repo's live head at 86e9e4e48095582426cf51cd883b5bcd76a5c578 in the full enumeration and read the whole tree at that head (2,041 entries, not truncated) and at the last recorded head 8d12e666f788396d05335a4d3b01a7dda2cde75a (1,928 entries), and the compare between the heads. Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each pin. The movement is twenty-one commits: one hundred one files added and eleven changed, none removed. The additions are the day twenty-two ports — a Gray code port, a Base45 port, a Soundex port, and an IBAN validation port, each with its battery, benchmarks, sources, vectors, and verification scripts beside its record, their own messages stating batteries green on both routes with measured speed losses and their entries open, read firsthand here and not re-run by this watch — beside a claims audit folder carrying its rerun scripts and raw outputs, the pull request forty-two reconciliation receipts and records, and dated port records; the changes are the repo ledger and the padding, refusal, and checksum port sources, records, and verification scripts, none of them Lean. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-01, the three-hundred-twentieth hourly re-synthesis watch

The watch re-read this repo's live head at f5009aa8ea8619f564c263b57e464e1edbc5460f in the full enumeration and read the whole tree at that head (2,094 entries, not truncated) and at the last recorded head 86e9e4e48095582426cf51cd883b5bcd76a5c578 (2,041 entries), and the compare between the heads. Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each head, beside the same six checked examples, with no admitted-proof token and no custom axiom declaration at either head. The movement is six commits: forty-nine files added and one changed, none removed. The additions are the day twenty-three ports — a Levenshtein distance port, a Roman numerals port, a Morse code port, and a semantic version precedence port, each with its battery, benchmarks, sources, vectors, and verification scripts beside its record, their own messages stating batteries green on both routes with measured speed losses and their entries open, read firsthand here and not re-run by this watch — beside a dated selection record for the four ports; the one change is the repo ledger. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-02, the three-hundred-twenty-fourth hourly re-synthesis watch

The watch re-read this repo's live head at 71deec672800b41d5174a08f79f5ec920206eb63 in the full enumeration and read the whole tree at that head (2,147 entries, not truncated) and at the last recorded head f5009aa8ea8619f564c263b57e464e1edbc5460f (2,094 entries), and the compare between the heads. Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each head, beside the same six checked examples, with no admitted-proof token and no custom axiom declaration at either head. The movement is six commits of day twenty-four port work: forty-nine files added and one changed, none removed. The additions are four new port folders — a Bresenham line port, a Jaro similarity port, a run length encoding port, and a Vigenere cipher port, each with its battery, benchmarks, sources, vectors, and verification scripts beside its record — beside a dated port record; the one change is the repo ledger, none of them Lean. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-03, the three-hundred-forty-fifth hourly re-synthesis watch

The watch re-read this repo's live head at d70c08e146baffb4fae396a0eeb4318bfa228c2a in the full enumeration and read the whole tree at that head (2,200 entries, not truncated) and at the last recorded head 71deec672800b41d5174a08f79f5ec920206eb63 (2,147 entries), and the compare between the heads. Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each head, beside the same six checked examples, with no admitted-proof token and no custom axiom declaration at either head. The movement is six commits of day twenty-five port work: forty-nine files added and one changed, none removed. The additions are four new port folders — a Dice coefficient port, a longest common subsequence port, a rail fence cipher port, and an sdbm hash port, each with its battery, benchmarks, sources, vectors, and verification scripts beside its record — beside a dated selection record; the one change is the repo ledger, none of them Lean. The port records state their batteries passed twenty-three of twenty-three on both routes, read firsthand here and not re-run by this watch. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-05, the three-hundred-ninety-third hourly re-synthesis watch

The watch re-read this repo's live head at db528a9b8e75940b3704c8b8ecc2a7c9d1178ea7 in the full enumeration and read the whole tree at that head (2,231 entries, not truncated) and at the last recorded head d70c08e146baffb4fae396a0eeb4318bfa228c2a (2,200 entries), and the compare between the heads. Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each head, beside the same six checked examples, with no admitted-proof token and no custom axiom declaration at either head. The movement is seven commits: twenty-eight files added and seven changed, none removed. The additions are a Metamath verifier package in Idol source with its contract and record, its case files and receipts, and three dated port records; the changes are five scalar library sources and the repo ledger, none of them Lean. The verifier and port records state their own executed results, read firsthand here and not re-run by this watch; that work is executed evidence at its own strength, counted nowhere in the proven column. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-05, the four-hundred-second hourly re-synthesis watch

The watch re-read this repo's live head at 33221a772c0e0f779e99069a14c5e76d13359b65 in the full enumeration and read the whole tree at that head (2,036 files, not truncated) and at the last recorded head db528a9b8e75940b3704c8b8ecc2a7c9d1178ea7 (2,034 files), and the compare between the heads. Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each head, beside the same six checked examples, with no admitted-proof token and no custom axiom declaration at either head. The movement is six commits: two files added and two changed, none removed. The additions are two dated port records, a gate record and a text recertification record; the changes are a harness source and one library source in the sha family, none of them Lean. The port records state their own executed results, read firsthand here and not re-run by this watch; that work is executed evidence at its own strength, counted nowhere in the proven column. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-06, the four-hundred-thirteenth hourly re-synthesis watch

The watch re-read this repo's live head at 53a4623a87f26057fbbdae7f6b721995ecdb7202 in the full enumeration and read the whole tree at that head (2,085 entries, not truncated) and at the last recorded head 33221a772c0e0f779e99069a14c5e76d13359b65 (2,036 entries, not truncated), and the compare between the heads. Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one Lean files — so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each head. The movement is one commit: forty-nine files added and one file changed, none removed. The additions are four new port folders, each carrying its Idol source, battery, bench, vectors, record and scripts, beside a dated port record; the change is the repo ledger, none of it Lean. The port record states its own executed results, read firsthand here and not re-run by this watch; that work is executed evidence at its own strength, counted nowhere in the proven column. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-06, the four-hundred-twenty-third hourly re-synthesis watch

The watch re-read this repo's live head at 25d9738d62e371ac9f9f56aac614bc33505c8f27 in the full enumeration and read the whole tree at that head (2,093 files, not truncated) and at the last recorded head 53a4623a87f26057fbbdae7f6b721995ecdb7202 (2,085 files, not truncated), and the compare between the heads. Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one Lean files — so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both, counted by the watch method over the tree at each head, beside the same six checked examples, with no admitted-proof token and no custom axiom declaration at either head. The movement is two commits, a landing and its merge: eight files added and three changed, none removed. The additions are seven malformed and comment proof case files for the Metamath verifier beside a dated port record for the Metamath and Morton work; the changes are the case expectation record and the Metamath and Morton library sources, none of them Lean. The port record states its own executed results, read firsthand here and not re-run by this watch; that work is executed evidence at its own strength, counted nowhere in the proven column. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-07, the four-hundred-thirty-fourth hourly re-synthesis watch

The watch re-read this repo's live head at ad6058d463d61fec917f3e2061a2227f630477f9 in the full enumeration and read the compare between the last recorded head 25d9738d62e371ac9f9f56aac614bc33505c8f27 and the fresh head, and read the whole tree at both heads (2,093 entries at the last recorded head and 2,142 at the fresh head, neither truncated). Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one Lean files — so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both heads, counted by the watch method over the tree at each head, beside the same six checked examples, with no name gained and none lost. The movement is six commits, all landings: fifty files in all, forty-nine added and one changed, none removed and none of them Lean — the additions are four new port homes, for the csv, glob, nanoid, and uuid libraries, each carrying its Idol source, battery, bench, vectors, record, and scripts, beside a dated port record, and the change is the repo ledger. The port record states its own executed results, read firsthand here and not re-run by this watch; that work is executed evidence at its own strength, counted nowhere in the proven column. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-07, the four-hundred-forty-seventh hourly re-synthesis watch

The watch re-read this repo's live head at 7dbc695ce5bb41ecb96deb4fdb0f8460b7a42583 in the full enumeration and read the compare between the last recorded head ad6058d463d61fec917f3e2061a2227f630477f9 and the fresh head, and read the whole tree at both heads (2,347 entries at the last recorded head and 2,349 at the fresh head, neither truncated). Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one Lean files — so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both heads, counted by the watch method over the tree at each head, beside the same six checked examples, with no name gained and none lost. The movement is five commits, three landings and two merges: ten files in all, two added and eight changed, none removed and none of them Lean — the changes are the Idol sources and verification scripts of the csv, glob, nanoid, and uuid libraries, and the additions are two dated port records, one a native gate record for the nanoid work and one a composition record. The port records state their own executed results, read firsthand here and not re-run by this watch; that work is executed evidence at its own strength, counted nowhere in the proven column. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-08, the four-hundred-fifty-fifth hourly re-synthesis watch

The watch re-read this repo's live head at 2b18d453f4998ae62bddefb3996d65b5167b40d8 in the full enumeration and read the compare between the last recorded head 7dbc695ce5bb41ecb96deb4fdb0f8460b7a42583 and the fresh head, and read the whole tree at both heads (2,144 files at the last recorded head and 2,193 at the fresh head, neither truncated). Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one Lean files — so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both heads, counted by the watch method over the tree at each head, beside the same six checked examples, with no name gained and none lost. The movement is six commits, all landings: fifty files in all, forty-nine added and one changed, none removed and none of them Lean — the additions are four new port homes, for the classnames, ms, query, and ulid libraries, each carrying its Idol source, battery, bench, vectors, record, and scripts, beside a dated selection record, and the one change is the repo ledger. The port record states its own executed results, read firsthand here and not re-run by this watch; that work is executed evidence at its own strength, counted nowhere in the proven column. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-08, the four-hundred-fifty-eighth hourly re-synthesis watch

The watch re-read this repo's live head at 7ed79112bee1f07bee6da842af9d277a3dde0382 in the full enumeration and read the compare between the last recorded head 2b18d453f4998ae62bddefb3996d65b5167b40d8 and the fresh head, and read the whole tree at both heads (2,402 entries at the last recorded head and 2,471 at the fresh head, neither truncated). Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one Lean files — so the proven set is unchanged: the same one hundred twenty-eight declarations with the same name set at both heads, counted by the watch method over the tree at each head, beside the same six checked examples, with no name gained and none lost. The movement is nine commits: sixty-nine files in all, sixty-eight added and one changed, none removed and none of them Lean — the additions are sixty-five realized C sources for the remaining verifier homes beside two dated realization records and a sweep log, and the one change is the realization runner script. The records state their own executed results, read firsthand here and not re-run by this watch; that work is executed evidence at its own strength, counted nowhere in the proven column. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-08, the four-hundred-fifty-ninth hourly re-synthesis watch

The watch re-read this repo's live head at d258b8a972c760e5ee6b40aae9b64f4d845f8136 in the full enumeration and read the compare between the last recorded head 7ed79112bee1f07bee6da842af9d277a3dde0382 and the fresh head, and read the whole tree at both heads (2,261 files at the last recorded head and 2,269 at the fresh head, neither truncated). Every proof-bearing file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: the same 128 declarations over the same 125 distinct names at both heads, counted by the watch method over the tree at each head, with no name gained and none lost. The movement is eight commits, four landings and four merges: eleven files in all, eight added and three changed, with none removed and none of them proof-bearing — the work being the realization sweep tested against its pinned toolchain, the sweep and its self-test wired into continuous integration, the sweep verdict printed into the job record, and the recorded run identifiers for the integration runs, beside two new evidence receipts the sweep produced, in the landing commits' own terms. The receipts are recorded evidence for the sweep as run by the repo; this watch read them firsthand in the tree and did not re-run the sweep. The proof-bearing content this annex records is unchanged at the fresh head. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-08, the four-hundred-sixty-fifth hourly re-synthesis watch

The watch re-read this repo's live head at d60f625a56c3fc3db09b1948177afd55006695ef in the full enumeration and read the compare between the last recorded head d258b8a972c760e5ee6b40aae9b64f4d845f8136 and the fresh head, and read the whole tree at both heads (2,269 files at the last recorded head and 2,270 at the fresh head, neither truncated). Every proof-bearing file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: the same 128 declarations over the same 125 distinct names at both heads, counted by the watch method over the tree at each head, beside the same six checked examples, with no name gained and none lost. The movement is seven commits, six landings and one merge: six files in all, one added and five changed, with none removed and none of them proof-bearing — the addition is a dated ordered evidence record in the port folder, and the changes are one Idol source for the class names library and the four verifier scripts for the class names, millisecond, query, and ulid libraries, the work being complete ordered evidence required in each of those verifiers, a byte span scan for class segments without per-character materialization, and the recorded span and exact transcript replay evidence, in the landing commits' own terms. The evidence record states its own results, read firsthand here and not re-run by this watch; that work is recorded evidence at its own strength, counted nowhere in the proven column. The proof-bearing content this annex records is unchanged at the fresh head. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-08, the four-hundred-seventy-fourth hourly re-synthesis watch

The watch re-read this repo's live head at 60100ab3f6b28acb1538e97c56fe609055de9a51 in the full enumeration and read the compare between the last recorded head d60f625a56c3fc3db09b1948177afd55006695ef and the fresh head, and read the whole tree at both heads (2,270 files at the last recorded head and 2,396 at the fresh head, neither truncated). The fifteen commits between them add 126 files and change two, with none removed: a new automation tree of workflow tooling and seed examples, a port record, and a realize bindings list beside a changed realize script and a changed workflow file. No proof file changed among them: all 21 proof files are byte-identical between the heads, the count is unchanged at 128 declarations over the same 125-name set at both heads, counted by the watch method over the tree at each head. This repo's proven set stands unchanged.

## Watch delta — 2026-12-09, the four-hundred-seventy-fifth hourly re-synthesis watch

The watch re-read this repo's live head at ab17f480cebc092d5037db42102e6e50174c3c2a in the full enumeration and read the compare between the last recorded head 60100ab3f6b28acb1538e97c56fe609055de9a51 and the fresh head, and read the whole tree at both heads (2,396 files at the last recorded head and 2,398 at the fresh head, neither truncated). The eleven commits between them add two files and change twelve, with none removed: two dated port records of the sanitizer realization runs, and changes to the realization sources, the realization runner, and the workflow file that runs the realizations under the address and undefined-behavior sanitizers. No proof file changed among them: all 21 proof files are byte-identical between the heads, the count is unchanged at 128 declarations over the same 125-name set at both heads, counted by the watch method over the tree at each head. This repo's proven set stands unchanged. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-09, the four-hundred-seventy-seventh hourly re-synthesis watch

The watch re-read this repo's live head at c2552da61286ab457d722c4f0290919e1603eacc in the full enumeration and read the compare between the last recorded head ab17f480cebc092d5037db42102e6e50174c3c2a and the fresh head, and read the whole tree at both heads (2,653 entries at the last recorded head and 2,707 at the fresh head, neither truncated). The fourteen commits between them add fifty files and change three, with none removed: four new port homes for the chalk, tinymt, cron, and color libraries, each carrying its Idol source, battery, bench, vectors, record, and scripts, beside a dated port record, a sanitizer self test script, and a dated ledger entry; the three changes are the workflow file, the repo ledger, and the sanitizer realization record. No proof file changed among them: all 21 proof files are byte-identical between the heads, the count is unchanged at 128 declarations over the same 125-name set at both heads, counted by the watch method over the tree at each head. This repo's proven set stands unchanged. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-09, the four-hundred-ninety-fifth hourly re-synthesis watch

The watch re-read this repo's live head at a247681c335ee9da525d7df14a6f9482b0e6cc74 in the full enumeration and read the compare between the last recorded head c2552da61286ab457d722c4f0290919e1603eacc and the fresh head, and read the whole tree at both heads (2,448 files at both heads, neither truncated). Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: the same one hundred twenty-eight declarations over the same one hundred twenty-five names at both, counted by the watch method over the tree at each pin. The movement is four commits of sanitizer realization work: no file added or removed, and three files changed, a sanitizer realization record, the realization runner, and a sanitizer self test script, none of them Lean. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-09, the four-hundred-ninety-sixth hourly re-synthesis watch

The watch re-read this repo's live head at 07e18a5da65595ae9601bb98eed09a0624a4e6fb in the full enumeration and read the compare between the last recorded head a247681c335ee9da525d7df14a6f9482b0e6cc74 and the fresh head, and read the whole tree at both heads (2,448 files at the last recorded head and 2,452 at the fresh head, neither truncated). Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: the same one hundred twenty-eight declarations over the same one hundred twenty-five names at both, counted by the watch method over the tree at each pin. The movement is four commits of realization work: four files added, the realization sources in C for the chalk, color, cron, and tinymt ports, and four files changed, the workflow file, a dated port record, the bindings list, and the realization runner, none of them Lean. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-10, the four-hundred-ninety-ninth hourly re-synthesis watch

The watch re-read this repo's live head at 3d0b2b11421053545103746f33052b943968afde in the full enumeration and read the compare between the last recorded head 07e18a5da65595ae9601bb98eed09a0624a4e6fb and the fresh head, and read the whole tree at both heads (2,452 files at the last recorded head and 2,454 at the fresh head, neither truncated). Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: the same one hundred twenty-eight declarations over the same one hundred twenty-five names at both, counted by the watch method over the tree at each pin. The movement is four commits, two landings and two merges: five files in all, two added and three changed, with none removed and none of them Lean — the additions are a census self test script and its census text, and the changes are the workflow file, a dated port record, and the realization runner. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-10, the five-hundredth hourly re-synthesis watch

The watch re-read this repo's live head at 701d0f1557e91bcc5012b98b11aadb5024a97f60 in the full enumeration and read the compare between the last recorded head 3d0b2b11421053545103746f33052b943968afde and the fresh head, and read the whole tree at both heads (2,454 files at the last recorded head and 2,455 at the fresh head, neither truncated). Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: the same one hundred twenty-eight declarations over the same one hundred twenty-five names at both, counted by the watch method over the tree at each pin. The movement is six commits: ten files in all, one added and nine changed, with none removed and none of them Lean — the addition is a dated port record, and the changes are the workflow file, three library source files, a dated record, a bindings list, and the two realization scripts. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-10, the five-hundred-first hourly re-synthesis watch

The watch re-read this repo's live head at c059ad85eb3fa810fb8d26f2edc597c0a2b4a04b in the full enumeration and read the compare between the last recorded head 701d0f1557e91bcc5012b98b11aadb5024a97f60 and the fresh head, and read the whole tree at both heads (2,455 files at the last recorded head and 2,461 at the fresh head, neither truncated). Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: the same one hundred twenty-eight declarations over the same one hundred twenty-five names at both, counted by the watch method over the tree at each pin. The movement is seven commits: twelve files in all, six added and six changed, with none removed and none of them Lean — the additions are differential C sources for six crypto homes, and the changes are the realization workflow file, a port selection workflow and its test, a dated record, and the realization census and script. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-10, the five-hundred-sixth hourly re-synthesis watch

The watch re-read this repo's live head at 43bd7cb49fae824975f49b0ade6c798bc45c9332 in the full enumeration and read the compare between the last recorded head c059ad85eb3fa810fb8d26f2edc597c0a2b4a04b and the fresh head, and read the whole tree at both heads (2,461 files at the last recorded head and 2,463 at the fresh head, neither truncated). Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: the same one hundred twenty-eight declarations over the same one hundred twenty-five names at both, counted by the watch method over the tree at each pin. The movement is two commits: six files in all, two added and four changed, with none removed and none of them Lean — the additions are a color control source and a cron control script, and the changes are the color and cron sources and their two records. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin.

## Watch delta — 2026-12-11, the five-hundred-twenty-first hourly re-synthesis watch

The watch re-read this repo's live head at 8e2a0931df1a111a1c49c223e7f8c3b9c7ded3f5 in the full enumeration and read the compare between the last recorded head 43bd7cb49fae824975f49b0ade6c798bc45c9332 and the fresh head, and read the whole tree at both heads (2,722 tree entries at the last recorded head and 2,742 at the fresh head, neither truncated). Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: one hundred twenty-eight declarations over one hundred twenty-five names, the same name set at both heads, no name gained and none lost. The movement is two commits over twenty-one files, seventeen added and four changed with none removed and none of them Lean — three new library slices (a database variable length integer slice, a Git offset delta slice, and a regular expression quoting slice) with their batteries and records beside dated port records, and four verifier scripts changed. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin and a full theorem level re-census at the fresh head owed.

## Watch delta — 2026-12-11, the five-hundred-thirty-ninth hourly re-synthesis watch

The watch re-read this repo's live head at d51ffdb6683e80fcf0f835a80207a480d015819a in the full enumeration and read the compare between the last recorded head 8e2a0931df1a111a1c49c223e7f8c3b9c7ded3f5 and the fresh head, and read the whole tree at both heads (2,742 tree entries at the last recorded head and 2,763 at the fresh head, neither truncated). Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: one hundred twenty-eight declarations over one hundred twenty-five names, the same name set at both heads, no name gained and none lost. The movement is three commits over twenty-two files, eighteen added and four changed with none removed and none of them Lean — three new library slices (a level database variable length integer slice, a list pack slice, and a compression header slice) with their batteries and records, extended database variable length integer decoding, and dated port records. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin and a full theorem level re-census at the fresh head owed.

## Watch delta — 2026-12-12, the five-hundred-forty-seventh hourly re-synthesis watch

The watch re-read this repo's live head at 067a09b71501e3d50dedbb67d20b3e1059e3a3fa in the full enumeration, read the compare between the last recorded head d51ffdb6683e80fcf0f835a80207a480d015819a and the fresh head, and read the whole tree at both heads (2,763 tree entries and 2,498 files at the last recorded head, 2,780 entries and 2,514 files at the fresh head, neither truncated). Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: one hundred twenty-eight declarations over one hundred twenty-five names, no name gained and none lost. The movement is eleven commits over twenty-three files, sixteen added and seven changed with none removed and none of them Lean: a plus code port with its battery, vectors, and record, and changed digest or changed value rejection controls whose record covers all fourteen differentials. The records read firsthand state 837 of 837 battery cases on the C and Wasm routes, a measured loss of about 69 to 74 times against the C floor, the native route refused, Wasm performance unmeasured, and the remote checks unrun under an Actions budget block; this watch ran no code, so those remain recorded evidence at their own strength, not a proven gain. The census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin and a full theorem level re-census at the fresh head owed.

## Watch delta — 2026-12-12, the five-hundred-fifty-ninth hourly re-synthesis watch

The watch re-read this repo's live head at 6fdacc61f492ebfc22834138db3487561bfe1132 in the full enumeration, read the compare between the last recorded head 067a09b71501e3d50dedbb67d20b3e1059e3a3fa and the fresh head, and read the whole tree at both heads (2,780 tree entries and 2,514 files at the last recorded head, 2,801 entries and 2,533 files at the fresh head, neither truncated). Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: one hundred twenty-eight declarations over one hundred twenty-five names, no name gained and none lost. The movement is five commits over thirty files, nineteen added and eleven changed with none removed and none of them Lean: native spatial tree and ranking ports with their batteries, benches, expected output, notices, and port record, and width and prefix advances in the database variable length and plus code homes with their enlarged batteries and records. This watch read the movement and ran no code, so the port and bench records stand as recorded evidence at their own strength, not a proven gain, and no speed claim is adopted here. Head moved past census pin — re-census owed: the census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin and a full theorem level re-census at the fresh head owed.

## Watch delta — 2026-12-12, the five-hundred-sixtieth hourly re-synthesis watch

The watch re-read this repo's live head at eb578cbbde7faf883767b02634327e0db95b22b3 in the full enumeration, read the compare between the last recorded head 6fdacc61f492ebfc22834138db3487561bfe1132 and the fresh head, and read the whole tree at both heads (2,801 tree entries and 2,533 files at each, neither truncated). Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: one hundred twenty-eight declarations over one hundred twenty-five names, no name gained and none lost. The movement is three commits over four changed files, none added, none removed, and none of them Lean: every sanitizer instrumented transcript is now judged by its own home's verifier before any differential runs, with a ninth control case that keeps every count while changing the printed values, so only the home verifier can reject it. The record read firsthand states nine of nine control cases and a local sanitizer sweep clean at 85 homes with none failed and two unrealized, beside remote checks unrun under an Actions budget block; the branch stands merged at the fresh head although the record was written before that merge. This watch ran no code, so those figures stand as recorded evidence at their own strength, claimed-not-proven here, and no speed claim is adopted. Head moved past census pin — re-census owed: the census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin and a full theorem level re-census at the fresh head owed.

## Watch delta — 2026-12-13, the five-hundred-sixty-eighth hourly re-synthesis watch

The watch re-read this repo's live head at 517f739410c688bdd5bfe3956cfa80e3e15deea3 in the full enumeration, read the compare between the last recorded head eb578cbbde7faf883767b02634327e0db95b22b3 and the fresh head, and read the whole tree at both heads (2,801 tree entries and 2,533 files at the last recorded head, 2,816 entries and 2,547 files at the fresh head, neither truncated). Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: one hundred twenty-eight declarations over one hundred twenty-five names, no name gained and none lost. The movement is one commit over fifteen files, fourteen added and one changed with none removed and none of them Lean: a day thirty-three Porter stemmer port with its source, battery, bench, published vectors, runners, selection record, and port record, beside the ledger entry. The records read firsthand state 23,537 of 23,537 battery cases on the C and Wasm routes with identical output, the native route refused, a measured rate above a from-specification pure Python floor written in the same home, the upstream rate unmeasured because no upstream code was run, and speed against C unmeasured and not claimed. This watch ran no code, so those figures stand as recorded evidence at their own strength, claimed-not-proven here, and no speed claim is adopted. Head moved past census pin — re-census owed: the census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin and a full theorem level re-census at the fresh head owed.

## Watch delta — 2026-12-14, the five-hundred-eighty-ninth hourly re-synthesis watch

The watch re-read this repo's live head at 8ae4638a5c21a955cdb866a57c182d9c767ae01f in the full enumeration, read the compare between the last recorded head 517f739410c688bdd5bfe3956cfa80e3e15deea3 and the fresh head, and read the whole tree at both heads (2,816 tree entries and 2,547 files at the last recorded head, 2,822 entries and 2,552 files at the fresh head, neither truncated). Every Lean file is byte-identical between the heads — the same blob for each of the twenty-one files — so the proven set is unchanged: one hundred twenty-eight declarations over one hundred twenty-five names, no name gained and none lost. The movement is three commits over nine files, five added and four changed with none removed and none of them Lean: the foreign files gate admitting 245 landed foreign paths, baseline and ceiling growing by the same 245 from 319 to 564 with one open elimination order each; and a day thirty-four exact fractions entry, open, with its source, battery, bench, selection record, and home record beside the ledger entry. The records read firsthand state 665 of 665 battery cases on the C and Wasm routes with byte-identical output, the direct native route refused, a measured rate about sixteen times and about five times a from-specification pure Python floor on those routes, the upstream rate unmeasured because no upstream code was run, speed against C unmeasured, and unbounded integers among the named exclusions. This watch ran no code, so those figures stand as recorded evidence at their own strength, claimed-not-proven here, and no speed claim is adopted. Head moved past census pin — re-census owed: the census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin and a full theorem level re-census at the fresh head owed.

## Watch delta — 2026-12-14, the six-hundredth hourly re-synthesis watch

The watch re-read this repo's live head at be1560043d9fe0f91ecdcacf7e7fd4ccb76cfb5a in the full enumeration, read the compare between the last recorded head 8ae4638a5c21a955cdb866a57c182d9c767ae01f and the fresh head, and read the whole tree at both heads (2,822 entries and 2,552 files at the last recorded head, 2,823 entries and 2,553 files at the fresh head, neither truncated). Every Lean file is byte-identical between the heads, the same blob for each of the twenty-one files, so the proven set is unchanged: one hundred twenty-eight declarations over one hundred twenty-five names, no name gained and none lost. The movement is two commits over thirteen files, one added and twelve changed with none removed and none of them Lean: a port record beside changed sources, batteries, expected outputs, and readmes for bounded delta, database record, and compressed frame metadata work. That work is implemented in tree; this watch read the compare and the trees and ran no code or battery, so its claims are claimed-not-proven at this watch's evidence level, no speed claim is adopted, and speed against C is unmeasured here. Head moved past census pin — re-census owed: the census pin stands at 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, with the placements at that pin and a full theorem level re-census at the fresh head owed.

## Watch delta — 2026-12-15, the 04:05 re-synthesis watch

The watch re-read this repo's live head at 345d181e22b430085479c2f5342a0c2a14b22767 in the full enumeration, read the compare from be1560043d9fe0f91ecdcacf7e7fd4ccb76cfb5a, and read both whole trees (2,823 entries and 2,553 files at the last recorded head, 2,829 entries and 2,558 files at the fresh head, neither truncated). The movement is one commit over six files, five added and one changed, none of them Lean: an open day thirty-five address entry with source, battery, bench, and records beside the ledger. This watch ran no code or battery, so that work is claimed-not-proven here, speed against C is unmeasured, and gate state is unknown. Every one of the twenty-one Lean files is byte-identical between the recorded and fresh heads. The watch fetched and parsed them at the fresh head: one hundred twenty-eight theorem declarations over one hundred twenty-five short names, in fourteen files, beside six unnamed examples; sixty-seven carry binder groups, three hundred ninety-four groups in all, with no lemma, no custom axiom declaration, no unfinished proof token, every theorem carrying a proof body, and one hundred fourteen axiom print lines. This replaces the lagging census pin 578b8b3a7e212082bf0d1f8a5a582cca63af3a19, whose tree held twenty Lean files, with a content census at the fresh head; no declaration was lost in this window. No checker was run, so printed axiom values remain unknown.

Declaration evidence, one line per theorem:

```text
redundant/atlas/Atlas.lean:13 theorem Redundant.Atlas.gathered | variables in scope: {K V S A O : Type} | binders: [DecidableEq K] (f : K → V) (venue : K → Nat) (worker : Nat → K → V) (order : List K) (k : K) (present : k ∈ order) (faithful : ∀ j ∈ order, worker (venue j) j = f j) | type: lookup k (emit venue worker order) = some (f k)
redundant/atlas/Atlas.lean:29 theorem Redundant.Atlas.batchComposer | variables in scope: {K V S A O : Type} | binders: [DecidableEq K] (f : K → V) (venue : K → Nat) (worker : Nat → K → V) (order jobs : List K) (cover : ∀ k ∈ jobs, k ∈ order) (faithful : ∀ j ∈ order, worker (venue j) j = f j) | type: jobs.map (fun k => lookup k (emit venue worker order)) = jobs.map (fun k => some (f k))
redundant/atlas/Atlas.lean:37 theorem Redundant.Atlas.workLowerBound | variables in scope: {K V S A O : Type} | binders: [DecidableEq K] (distinct competitor : List K) (nodup : distinct.Nodup) (covers : ∀ k ∈ distinct, k ∈ competitor) | type: distinct.length ≤ competitor.length
redundant/atlas/Atlas.lean:58 theorem Redundant.Atlas.frontierExact | variables in scope: {K V S A O : Type} | binders: (rows : List (Nat × (Nat × Nat × Nat))) (r) | type: r ∈ frontier rows ↔ r ∈ rows ∧ ∀ s ∈ rows, dominates s.2 r.2 = false
redundant/atlas/Atlas.lean:64 theorem Redundant.Atlas.sufficientState | variables in scope: {K V S A O : Type} | binders: (observe : S → O) (step : S → A → S) (group : S → K) (output : ∀ x y, group x = group y → observe x = observe y) (stable : ∀ x y a, group x = group y → group (step x a) = group (step y a)) (x y : S) (same : group x = group y) (word : List A) | type: observe (follow step x word) = observe (follow step y word)
redundant/atlas/Atlas.lean:75 theorem Redundant.Atlas.distinguishLowerBound | variables in scope: {K V S A O : Type} | binders: (observe : S → O) (step : S → A → S) (group : S → K) (output : ∀ x y, group x = group y → observe x = observe y) (stable : ∀ x y a, group x = group y → group (step x a) = group (step y a)) (x y : S) (word : List A) (different : observe (follow step x word) ≠ observe (follow step y word)) | type: group x ≠ group y
redundant/atlas/Atlas.lean:81 theorem Redundant.Atlas.updateScore | variables in scope: {K V S A O : Type} | binders: (old weight next feature : Int) | type: old - weight * feature + next * feature = old + (next - weight) * feature
redundant/atlas/Atlas.lean:85 theorem Redundant.Atlas.breakEven | variables in scope: {K V S A O : Type} | binders: (setup perSaving volume : Nat) (positive : 0 < perSaving) | type: setup ≤ perSaving * volume ↔ (setup + perSaving - 1) / perSaving ≤ volume
redundant/atlas/Atlas.lean:106 theorem Redundant.Atlas.Adler.shifted | variables in scope: {K V S A O : Type} | binders: (xs : List Int) (a b u v : Int) | type: scan xs (a+u) (b+v) = ((scan xs a b).1+u,(scan xs a b).2+v+(xs.length : Int)*u)
redundant/atlas/Atlas.lean:117 theorem Redundant.Atlas.Adler.concatenate | variables in scope: {K V S A O : Type} | binders: (left right : List Int) | type: let p
redundant/atlas/Atlas.lean:130 theorem Redundant.Atlas.Adler.residues | variables in scope: {K V S A O : Type} | binders: (m n a b c d : Int) | type: (((a % m + c % m + (m - 1)) % m), ((b % m + d % m + (n % m) * ((a % m + (m - 1)) % m)) % m)) = ((a + c - 1) % m, (b + d + n * (a-1)) % m)
redundant/atlas/Atlas.lean:160 theorem Redundant.Atlas.bellmanLower | variables in scope: {K V S A O : Type} | binders: {done : S → Prop} {legal : S → A → Prop} {child : S → A → S → Prop} {price : A → Nat} (bound : S → Nat) (terminal : ∀ s, done s → bound s = 0) (step : ∀ s a, legal s a → ∃ t, child s a t ∧ bound s ≤ price a + bound t) (s : S) (budget : Nat) (policy : Within done legal child price s budget) | type: bound s ≤ budget
redundant/atlas/Atlas.lean:170 theorem Redundant.Atlas.minimaxCertificate | variables in scope: {K V S A O : Type} | binders: {done : S → Prop} {legal : S → A → Prop} {child : S → A → S → Prop} {price : A → Nat} (bound : S → Nat) (terminal : ∀ s, done s → bound s = 0) (step : ∀ s a, legal s a → ∃ t, child s a t ∧ bound s ≤ price a + bound t) (s : S) (witness : Within done legal child price s (bound s)) | type: Within done legal child price s (bound s) ∧ ∀ b, Within done legal child price s b → bound s ≤ b
redundant/pareto/Pareto.lean:17 theorem Redundant.Pareto.dominatesIrreflexive | variables in scope: (none) | binders: {Plan : Type u} {Axis : Type v} (cost : Plan → Axis → Nat) (candidate : Plan) | type: ¬ Dominates cost candidate candidate
redundant/pareto/Pareto.lean:24 theorem Redundant.Pareto.dominatesAsymmetric | variables in scope: (none) | binders: {Plan : Type u} {Axis : Type v} (cost : Plan → Axis → Nat) (first second : Plan) (forward : Dominates cost first second) | type: ¬ Dominates cost second first
redundant/pareto/Pareto.lean:38 theorem Redundant.Pareto.noDominatorCertificateSound | variables in scope: (none) | binders: {Plan : Type u} {Axis : Type v} (feasible : Plan → Prop) (cost : Plan → Axis → Nat) (candidate : Plan) (certificate : NoDominatorCertificate feasible cost candidate) | type: Optimal feasible cost candidate
redundant/pareto/Pareto.lean:44 theorem Redundant.Pareto.exclusionCertificateSound | variables in scope: (none) | binders: {Plan : Type u} {Axis : Type v} (feasible : Plan → Prop) (cost : Plan → Axis → Nat) (candidate : Plan) (admitted : feasible candidate) (exclude : ∀ alternative, feasible alternative → (∃ axis, cost candidate axis < cost alternative axis) ∨ (∀ axis, cost candidate axis = cost alternative axis)) | type: Optimal feasible cost candidate
redundant/pareto/Pareto.lean:61 theorem Redundant.Pareto.finiteCoverageTransfersPareto | variables in scope: (none) | binders: {Plan : Type u} {Axis : Type v} (feasible : Plan → Prop) (cost : Plan → Axis → Nat) (enumeration : List Plan) (candidate : Plan) (admitted : feasible candidate) (complete : ∀ alternative, feasible alternative → alternative ∈ enumeration) (frontier : ∀ alternative ∈ enumeration, feasible alternative → ¬ Dominates cost alternative candidate) | type: Optimal feasible cost candidate
redundant/pareto/Pareto.lean:71 theorem Redundant.Pareto.dominanceConeCoverageSound | variables in scope: (none) | binders: {Plan : Type u} {Axis : Type v} (feasible : Plan → Prop) (cost : Plan → Axis → Nat) (enumeration : List Plan) (candidate : Plan) (admitted : feasible candidate) (coversCone : ∀ alternative, feasible alternative → (∀ axis, cost alternative axis ≤ cost candidate axis) → alternative ∈ enumeration) (frontier : ∀ alternative ∈ enumeration, feasible alternative → ¬ Dominates cost alternative candidate) | type: Optimal feasible cost candidate
redundant/pareto/Pareto.lean:83 theorem Redundant.Pareto.normalizationTransfersPareto | variables in scope: (none) | binders: {Concrete : Type u} {Normal : Type v} {Axis : Type w} (feasible : Concrete → Prop) (normalFeasible : Normal → Prop) (cost : Concrete → Axis → Nat) (normalCost : Normal → Axis → Nat) (normalize : Concrete → Normal) (candidate : Concrete) (admitted : feasible candidate) (covered : ∀ alternative, feasible alternative → normalFeasible (normalize alternative)) (noWorse : ∀ alternative, feasible alternative → ∀ axis, normalCost (normalize alternative) axis ≤ cost alternative axis) (candidateExact : ∀ axis, normalCost (normalize candidate) axis = cost candidate axis) (normalOptimal : Optimal normalFeasible normalCost (normalize candidate)) | type: Optimal feasible cost candidate
redundant/pareto/Pareto.lean:106 theorem Redundant.Pareto.coverExclusionSound | variables in scope: (none) | binders: {Plan : Type u} {Axis : Type v} {Cell : Type w} (feasible : Plan → Prop) (cost : Plan → Axis → Nat) (cells : List Cell) (member : Cell → Plan → Prop) (candidate : Plan) (admitted : feasible candidate) (cover : ∀ alternative, feasible alternative → ∃ cell ∈ cells, member cell alternative) (exclude : ∀ cell ∈ cells, ∀ alternative, member cell alternative → feasible alternative → ¬ Dominates cost alternative candidate) | type: Optimal feasible cost candidate
redundant/pareto/Pareto.lean:119 theorem Redundant.Pareto.lowerBoundCoverSound | variables in scope: (none) | binders: {Plan : Type u} {Axis : Type v} {Cell : Type w} (feasible : Plan → Prop) (cost : Plan → Axis → Nat) (cells : List Cell) (member : Cell → Plan → Prop) (lower : Cell → Axis → Nat) (candidate : Plan) (admitted : feasible candidate) (cover : ∀ alternative, feasible alternative → ∃ cell ∈ cells, member cell alternative) (bound : ∀ cell ∈ cells, ∀ alternative, member cell alternative → feasible alternative → ∀ axis, lower cell axis ≤ cost alternative axis) (separates : ∀ cell ∈ cells, (∃ axis, cost candidate axis < lower cell axis) ∨ (∀ axis, cost candidate axis ≤ lower cell axis)) | type: Optimal feasible cost candidate
redundant/pareto/Pareto.lean:147 theorem Redundant.Pareto.weightedScoreMonotone | variables in scope: (none) | binders: {Axis : Type u} (axes : List Axis) (weights first second : Axis → Nat) (bound : ∀ axis ∈ axes, first axis ≤ second axis) | type: score axes weights first ≤ score axes weights second
redundant/pareto/Pareto.lean:158 theorem Redundant.Pareto.weightedScoreStrict | variables in scope: (none) | binders: {Axis : Type u} (axes : List Axis) (weights first second : Axis → Nat) (positive : ∀ axis ∈ axes, 0 < weights axis) (bound : ∀ axis ∈ axes, first axis ≤ second axis) (strict : ∃ axis ∈ axes, first axis < second axis) | type: score axes weights first < score axes weights second
redundant/pareto/Pareto.lean:183 theorem Redundant.Pareto.positiveWeightedMinimumPareto | variables in scope: (none) | binders: {Plan : Type u} {Axis : Type v} (feasible : Plan → Prop) (cost : Plan → Axis → Nat) (axes : List Axis) (weights : Axis → Nat) (candidate : Plan) (admitted : feasible candidate) (allAxes : ∀ axis, axis ∈ axes) (positive : ∀ axis, 0 < weights axis) (minimum : ∀ alternative, feasible alternative → score axes weights (cost candidate) ≤ score axes weights (cost alternative)) | type: Optimal feasible cost candidate
redundant/pareto/Pareto.lean:203 theorem Redundant.Pareto.zeroWeightScalarMinimum | variables in scope: (none) | binders: (none) | type: ∀ alternative, score [false, true] ignoredWeight (ignoredCost true) ≤ score [false, true] ignoredWeight (ignoredCost alternative)
redundant/pareto/Pareto.lean:209 theorem Redundant.Pareto.zeroWeightMinimumNotPareto | variables in scope: (none) | binders: (none) | type: ¬ Optimal (fun _ : Bool => True) ignoredCost true
redundant/pareto/Pareto.lean:218 theorem Redundant.Pareto.omittedAlternativeCounterexample | variables in scope: (none) | binders: (none) | type: (∀ alternative ∈ ([true] : List Bool), ¬ Dominates ignoredCost alternative true) ∧ ¬ Optimal (fun _ : Bool => True) ignoredCost true
redundant/pareto/Pareto.lean:232 theorem Redundant.Pareto.standaloneChoiceOptimal | variables in scope: (none) | binders: (none) | type: Optimal (fun _ : Bool => True) standaloneCost false
redundant/pareto/Pareto.lean:242 theorem Redundant.Pareto.componentOptimaNeedNotCompose | variables in scope: (none) | binders: (none) | type: Optimal (fun _ : Bool => True) standaloneCost false ∧ ¬ Optimal (fun _ : Bool × Bool => True) coupledCost (false, false)
redundant/pareto/Pareto.lean:253 theorem Redundant.Pareto.intervalExclusionSound | variables in scope: (none) | binders: {Axis : Type u} (candidate alternative upper lower : Axis → Nat) (candidateBound : ∀ axis, candidate axis ≤ upper axis) (alternativeBound : ∀ axis, lower axis ≤ alternative axis) (separation : (∃ axis, upper axis < lower axis) ∨ (∀ axis, upper axis ≤ lower axis)) | type: ¬ ((∀ axis, alternative axis ≤ candidate axis) ∧ ∃ axis, alternative axis < candidate axis)
redundant/pareto/Pareto.lean:273 theorem Redundant.Pareto.robustScenarioCertificateSound | variables in scope: (none) | binders: {Plan : Type u} {Axis : Type v} {Scenario : Type w} (admittedScenario : Scenario → Prop) (feasible : Scenario → Plan → Prop) (cost : Scenario → Plan → Axis → Nat) (candidate : Plan) (certificate : ∀ scenario, admittedScenario scenario → NoDominatorCertificate (feasible scenario) (cost scenario) candidate) | type: ∀ scenario, admittedScenario scenario → Optimal (feasible scenario) (cost scenario) candidate
redundant/pareto/Pareto.lean:312 theorem Redundant.Pareto.retentionNormalizationFeasible | variables in scope: (none) | binders: (keys : Nat) (plan : RetentionPlan) (admitted : retentionFeasible keys plan) | type: retentionFeasible keys (normalizeRetention plan)
redundant/pareto/Pareto.lean:316 theorem Redundant.Pareto.retentionNormalizationNoWorse | variables in scope: (none) | binders: (keys repeats workPrice slotPrice fixedCost : Nat) (plan : RetentionPlan) | type: ∀ axis, retentionCost keys repeats workPrice slotPrice fixedCost (normalizeRetention plan) axis ≤ retentionCost keys repeats workPrice slotPrice fixedCost plan axis
redundant/pareto/Pareto.lean:335 theorem Redundant.Pareto.retentionRepresentativeCoverage | variables in scope: (none) | binders: (keys : Nat) (plan : RetentionPlan) (admitted : retentionFeasible keys plan) | type: normalizeRetention plan ∈ (List.range (keys + 1)).map retentionNormal
redundant/pareto/Pareto.lean:343 theorem Redundant.Pareto.retentionNoWorseForcesEquality | variables in scope: (none) | binders: (keys repeats retained : Nat) (repeated : 2 ≤ repeats) (retainedBound : retained ≤ keys) (alternative : RetentionPlan) (workBound : retentionWork keys repeats alternative ≤ retentionWork keys repeats (retentionNormal retained)) (slotBound : retentionSlots alternative ≤ retentionSlots (retentionNormal retained)) | type: alternative = retentionNormal retained
redundant/pareto/Pareto.lean:371 theorem Redundant.Pareto.retentionModelPareto | variables in scope: (none) | binders: (keys repeats workPrice slotPrice fixedCost retained : Nat) (repeated : 2 ≤ repeats) (retainedBound : retained ≤ keys) | type: Optimal (retentionFeasible keys) (retentionCost keys repeats workPrice slotPrice fixedCost) (retentionNormal retained)
redundant/pareto/Pareto.lean:383 theorem Redundant.Pareto.retentionConcretePareto | variables in scope: (none) | binders: (none) | type: Optimal (retentionFeasible 96) (retentionCost 96 4 3 2 100) (retentionNormal 48) ∧ retentionCost 96 4 3 2 100 (retentionNormal 48) .oracleEvaluations = 240 ∧ retentionCost 96 4 3 2 100 (retentionNormal 48) .retainedOpaqueValues = 48 ∧ retentionCost 96 4 3 2 100 (retentionNormal 48) .linearTariff = 916
redundant/pareto/Pareto.lean:391 theorem Redundant.Pareto.retentionArbitraryRedundancy | variables in scope: (none) | binders: (keys retained : Nat) (retainedBound : retained ≤ keys) | type: (∀ extra : Nat, retentionFeasible keys ⟨retained, extra, 0⟩) ∧ (∀ first second : Nat, (RetentionPlan.mk retained first 0) = (RetentionPlan.mk retained second 0) → first = second)
redundant/pareto/Pareto.lean:401 theorem Redundant.Pareto.singleBatchRetentionCanBeDominated | variables in scope: (none) | binders: (none) | type: ¬ Optimal (retentionFeasible 1) (retentionCost 1 1 1 1 0) (retentionNormal 1)
redundant/proof/Campaign.lean:7 theorem Redundant.reconstructionInjective | variables in scope: (none) | binders: {Source : Type u} {Graph : Type v} (encode : Source → Graph) (decode : Graph → Source) (roundtrip : ∀ source, decode (encode source) = source) | type: ∀ first second, encode first = encode second → first = second
redundant/proof/Campaign.lean:17 theorem Redundant.indistinguishableHistoryObstruction | variables in scope: (none) | binders: {History : Type u} {Evidence : Type v} (observe : History → Evidence) (reconstruct : Evidence → History) (first second : History) (same : observe first = observe second) (different : first ≠ second) | type: ¬ (reconstruct (observe first) = first ∧ reconstruct (observe second) = second)
redundant/proof/Campaign.lean:29 theorem Redundant.sufficientAxesPreserveObservations | variables in scope: (none) | binders: {State : Type u} {Axes : Type v} {Observation : Type w} (axes : State → Axes) (observe : State → Observation) (interpret : Axes → Observation) (factorization : ∀ state, interpret (axes state) = observe state) (first second : State) (same : axes first = axes second) | type: observe first = observe second
redundant/proof/Campaign.lean:47 theorem Redundant.abstractionPreservesReachability | variables in scope: (none) | binders: {Concrete : Type u} {Abstract : Type v} (abstract : Concrete → Abstract) (concreteStep : Concrete → Concrete → Prop) (abstractStep : Abstract → Abstract → Prop) (simulation : ∀ before after, concreteStep before after → abstractStep (abstract before) (abstract after)) (initial final : Concrete) (execution : Reach concreteStep initial final) | type: Reach abstractStep (abstract initial) (abstract final)
redundant/proof/Campaign.lean:60 theorem Redundant.abstractSafetyTransfers | variables in scope: (none) | binders: {Concrete : Type u} {Abstract : Type v} (abstract : Concrete → Abstract) (concreteStep : Concrete → Concrete → Prop) (abstractStep : Abstract → Abstract → Prop) (simulation : ∀ before after, concreteStep before after → abstractStep (abstract before) (abstract after)) (safe : Abstract → Prop) (initial final : Concrete) (abstractSafe : ∀ state, Reach abstractStep (abstract initial) state → safe state) (execution : Reach concreteStep initial final) | type: safe (abstract final)
redundant/proof/Campaign.lean:74 theorem Redundant.joinedEffectBound | variables in scope: (none) | binders: {Effect : Type u} (first second firstUpper secondUpper : Effect → Prop) (firstBound : ∀ effect, first effect → firstUpper effect) (secondBound : ∀ effect, second effect → secondUpper effect) | type: ∀ effect, first effect ∨ second effect → firstUpper effect ∨ secondUpper effect
redundant/proof/Campaign.lean:94 theorem Redundant.composerPreservesContract | variables in scope: (none) | binders: {State : Type u} {Observation : Type v} (invariant : State → Prop) (observe : State → Observation) (plan : List (State → State)) (admitted : ∀ rewrite ∈ plan, SafeOn invariant observe rewrite) | type: SafeOn invariant observe (run plan)
redundant/proof/Campaign.lean:111 theorem Redundant.composerPreservesBudget | variables in scope: (none) | binders: {State : Type u} (invariant : State → Prop) (cost : State → Nat) (plan : List (State → State)) (admitted : ∀ rewrite ∈ plan, ∀ state, invariant state → invariant (rewrite state) ∧ cost (rewrite state) ≤ cost state) (state : State) (valid : invariant state) | type: invariant (run plan state) ∧ cost (run plan state) ≤ cost state
redundant/proof/Campaign.lean:127 theorem Redundant.commutingSwap | variables in scope: (none) | binders: {State : Type u} (first second : State → State) (commute : ∀ state, first (second state) = second (first state)) (suffix : List (State → State)) (state : State) | type: run (first :: second :: suffix) state = run (second :: first :: suffix) state
redundant/proof/Campaign.lean:138 theorem Redundant.commutingIdempotentsCompose | variables in scope: (none) | binders: {State : Type u} (first second : State → State) (firstIdempotent : Idempotent first) (secondIdempotent : Idempotent second) (commute : ∀ state, second (first state) = first (second state)) | type: Idempotent (fun state => first (second state))
redundant/proof/Campaign.lean:167 theorem Redundant.leftIdempotent | variables in scope: (none) | binders: (none) | type: Idempotent left
redundant/proof/Campaign.lean:171 theorem Redundant.rightIdempotent | variables in scope: (none) | binders: (none) | type: Idempotent right
redundant/proof/Campaign.lean:175 theorem Redundant.idempotentsNeedNotCompose | variables in scope: (none) | binders: (none) | type: ¬ Idempotent (fun state => left (right state))
redundant/proof/Campaign.lean:193 theorem Redundant.writeKeyAtKey | variables in scope: (none) | binders: {Key : Type u} {Payload : Type v} [DecidableEq Key] (ledger : Key → Option Payload) (key : Key) (payload : Payload) | type: writeKey ledger key payload key = some payload
redundant/proof/Campaign.lean:198 theorem Redundant.writeKeyPreservesOther | variables in scope: (none) | binders: {Key : Type u} {Payload : Type v} [DecidableEq Key] (ledger : Key → Option Payload) (key other : Key) (payload : Payload) (different : other ≠ key) | type: writeKey ledger key payload other = ledger other
redundant/proof/Campaign.lean:204 theorem Redundant.keyedReplayIdempotent | variables in scope: (none) | binders: {Key : Type u} {Payload : Type v} [DecidableEq Key] [DecidableEq Payload] (ledger updated : Key → Option Payload) (key : Key) (payload : Payload) (accepted : appendKeyed ledger key payload = .ok updated) | type: appendKeyed updated key payload = .ok updated
redundant/proof/Campaign.lean:221 theorem Redundant.keyedCollisionRejected | variables in scope: (none) | binders: {Key : Type u} {Payload : Type v} [DecidableEq Key] [DecidableEq Payload] (ledger : Key → Option Payload) (key : Key) (previous proposed : Payload) (found : ledger key = some previous) (different : previous ≠ proposed) | type: appendKeyed ledger key proposed = .error ()
redundant/proof/Campaign.lean:233 theorem Redundant.weightedCostMonotone | variables in scope: (none) | binders: {Axis : Type u} (axes : List Axis) (weights before after : Axis → Nat) (nonregression : ∀ axis ∈ axes, after axis ≤ before axis) | type: weightedCost weights after axes ≤ weightedCost weights before axes
redundant/proof/Campaign.lean:247 theorem Redundant.robustEconomicBound | variables in scope: (none) | binders: (baseline baselineLower candidate candidateUpper overhead : Nat) (baselineBound : baselineLower ≤ baseline) (candidateBound : candidate ≤ candidateUpper) (certificate : candidateUpper + overhead ≤ baselineLower) | type: candidate + overhead ≤ baseline
redundant/proof/Campaign.lean:256 theorem Redundant.contractCoverSound | variables in scope: (none) | binders: {Contract : Type u} {Requirement : Type v} {State : Type w} (selected : List Contract) (required : List Requirement) (provides : Contract → Requirement → Prop) (satisfies : Contract → State → Prop) (holds : Requirement → State → Prop) (cover : ∀ requirement ∈ required, ∃ contract ∈ selected, provides contract requirement) (derivation : ∀ contract requirement, provides contract requirement → ∀ state, satisfies contract state → holds requirement state) (state : State) (valid : ∀ contract ∈ selected, satisfies contract state) | type: ∀ requirement ∈ required, holds requirement state
redundant/proof/Campaign.lean:281 theorem Redundant.hypergraphDerivationSound | variables in scope: (none) | binders: {Fact : Type u} (seed : Fact → Prop) (rules : List (Hyperedge Fact)) (holds : Fact → Prop) (seedSound : ∀ fact, seed fact → holds fact) (ruleSound : ∀ edge ∈ rules, (∀ premise ∈ edge.premises, holds premise) → holds edge.conclusion) (fact : Fact) (proof : Derived seed rules fact) | type: holds fact
redundant/proof/Campaign.lean:291 theorem Redundant.hypergraphWitnessReuse | variables in scope: (none) | binders: {Fact : Type u} (oldSeed newSeed : Fact → Prop) (oldRules newRules : List (Hyperedge Fact)) (seedRetained : ∀ fact, oldSeed fact → newSeed fact) (rulesRetained : ∀ edge ∈ oldRules, edge ∈ newRules) (fact : Fact) (proof : Derived oldSeed oldRules fact) | type: Derived newSeed newRules fact
redundant/proof/Campaign.lean:309 theorem Redundant.minimumSpecification | variables in scope: (none) | binders: {Candidate : Type u} (cost : Candidate → Nat) (first : Candidate) (rest : List Candidate) | type: minimum cost first rest ∈ first :: rest ∧ ∀ candidate ∈ first :: rest, cost (minimum cost first rest) ≤ cost candidate
redundant/proof/Campaign.lean:342 theorem Redundant.minimumFeasible | variables in scope: (none) | binders: {Candidate : Type u} (cost : Candidate → Nat) (first : Candidate) (rest : List Candidate) (feasible : Candidate → Prop) (admitted : ∀ candidate ∈ first :: rest, feasible candidate) | type: feasible (minimum cost first rest)
redundant/proof/Campaign.lean:349 theorem Redundant.minimumOptimalInDeclaredUniverse | variables in scope: (none) | binders: {Candidate : Type u} (cost : Candidate → Nat) (first : Candidate) (rest : List Candidate) (declared : Candidate → Prop) (exhaustive : ∀ candidate, declared candidate → candidate ∈ first :: rest) | type: ∀ candidate, declared candidate → cost (minimum cost first rest) ≤ cost candidate
space/IdolSpace/Economics.lean:30 theorem IdolSpace.Economics.constructed_dominance_transfers | variables in scope: {ι : Type} | binders: (axes : List ι) (mOurs cOurs mTheirs cTheirs : ι → Nat) (hOurs : ∀ i, mOurs i ≤ cOurs i) (hTheirs : ∀ i, cTheirs i ≤ mTheirs i) (hle : ∀ i, i ∈ axes → cOurs i ≤ cTheirs i) (hlt : ∃ i, i ∈ axes ∧ cOurs i < cTheirs i) | type: (∀ i, i ∈ axes → mOurs i ≤ mTheirs i) ∧ ∃ i, i ∈ axes ∧ mOurs i < mTheirs i
space/IdolSpace/Economics.lean:40 theorem IdolSpace.Economics.wrong_direction_fails | variables in scope: {ι : Type} | binders: (none) | type: let cOurs
space/IdolSpace/Economics.lean:53 theorem IdolSpace.Economics.serial_lower_bound | variables in scope: {ι : Type} | binders: (cs : List (Bool × Nat)) (new : List Nat) (hlen : new.length = cs.length) (hkeep : ∀ i (h1 : i < cs.length) (h2 : i < new.length), (cs[i]'h1).1 = false → new[i]'h2 = (cs[i]'h1).2) | type: rest cs ≤ total new
space/IdolSpace/Economics.lean:73 theorem IdolSpace.Economics.bottleneck_bound | variables in scope: {ι : Type} | binders: (none) | type: ∀ (cs : List Nat) (c : Nat), c ∈ cs → c ≤ total cs | [], _, h => by simp at h | x :: xs, c, h => by rcases List.mem_cons.mp h with rfl | h · simp [total] · have
space/IdolSpace/Economics.lean:80 theorem IdolSpace.Economics.money_mono | variables in scope: {ι : Type} | binders: (price a b : Nat) (h : a ≤ b) | type: price * a ≤ price * b
space/IdolSpace/Economics.lean:89 theorem IdolSpace.Economics.lz4_measured_loss | variables in scope: {ι : Type} | binders: (none) | type: lz4PullOurs.all (fun a => lz4PullRef.all (fun r => decide (a < r))) = true ∧ lz4PressOurs.all (fun a => lz4PressRef.all (fun r => decide (a < r))) = true
space/IdolSpace/Effects.lean:23 theorem IdolSpace.Effects.derived_mono | variables in scope: {σ E : Type} | binders: {deps deps' : σ → σ → Prop} (h : ∀ s t, deps s t → deps' s t) (own : σ → E → Prop) (s : σ) (e : E) (hd : derived deps own s e) | type: derived deps' own s e
space/IdolSpace/Effects.lean:32 theorem IdolSpace.Effects.free_iff | variables in scope: {σ E : Type} | binders: (deps : σ → σ → Prop) (own : σ → E → Prop) (s : σ) (e : E) | type: ¬ derived deps own s e ↔ ∀ t, DepStar deps s t → ¬ own t e
space/IdolSpace/Effects.lean:39 theorem IdolSpace.Effects.fold_perm | variables in scope: {σ E : Type} | binders: (own : σ → E → Prop) {ts us : List σ} (hp : ts.Perm us) (e : E) | type: joinList own ts e ↔ joinList own us e
space/IdolSpace/Host.lean:30 theorem IdolSpace.Host.host_cone_spans | variables in scope: (none) | binders: (s : Sym) | type: Reach joined (· = .host) s
space/IdolSpace/Host.lean:36 theorem IdolSpace.Host.perLib_reach | variables in scope: (none) | binders: (s : Sym) (h : Reach perLib (· = .host) s) | type: s = .host
space/IdolSpace/Host.lean:47 theorem IdolSpace.Host.sem_local_joined | variables in scope: (none) | binders: (none) | type: Local joined sem
space/IdolSpace/Host.lean:62 theorem IdolSpace.Host.per_library_graph_misses_host | variables in scope: (none) | binders: (none) | type: (∀ s, Q s (sem old s)) ∧ (∀ s, Reach perLib (· = .host) s → Q s (sem newHost s)) ∧ ¬ Q .a (sem newHost .a) ∧ Reach joined (· = .host) .a
space/IdolSpace/Level3.lean:51 theorem IdolSpace.Level3.idol_runs_pass | variables in scope: (none) | binders: (none) | type: idolRuns.length = 18 ∧ idolRuns.all (fun r => r.passed && r.ok == r.total && r.total > 0) = true
space/IdolSpace/Level3.lean:55 theorem IdolSpace.Level3.level3_total | variables in scope: (none) | binders: (none) | type: level3.length = defs.length
space/IdolSpace/Level3.lean:59 theorem IdolSpace.Level3.level3_counts | variables in scope: (none) | binders: (none) | type: count 0 = 106 ∧ count 1 = 131 ∧ count 2 = 8 ∧ count 3 = 35 ∧ count 4 = 31 ∧ count 5 = 133 ∧ count 6 = 0
space/IdolSpace/Level3.lean:67 theorem IdolSpace.Level3.qualified_have_receipt | variables in scope: (none) | binders: (none) | type: rows.all (fun (d, s) => s != 0 || idolRuns.any (fun r => r.lib == d.lib && r.passed)) = true
space/IdolSpace/Level3.lean:71 theorem IdolSpace.Level3.qualified_not_nested | variables in scope: (none) | binders: (none) | type: rows.all (fun (d, s) => s != 0 || !d.nested) = true
space/IdolSpace/Level3.lean:73 theorem IdolSpace.Level3.jq_no_receipt | variables in scope: (none) | binders: (none) | type: libs[4]? = some ∧ rows.all (fun (d, s) => d.lib != 4 || s == 5) = true ∧ (rows.filter (fun (d, _) => d.lib == 4)).length = 133
space/IdolSpace/Level3.lean:77 theorem IdolSpace.Level3.level2_unchanged | variables in scope: (none) | binders: (none) | type: defs.all (fun d => !d.measured && !d.qualified) = true
space/IdolSpace/Level3.lean:84 theorem IdolSpace.Level3.v1_overlap | variables in scope: (none) | binders: (none) | type: ((DataV1.defs.filter (·.qualified)).filter (fun d => qualified3.contains (Reconcile.key1 d))).length = 105 ∧ (qualified3.filter (fun k => !((DataV1.defs.filter (·.qualified)).map Reconcile.key1).contains k)).length = 1
space/IdolSpace/Merge.lean:36 theorem IdolSpace.Merge.sem_local | variables in scope: (none) | binders: (none) | type: Local deps sem
space/IdolSpace/Merge.lean:48 theorem IdolSpace.Merge.name_merge_unsound | variables in scope: (none) | binders: (none) | type: Qf (sem homeA .f) ∧ ¬ Qf (sem homeB .f) ∧ homeA .f ≠ homeB .f
space/IdolSpace/Merge.lean:52 theorem IdolSpace.Merge.body_merge_unsound | variables in scope: (none) | binders: (none) | type: homeA .f = homeC .f ∧ Qf (sem homeA .f) ∧ ¬ Qf (sem homeC .f)
space/IdolSpace/Merge.lean:56 theorem IdolSpace.Merge.closure_merge_sound | variables in scope: (none) | binders: {σ C β : Type} (deps : σ → σ → Prop) (sem : (σ → C) → σ → β) (hLoc : Local deps sem) (Q : β → Prop) (I J : σ → C) (s : σ) (hclosure : ∀ t, DepStar deps s t → I t = J t) (hq : Q (sem I s)) | type: Q (sem J s)
space/IdolSpace/Observer.lean:29 theorem IdolSpace.Observer.determined_iff_factors | variables in scope: {R O B : Type} | binders: [Inhabited B] (obs : R → O) (b : R → B) | type: Determined obs b ↔ ∃ f : O → B, ∀ r, b r = f (obs r)
space/IdolSpace/Observer.lean:52 theorem IdolSpace.Observer.helper_not_determined | variables in scope: {R O B : Type} | binders: (none) | type: battery helperA = battery helperB ∧ helperA 1 ≠ helperB 1
space/IdolSpace/Observer.lean:55 theorem IdolSpace.Observer.unseen_input_not_determined | variables in scope: {R O B : Type} | binders: (none) | type: battery helperA = battery helperB ∧ root helperA 1 ≠ root helperB 1
space/IdolSpace/Observer.lean:59 theorem IdolSpace.Observer.observed_determined | variables in scope: {R O B : Type} | binders: (none) | type: Determined battery (fun h => root h 0)
space/IdolSpace/Realized.lean:27 theorem IdolSpace.Realized.realized_pass | variables in scope: (none) | binders: (none) | type: realized.all (fun r => r.exit == 0 && r.passed == r.total && r.oracleMismatches == 0 && r.difMismatches == 0) = true
space/IdolSpace/Realized.lean:31 theorem IdolSpace.Realized.realized_counts | variables in scope: (none) | binders: (none) | type: (realized.map (·.passed)).sum = 307 ∧ realized.length = 5 ∧ (realized.filter (·.differential)).map (·.home) = [ , , ]
space/IdolSpace/Realized.lean:35 theorem IdolSpace.Realized.realized_cover | variables in scope: (none) | binders: (none) | type: ((realized.filter (·.lib < libs.length)).map (·.lib)).eraseDups.length = 4 ∧ (realized.filter (·.lib == libs.length)).map (·.home) = [ ]
space/IdolSpace/Realized.lean:39 theorem IdolSpace.Realized.realized_qualifies_nothing | variables in scope: (none) | binders: (none) | type: realized.length > 0 ∧ defs.all (fun d => !d.measured && !d.qualified) = true
space/IdolSpace/Reconcile.lean:30 theorem IdolSpace.Reconcile.same_libraries | variables in scope: (none) | binders: (none) | type: DataV1.libs = Data.libs
space/IdolSpace/Reconcile.lean:32 theorem IdolSpace.Reconcile.names_extend | variables in scope: (none) | binders: (none) | type: Data.names.take DataV1.names.length = DataV1.names
space/IdolSpace/Reconcile.lean:38 theorem IdolSpace.Reconcile.names_fit | variables in scope: (none) | binders: (none) | type: Data.names.length < 1000
space/IdolSpace/Reconcile.lean:46 theorem IdolSpace.Reconcile.v1_qualified_retracted | variables in scope: (none) | binders: (none) | type: (DataV1.defs.filter (·.qualified)).length = 155 ∧ (DataV1.defs.filter (·.qualified)).all (fun d => keys2.contains (key1 d) && !qualified2.contains (key1 d)) = true
space/IdolSpace/Reconcile.lean:52 theorem IdolSpace.Reconcile.v1_keys_kept | variables in scope: (none) | binders: (none) | type: keys1.length = 321 ∧ (keys1.filter (fun k => keys2.contains k)).length = 318
space/IdolSpace/Reconcile.lean:56 theorem IdolSpace.Reconcile.v2_new_keys | variables in scope: (none) | binders: (none) | type: (keys2.filter (fun k => !keys1.contains k)).length = 106
space/IdolSpace/Reconcile.lean:58 theorem IdolSpace.Reconcile.nested_count | variables in scope: (none) | binders: (none) | type: (Data.defs.filter (·.nested)).length = 29
space/IdolSpace/Reconcile.lean:60 theorem IdolSpace.Reconcile.jq_nested_is_n | variables in scope: (none) | binders: (none) | type: (Data.defs.filter (fun d => d.lib == 4 && d.nested)).map (fun d => Data.names[d.name]?) = [some ]
space/IdolSpace/Temporal.lean:25 theorem IdolSpace.Temporal.append_keeps_history | variables in scope: (none) | binders: (hist later : List V) (i : Nat) (h : i < hist.length) | type: (hist ++ later)[i]? = hist[i]?
space/IdolSpace/Temporal.lean:29 theorem IdolSpace.Temporal.no_monotone_verdicts | variables in scope: (none) | binders: (none) | type: ∃ hist : List V, hist[0]? = some .pass ∧ hist[1]? = some .fail
space/IdolSpace/Temporal.lean:32 theorem IdolSpace.Temporal.carries_if_closure_unchanged | variables in scope: (none) | binders: {σ C β : Type} (deps : σ → σ → Prop) (sem : (σ → C) → σ → β) (hLoc : Local deps sem) (Q : β → Prop) (before after : σ → C) (s : σ) (h : ∀ t, DepStar deps s t → before t = after t) (hq : Q (sem before s)) | type: Q (sem after s)
space/IdolSpace/Witnessed.lean:33 theorem IdolSpace.Witnessed.chain_defs | variables in scope: (none) | binders: (none) | type: defs.all chainOk = true
space/IdolSpace/Witnessed.lean:35 theorem IdolSpace.Witnessed.chain_counts | variables in scope: (none) | binders: (none) | type: counts.all (fun c => decide (c.qualified ≤ c.measured) && decide (c.measured ≤ c.source) && decide (c.source ≤ c.nodes)) = true
space/IdolSpace/Witnessed.lean:39 theorem IdolSpace.Witnessed.all_source | variables in scope: (none) | binders: (none) | type: counts.all (fun c => c.source == c.nodes) = true
space/IdolSpace/Witnessed.lean:41 theorem IdolSpace.Witnessed.nothing_qualified | variables in scope: (none) | binders: (none) | type: counts.all (fun c => c.measured == 0 && c.qualified == 0 && c.execs == 0 && c.proofs == 0) = true ∧ defs.all (fun d => !d.measured && !d.qualified) = true
space/IdolSpace/Witnessed.lean:45 theorem IdolSpace.Witnessed.def_count | variables in scope: (none) | binders: (none) | type: defs.length = 444 ∧ counts.length = 14
space/IdolSpace/Witnessed.lean:49 theorem IdolSpace.Witnessed.jq_unmeasured | variables in scope: (none) | binders: (none) | type: libs[jq]? = some ∧ (defs.filter (·.lib == jq)).length = 133 ∧ (defs.filter (fun d => d.lib == jq && (d.measured || d.qualified))).length = 0
space/IdolSpace/Witnessed.lean:70 theorem IdolSpace.Witnessed.shared_count | variables in scope: (none) | binders: (none) | type: shared.length = 70
space/IdolSpace/Witnessed.lean:73 theorem IdolSpace.Witnessed.shared_same_body | variables in scope: (none) | binders: (none) | type: (shared.filter sameBody).length = 26
space/IdolSpace/Witnessed.lean:76 theorem IdolSpace.Witnessed.shared_bodies_differ | variables in scope: (none) | binders: (none) | type: (shared.filter bodiesDiffer).length = 44
space/IdolSpace/Witnessed.lean:78 theorem IdolSpace.Witnessed.joined_disjoint | variables in scope: (none) | binders: (none) | type: joined.nodes = (counts.map (·.nodes)).sum ∧ joined.edges = (counts.map (·.edges)).sum ∧ joined.execs = 0 ∧ joined.proofs = 0
space/IdolSpace/WitnessedV1.lean:33 theorem IdolSpace.WitnessedV1.chain_defs | variables in scope: (none) | binders: (none) | type: defs.all chainOk = true
space/IdolSpace/WitnessedV1.lean:35 theorem IdolSpace.WitnessedV1.chain_counts | variables in scope: (none) | binders: (none) | type: counts.all (fun c => decide (c.qualified ≤ c.observed) && decide (c.observed ≤ c.possible)) = true
space/IdolSpace/WitnessedV1.lean:42 theorem IdolSpace.WitnessedV1.qualified_is_observed | variables in scope: (none) | binders: (none) | type: defs.all (fun d => d.qualified == (d.observed && gateHolds d.lib)) = true
space/IdolSpace/WitnessedV1.lean:45 theorem IdolSpace.WitnessedV1.observed_count | variables in scope: (none) | binders: (none) | type: (defs.filter (·.observed)).length = 155
space/IdolSpace/WitnessedV1.lean:47 theorem IdolSpace.WitnessedV1.substring_observations | variables in scope: (none) | binders: (none) | type: (defs.filter (fun d => d.observed && !d.token)).length = 9
space/IdolSpace/WitnessedV1.lean:52 theorem IdolSpace.WitnessedV1.jq_no_direct_observer | variables in scope: (none) | binders: (none) | type: libs[jq]? = some ∧ (defs.filter (fun d => d.lib == jq && d.observed)).length = 0 ∧ (counts.find? (·.lib == jq)).map (·.qualified) = some 1320
space/IdolSpace/WitnessedV1.lean:66 theorem IdolSpace.WitnessedV1.shared_count | variables in scope: (none) | binders: (none) | type: shared.length = 56
space/IdolSpace/WitnessedV1.lean:68 theorem IdolSpace.WitnessedV1.shared_all_differ | variables in scope: (none) | binders: (none) | type: shared.all (fun n => let hs := (defs.filter (·.name == n)).map (·.shape) hs.eraseDups.length == hs.length) = true
space/IdolSpace/WitnessedV1.lean:73 theorem IdolSpace.WitnessedV1.name_merge_leaks | variables in scope: (none) | binders: (none) | type: leaks.length = 14
```

## Watch delta — 2026-12-15, the 15:05 re-synthesis watch

The watch re-read this repo's live head at 03901bf832d61bfc9ffa1a19865477e09a78c4af in the full enumeration, read the compare from 345d181e22b430085479c2f5342a0c2a14b22767, and read both whole trees (2,829 entries and 2,558 files at the last recorded head, 2,830 entries and 2,559 files at the fresh head, neither truncated). The movement is two commits: one port record added and six files changed, none removed and none of them Lean. In source, four home verification scripts now build the expected lines from their anchors and vectors and refuse any transcript that is not exact, complete, and ordered, beside changed bindings and added self test controls. Those controls are implemented in the tree; this watch read the compare and ran no code, battery, or gate, so their execution claims are claimed-not-proven here, their gate state is unknown, and speed against C is unmeasured. Every one of the twenty-one Lean files is byte-identical between the heads. The watch fetched and scanned them at the fresh head: one hundred twenty-eight theorem declarations in fourteen files, beside six unnamed examples; the identical blobs carry the three hundred ninety-four binder groups, premises, standing variables, non-claims, and declaration evidence recorded at the prior census pin above, with no lemma, no custom axiom declaration, no unfinished proof token, and one hundred fourteen axiom print lines. No checker was run, so printed axiom values remain unknown. No declaration was lost or gained, and the census pin moves to the fresh head.
