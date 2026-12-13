# idol-eyes — theorem census

Pin 1dc24f4fcd8240ab6fbc9056dba7726e5c62bd98. Private. The
repo's own description: Idol-native computer perception,
control, and interface work — graph-owned semantics,
verified outcomes, and measured parity and dominance
against the incumbent perception tool it names, carried
as release gates.

Censused by the forty-fourth hourly re-synthesis watch
(2026-11-20), which read the tree at the pin in full
through the gh route (124 files, no read truncated) and
the four proof files with it, and read the tree at the
last recorded head 036df3b3e9b10e78938e5b54b82750ad6a1cae40
in the same pass (102 files, no read truncated): that
head carried no proof-assistant source at all, so this
repo is newly proof-bearing in this window, and the
determination rests on the content read at both heads,
never on the name. The movement
between the heads is thirteen commits: twenty-two files
added and one changed, the makefile, none removed.

## The thesis, in plain English

The repo founds its campaign on one canonical record
log and proves the certification law over that log. A
candidate build is admitted over its predecessor exactly
when, on every registered dimension, both states are
measured and every candidate reading is at least every
predecessor reading; an unmeasured dimension refuses
admission, and a regression, once present, refuses
forever. Meeting the union of the incumbents is exactly
admission over each incumbent one by one, and exactly
domination of the pooled peak list — so the campaign's
release gate is a theorem, not a convention.

## Theorem census — 61 declarations in four Lean files

The canonical file — 24 declarations. It restates the
derivability and hypergraph definitions mirrored from
the optimality home at its named pin, the optimality
repo's last recorded head before this watch, and proves
them again from the definitions: derivability is the
least closure, monotone in the edge set, with roots as
the empty-premise edges. It then states the
resolution-chain model for the first time in the estate:
terms identified by a total equivalence at each
resolution level, the levels forming a finite chain,
analysis admitted only at the symbol level or finer, and
one append-only record log as the only source of truth —
and proves the view laws over that log: the equivalences
nest along the chain, projections between levels
compose, the view is invariant under reordering of the
log, appending only ever adds edges, colors, and
derivations, the join of two views is their union, and
appending a record already present changes nothing.

The certification file — 23 declarations. The gate over
the canonical log: the executable decision computes
exactly the admission relation; admission is invariant
under permutation of either log and passes to sublists;
a regression refuses, and the refusal survives every
later append, in both the plain and the appended form;
an unmeasured dimension refuses; every admission
carries, for each registered dimension, a measured
witness reading in the candidate view; admission is
transitive and composes over consecutive steps, with the
pairwise and endpoint forms equal; the registered
dimension set only shrinks along a certified chain; and
a strict beat on every dimension implies admission,
while a tie is not a beat and a loss is not a beat.

The union file — 14 declarations. Meeting the union of
the incumbents: the executable decision computes
exactly the meeting relation; meeting the union is
exactly admission over each incumbent and exactly
domination of the pooled peak list; an unmeasured
incumbent refuses the meeting; and the ceiling form —
where an incumbent already sits at a declared maximum,
beating the union is beating the ceiling reading — with
the union beat results and regression finality for the
union gate.

The axioms file — no declarations. It prints axiom
lines for twenty-nine of the sixty-one theorems,
sixteen from the certification file and thirteen from
the union file. The canonical file's twenty-four
theorems carry no printed line there, so their axiom
state is unrecorded from that file.

## Controls and gate evidence

No dedicated controls file stands in the tree. The
refusal results stand as proved controls inside the
developments themselves: regression finality in both
files, the unmeasured refusals, and the tie and loss
results in the certification file. A check script
stands in the proof folder: it requires the named Lean
version, rejects the proof escape tokens in the three
proof files, compiles them in order, and runs the
axioms file. No recorded run of that script stands in
the tree at the pin, so a passing gate at the pin is
unrecorded — the gate state is unknown from recorded
evidence, not green. The watch scan found no escape
token in the three proof files, the same scan the
script itself performs. The campaign results record in
the bench folder is executed evidence about the
perception campaign; it stands outside the proof
folder and is not a theorem.

## Premises — named in the files, carried, not proved

- Score normalization at ingest is faithful: the
  direction and unit of each dimension survive
  normalization. Stated in the certification file's
  header.
- A measurement record states what was measured, under
  the campaign's same-contract rules. Stated in the
  certification file's header.
- The declared maximum is the true maximum of the
  dimension's normalized score, and a failed run is
  ingested with score zero on every cost dimension.
  Stated in the union file's header.
- Mirror fidelity: the canonical file's definitions are
  restated from the optimality home at its named pin;
  their faithfulness rests on the reading recorded
  here, as with every mirrored definition in the
  estate.

## Absent and proposed

Nothing further is claimed in the proof folder. The
repo's wider parity and dominance claims, named in its
description as release gates, are campaign claims: they
stand on the executed campaign record, not on these
theorems, and no theorem in the tree measures a run.

State: PROVEN at the pin for the sixty-one declarations
above, as Lean source read in full by this watch, with
the four named premises carried at exactly the states
the files themselves state, the canonical file's axiom
state unrecorded, and the gate's passing run at the pin
unrecorded.

## Watch delta — 2026-11-20, the forty-sixth hourly re-synthesis watch

The watch re-read the live head at 1b0e92d37f87c62197486e812ab90ba28dd381a7 in the full enumeration and read the whole tree at that head (125 files, not truncated). Every Lean file in the tree is byte-identical between the census pin 1dc24f4fcd8240ab6fbc9056dba7726e5c62bd98 and the fresh head — the same blob for each of the four proof files, carrying the same sixty-one declarations with the same name set, counted by the watch method over the tree at each pin. The movement between the heads is harness evidence work only, in two commits: one file added, a retained offline evidence record for an executed gap attempt at a compiler seat, and one file changed, the harness document recording that attempt — compilation refused, the battery unrun, the evidence retained. The proven set this annex records is unchanged at the fresh head, at the strength and with the gate state the census above records: proven in source at the pin, the gate's passing run at the fresh head still unrecorded.

## Watch delta — 2026-11-21, the seventieth hourly re-synthesis watch

The watch re-read this repo's live head at 4586347ff8316a85a2ca06016bb062546d21eef9 in the full enumeration and read the whole tree at that head (167 files, not truncated) and at the last recorded head 1b0e92d37f87c62197486e812ab90ba28dd381a7 (125 files). Every Lean file is byte-identical between the heads, so the proven set is unchanged: the same sixty-one declarations with the same name set at both, counted by the watch method over the tree at each pin. The movement is three commits of audit evidence work only: forty-two files added, all in one dated claims audit folder — its claims ledger, the audit and rerun scripts, the raw run outputs, the recorded Lean check outputs and theorem scans, and the record-layer rerun records — and no file changed or removed. The proven set this annex records stands unchanged at the fresh head, at the strength and with the gate state the census above records.

## Watch delta — 2026-11-22, the ninety-first hourly re-synthesis watch

The watch re-read this repo's live head at 48ca231dc5ad668a55e4a6a0b71df7875b27d16c in the full enumeration and read the whole tree at that head (178 files, not truncated) and at the last recorded head 4586347ff8316a85a2ca06016bb062546d21eef9 (167 files). The proven set grew: ninety-seven declarations, up from sixty-one, with thirty-six distinct names gained and none lost, counted by the watch method over the tree at each pin. The movement is seven commits: eleven files added, including two new Lean files, an action development and a plan development in the proof folder, beside action protocol and bench files, and ten files changed, including the axioms file and the check script. The census pin stands at 1dc24f4fcd8240ab6fbc9056dba7726e5c62bd98, with the placements at that pin; a full theorem-level re-census at the fresh head is owed.

## Watch delta — 2026-12-07, the four-hundred-forty-first hourly re-synthesis watch

The watch re-read this repo's live head at a0823d6fcae9cc9e352a57fbf254ee7674c9c046 in the full enumeration and read the compare between the last recorded head 48ca231dc5ad668a55e4a6a0b71df7875b27d16c and the fresh head, and read the whole tree at both heads (210 entries at the last recorded head and 234 at the fresh head, neither truncated). Every proof-bearing file is byte-identical between the heads — the same blob for each of the six Lean files — so the proven set is unchanged: the same 97 declarations with the same name set at both heads, counted by the watch method over the tree at each head, with no name gained and none lost, and no admitted-proof token and no custom axiom declaration in any Lean file at either head. The movement is two commits: twenty-three files in all, sixteen added and seven changed, none of them proof-bearing — the additions are the dated offline evidence sets, the solve and net check work, a browser driver, and the gate tools, and the changes are the harness and browser records and protocol files, the work being the executed harness battery, the solve loop, the net face, the seventh campaign, and the standing gates, in the landing commit's own terms. The proven set this annex records is unchanged at the fresh head, at the strength and with the gate state the census above records: proven in source at the pin, the gate's passing run at the fresh head still unrecorded. The census pin stands at 1dc24f4fcd8240ab6fbc9056dba7726e5c62bd98, with the placements at that pin; a full theorem-level re-census at the fresh head remains owed for the growth recorded at the ninety-first watch.

## Watch delta — 2026-12-10, the five-hundredth hourly re-synthesis watch

The watch re-read this repo's live head at a44924fc60484578baa53d1059b630eb111e4cac in the full enumeration and read the compare between the last recorded head a0823d6fcae9cc9e352a57fbf254ee7674c9c046 and the fresh head, and read the whole tree at both heads (194 files at the last recorded head and 203 at the fresh head, neither truncated). Every proof file is byte-identical between the heads — the same blob for each of the six files — so the proven set is unchanged: the same ninety-seven declarations over the same ninety-seven names at both, counted by the watch method over the tree at each pin. The movement is four commits: fifteen files in all, nine added and six changed, with none removed and none of them proof-bearing — the additions are campaign and compiler tooling, campaign records and notes, a benchmark record, and a test file, and the changes run over the makefile, the readme, the acceptance note, the settings file, and two test files. The census pin stands at 1dc24f4fcd8240ab6fbc9056dba7726e5c62bd98, with the placements at that pin.

## Watch delta — 2026-12-11, the five-hundred-twenty-first hourly re-synthesis watch

The watch re-read this repo's live head at 3430cf4d3b7dd39b35c473065550b8ffeea86a35 in the full enumeration and read the compare between the last recorded head a44924fc60484578baa53d1059b630eb111e4cac and the fresh head, and read the whole tree at both heads (243 tree entries at the last recorded head and 244 at the fresh head, neither truncated). Every proof file is byte-identical between the heads — the same blob for each of the six Lean files — so the proven set is unchanged: ninety-seven declarations with the same name set at both heads, no name gained and none lost. The movement is two commits over three files, one added and two changed with none removed and no proof file among them — a capability ledger record added, and the check and gate tools changed. The census pin stands at 1dc24f4fcd8240ab6fbc9056dba7726e5c62bd98, with the placements at that pin and a full theorem level re-census at the fresh head owed.

## Watch delta — 2026-12-12, the five-hundred-fifty-ninth hourly re-synthesis watch

The watch re-read this repo's live head at 58170df1223ffc873b1f7d1b36934d51270c96a6 in the full enumeration, read the compare between the last recorded head 3430cf4d3b7dd39b35c473065550b8ffeea86a35 and the fresh head, and read the whole tree at both heads (244 tree entries and 204 files at the last recorded head, 263 entries and 218 files at the fresh head, neither truncated). Every proof file is byte-identical between the heads — the same blob for each of the six Lean files — so the proven set is unchanged: ninety-seven declarations with the same name set at both heads, no name gained and none lost. The movement is two commits over nineteen files, fourteen added and five changed with none removed and no proof file among them — a five stage self hosting gate in place of a scalar slice, over token streams, parse trees, type verdicts, emitted bytes, and the release run, with a frozen corpus, its manifest, and its tests; the commit record states the stages stay open on that host because the pinned idol tree is not reachable there, relayed here and not rerun by this watch. Head moved past census pin — re-census owed: the census pin stands at 1dc24f4fcd8240ab6fbc9056dba7726e5c62bd98, with the placements at that pin and a full theorem level re-census at the fresh head owed.
