# Census — deterministic-llms

## Pin and identity

- Census pin and live head (read in the sixty-second
  enumeration, 2026-11-20):
  6151727a7ec67d15fdbb0fbfa48c2f305057aa69
- Visibility: public. Default branch: master.
- Description (the listing carries none; the repo's own
  readme names it): parametric deterministic language
  models — generation as a deterministic function of
  the content and a few named, meaningful weights,
  decided by a certified best-first rule and rewritable
  incrementally.
- The repo entered the census in the sixty-first
  enumeration as a long-tail row at its first commit,
  a tree holding a single ignore file and nothing
  else. In this window it landed its whole content in
  five commits: a specification, a claims ledger, a
  Python harness, frozen task contracts, recorded run
  outputs, and a Lean package. Its tree now stands at
  thirty-seven files.
- Toolchain: Lean 4.19.0, pinned in its toolchain
  file. No Mathlib; the package imports only the
  standard distribution.
- Determination: proof-bearing by content — Lean
  sources, a gate script, and a recorded gate log
  stand in the tree, found by the content check on
  this enumeration, not by its name. The repo is
  newly proof-bearing in this pass.

## Thesis, in plain English

Decoding is a total deterministic function of two
inputs only: the content so far and a short vector of
named weights, one per meaningful axis of the next
token (repetition, a repeated three-token run, a
banned word, a topic word, a sentence end, an
embedding direction, and a do-nothing axis). Each
candidate token is scored in exact integer arithmetic
— a base score from the model plus the weighted sum
of its axis features — and a certified best-first
rule picks the highest score, breaking ties by the
lowest token number, with a certificate whose margin
says by how much the pick beats every rival. A weight
change rewrites the run incrementally: the rescored
run is proved equal to the run recomputed from the
base scores. The model exercised is one small named
model at one named size, named in the repo's ledger;
every quality figure in that ledger is a small-sample
executed estimate, counted nowhere in the proven
column here.

## What stands at the pin — 54 theorems in four Lean files

Counted firsthand over the tree at the pin: 54
theorem declarations in four files, beside an
executable file and a package file carrying no
declarations. No sorry token and no custom axiom
declaration stands in any Lean file by this watch's
scan. The files group as the repo's own specification
groups them, restated here in plain terms:

- The core file (31): the strict order on candidates
  is transitive and irreflexive in both its plain and
  its negated forms; the one-pass pick is a candidate,
  nothing beats it, and the unbeaten candidate is
  unique; the pick and every generation are the same
  under any candidate order; certification is sound
  — a certified pick strictly beats every other
  token by at least the margin — and complete — a
  strictly best token is picked and certified;
  rescoring a scored list by a weight change equals
  recomputing the scores with the new weights, per
  step and per generation; inside the margin box the
  pick is unchanged without recompute; an axis that
  is zero on every candidate changes no score, no
  pick, and no generation, whatever its weight; a
  cache of base scores that is correct on its keys is
  invisible; outputs extend their content; cached
  lookup is correct; and the reweighted generation
  that reuses cached base scores equals the
  generation from scratch.
- The search file (19): the dominance and sum laws
  for vectors; the online archive holds exactly the
  Pareto front of what has arrived, after every
  arrival and in any arrival order; for an additive
  score over independent factors, the plan of
  per-factor minima is a plan and no plan scores
  lower; and Chebyshev weights aimed at a front point
  give that point its target score while every point
  that does not strictly dominate it scores at least
  as much, so every front point is a minimizer of
  some such weighting. By the repo's own statement
  this file is copied unchanged from the redundant
  compute repo's seventh pull request — a second
  home for the same content, counted here as this
  tree carries it and credited to its first home in
  the synthesis placement.
- The skipping file (2): tokens accepted from a
  drafted continuation are exactly the next tokens of
  the rule's own generation; and acceptance under a
  batched forward pass equals acceptance under
  per-step scoring when the two scorings agree —
  that agreement is an explicit premise of the
  theorem, not a hidden assumption.
- The sparse file (2): a list-membership helper, and
  the exact sparse rule — after a weight change the
  pick is the best of the candidates whose score
  moved together with the single best unmoved
  candidate, with no margin and no box required,
  exact whenever the moved set is known.

## Premises, absent set, and unmeasured cells

- On named premises: the batched-forward equality
  above, carried as a premise in the theorem's own
  statement and measured in the repo's run — bitwise
  equal at every one of 479 positions on the recorded
  configuration, an executed result at its own
  strength. The determinism of the float forward pass
  itself is not proved and is carried as measured;
  what an axis means and whether outputs are good
  are likewise measured, never proved, as the repo's
  own specification states.
- Refuted in the repo's own ledger, at executed
  strength: cross-history sharing of drafted work on
  its data (almost all reuse is a history repeating
  itself); unverified skipping as exact; the margin
  box as a frequent saver of recompute; the topic
  axis at its declared weight; and the decompiling
  hypothesis for embedding directions at the declared
  weight, on held-out words against a random-direction
  control. The broader decompiling claim — attention
  or other weight families, a whole model rewritten
  — stands unmeasured, as the repo prints.
- Absent and unmeasured, as the repo itself prints:
  any model other than the one small named model;
  quality judged by people; long outputs; determinism
  across machines, processor types, or runtime
  versions; native or Idol implementations; the exact
  cone region per step; and decompilation beyond the
  token embedding.

## Controls and gate state

- Controls in tree: two proved standing controls in
  the search file — an unsupported front point that
  aimed Chebyshev weights reach, proved by decision,
  and the companion result that no positive weighted
  sum picks that point. Beside them stand executed
  controls, counted as executed evidence and not as
  theorems: a clean three-step fixture that the gate
  replay must pass and a tampered copy that it must
  fail, both wired into the repo's continuous
  integration workflow; a do-nothing axis control
  that changes nothing across its three task sets;
  and gamed controls, labelled gamed in the ledger
  and never counted.
- Gate state: green at the pin by the repo's recorded
  log — the recorded check output in the tree shows
  the cold build completing, axiom lines printed for
  seventeen named theorems, every one inside the
  standard three (propositional extensionality,
  classical choice, quotient soundness, in subsets),
  and the check passing. The gate script builds the
  library and the executable with warnings as errors,
  scans for escape tokens and custom axioms, and
  fails closed on any axiom-check error — a recorded
  correction in the repo's ledger, whose tamper
  control (an inserted sorry) now fails the gate.
  Whether the integration workflow passes on the host
  is reported on the repo's pull request, not claimed
  here.

State: PROVEN in source at the pin for the 54
theorems, on the recorded gate log at the pin — the
batch acceptance result under its in-statement
premise, the search file carried as a copied second
home at the repo's own statement, the specification's
empirical ledger at its own executed verdicts
(verified, corrected, refuted, and unmeasured as it
prints them), and the unmeasured cells standing as
named above. The census pin is set to the fresh head
on this first proof census; the placements in the
synthesis and the ledger row are entered at the pin
in this same pass.

## Watch delta — 2026-11-20, the sixty-fourth hourly re-synthesis watch

The watch re-read this repo's live head at 8c4aa56af769ccba2b32e7a11c160cffc3f34227 in the full enumeration. Every Lean file is byte-identical between the census pin 6151727a7ec67d15fdbb0fbfa48c2f305057aa69 and that head, so the proven set is unchanged: 54 theorems in four files, the same name set at both pins, counted by the watch method over the tree at each pin. The movement between the pins is two commits of executed-layer growth: twelve files added — the architecture, density, and multi-model harness modules, their three frozen contracts, and their recorded reports and run output — and seven files changed, among them the claims ledger, the specification, and the readme, beside harness and recorded output files. That growth is executed evidence at its own strength, counted nowhere in the proven column. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69.

## Watch delta — 2026-11-21, the seventieth hourly re-synthesis watch

The watch re-read this repo's live head at a71ef232225fee24479449e19e9980c1b964f209 in the full enumeration and read the whole tree at that head (52 files, not truncated) and at the last recorded head 8c4aa56af769ccba2b32e7a11c160cffc3f34227 (49 files). The proven set grew between the heads and lost nothing: 59 theorem declarations at the fresh head against 54 at the last recorded head, counted by the watch method over the tree at each pin, with no name lost and no sorry and no axiom declaration at either head. The growth is one new Lean file, the loop development, carrying the five new theorems — the admission, rejection, and scope soundness results and the two architecture coverage results — beside the four earlier files unchanged in their counts. The movement is two commits landing the self-improving, scope-solving Pareto loop: three files added (the loop harness module, the new Lean file, and the loop contract) and ten files changed, among them the claims ledger, the specification, the readme, the check script, and the recorded reports and run output. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69, with the placements at that pin and the fresh head's growth recorded here at delta strength.

## Watch delta — 2026-11-22, the ninety-fourth hourly re-synthesis watch

The watch re-read this repo's live head at 97829523062ccf53ea665acc8e4f7a1e0c4d4be5 in the full enumeration and read the whole tree at that head and at the last recorded head a71ef232225fee24479449e19e9980c1b964f209. The proven set grew between the heads and lost nothing: 84 theorem declarations at the fresh head against 59 at the last recorded head, counted by the watch method over the tree at each pin, with twenty-five names gained, none lost, and no sorry token and no axiom declaration at either head. The growth is two new Lean files: the fixed point development (nine declarations, fixed points by resolution) and the structure development (sixteen declarations, output structure), beside the five earlier files unchanged in their counts. The movement is three commits landing the fixed point ladder and its certification: twelve files added (the two Lean files, four harness modules, and six frozen contract files) and twelve files changed, among them the claims ledger, the specification, the readme, the check script, and the recorded reports and run output. The ladder certification figures in the commits are executed evidence at their own strength, counted nowhere in the proven column. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69, with the placements at that pin and the fresh head's growth recorded here at delta strength.

## Watch delta — 2026-11-22, the hundred-twelfth hourly re-synthesis watch

The watch re-read this repo's live head at b04f3bec0c0b216e9264544fad4914b315eb4ba5 in the full enumeration and counted the tree at that head and at the last recorded head 97829523062ccf53ea665acc8e4f7a1e0c4d4be5 by the watch method. The proven set grew between the heads and lost nothing: 95 theorem declarations at the fresh head against 84 at the last recorded head, with eleven names gained, none lost, and no sorry token and no axiom declaration in the new file. The growth is one new Lean file, the robust development, carrying the eleven new theorems — the pair and vocabulary characterizations, the minimum fold and least characterizations, the radius and interval box characterizations, the relative characterization and the uniform drift preservation result, trace equality on a reference prefix, the checked-or-fallback trace result, and the head projection of the last row — beside the main file changed to import it and every earlier Lean file unchanged in its count. The movement is six commits landing the robust replay work: the new Lean file and the main and check and lakefile changes, beside harness modules, robust replay tests, and three recorded output folders — the head projection, the relative replay, and the verified draft — which are executed evidence at their own strength, counted nowhere in the proven column. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69, with the placements at that pin and the fresh head's growth recorded here at delta strength.

## Watch delta — 2026-11-27, the two-hundred-tenth hourly re-synthesis watch

The watch re-read this repo's live head at eb43542a4bbd0e7e601bd15a0bb74ffef42d8d96 in the full enumeration and read the compare between the last recorded head b04f3bec0c0b216e9264544fad4914b315eb4ba5 and the fresh head, and read the whole tree at both heads (111 entries at the last recorded head and 178 at the fresh head, neither truncated). The proven set grew between the heads and lost nothing: 103 theorem declarations at the fresh head against 95 at the last recorded head, with eight names gained, none lost, and no sorry token and no axiom declaration at either head. The growth is one new Lean file, the portfolio development, carrying the eight new theorems — the portfolio dominance result and its all-candidates form, the ratchet monotonicity result, the first pass specification and witness forms, and the fresh candidate specification, ordering, and self forms — beside the check script and the lakefile changed to admit it and every earlier Lean file unchanged in its count. The movement is thirty-three commits landing the value and cross-hardware work: sixty-two files added and ten changed, among them harness modules, workflow files, contract and amendment records, and recorded run outputs — the recorded audit, value, and ladder figures in the commits are executed evidence at their own strength, counted nowhere in the proven column. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69, with the placements at that pin and the fresh head's growth recorded here at delta strength.

## Watch delta — 2026-11-28, the two-hundred-thirty-fourth hourly re-synthesis watch

The watch re-read this repo's live head at 095f5815105aed3eae0ba0ee3ebb121ac489de6b in the full enumeration and read the compare between the last recorded head eb43542a4bbd0e7e601bd15a0bb74ffef42d8d96 and the fresh head, and read the whole tree at both heads (178 entries at the last recorded head and 200 at the fresh head, neither truncated). The proven set grew between the heads and lost nothing: 110 theorem declarations at the fresh head against 103 at the last recorded head, with seven gained, none lost, and no sorry token and no axiom declaration in the new file. The growth is one new Lean file, the lazy development, carrying the seven new theorems — the lazy selection is the eager first-pass selection, its evaluation cost never exceeds the candidate count, the evaluated prefix alone decides the selection, the two first-pass append forms, and the two decided forms for a leading candidate whose margin exceeds the candidates still to come — beside the check script and the lakefile changed to admit it and every earlier Lean file unchanged in its count. The movement is eleven commits landing the lazy ratchet and its value work: twenty-one files added and seven changed, among them replay and value harness modules, workflow files, and recorded run outputs — the recorded value figures in the movement are executed evidence at their own strength, counted nowhere in the proven column. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69, with the placements at that pin and the fresh head's growth recorded here at delta strength.

## Watch delta — 2026-11-29, the two-hundred-sixty-eighth hourly re-synthesis watch

The watch re-read this repo's live head at 369d2285d2e8c1c9224d1aa46ff12d15777e4c9f in the full enumeration and read the whole tree at both heads (183 files at the last recorded head and 220 at the fresh head, neither truncated). Every Lean file is byte-identical between the heads, so the proven set is unchanged: 110 theorem declarations in twelve Lean files, the same name set at both heads, counted by the watch method over the tree at each head, none gained and none lost. The movement is three commits landing the replay work: thirty-seven files added, all in a new replay folder — the model file in parts, the replay step files in parts, and the join, manifest, and regeneration scripts beside a readme — with no file changed or removed. That growth is executed evidence at its own strength, counted nowhere in the proven column. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69, with the placements at that pin and the fresh head recorded here at delta strength.

## Watch delta — 2026-12-05, the three-hundred-ninety-third hourly re-synthesis watch

The watch re-read this repo's live head at c24551ddd0123777e9b57e5c09209834a57765eb in the full enumeration and read the compare between the last recorded head 369d2285d2e8c1c9224d1aa46ff12d15777e4c9f and the fresh head, and read the whole tree at both heads (238 entries at the last recorded head and 289 at the fresh head, neither truncated). The proven set grew between the heads and lost nothing: 119 theorem declarations at the fresh head against 110 at the last recorded head, counted by the watch method over the tree at each head, with no name lost and no admitted-proof token and no custom axiom declaration in the new or changed Lean files. The growth is two new Lean files: a certification development carrying five theorems — the certified override departs from the base rule only where its two checks agree, in the commit record's own terms — and a selection development carrying four theorems, beside the lake file changed to admit them. The movement is thirty-nine commits landing the value amendments work: fifty files added and fourteen changed, among them harness modules and their tests, workflow files, amendment contract records, and recorded run outputs — the recorded result figures in the commits, including the certified override result standing as not supported at its own strength, are executed evidence at their own strength, counted nowhere in the proven column. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69, with the placements at that pin and the fresh head's growth recorded here at delta strength.

## Watch delta — 2026-12-05, the four-hundred-fifth hourly re-synthesis watch

The watch re-read this repo's live head at 6cc08eb44b39116824559bd9d9eb68f36744e8af in the full enumeration and read the compare between the last recorded head c24551ddd0123777e9b57e5c09209834a57765eb and the fresh head, and read the whole tree at both heads (270 entries at the last recorded head and 350 at the fresh head, neither truncated). The proven set grew between the heads and lost nothing: 129 declarations at the fresh head against 119 at the last recorded head, counted by the watch method over the tree at each head, with ten distinct names gained, none lost, and no sorry token and no custom axiom declaration in the new or changed Lean files. The growth is one new Lean file, a budget development in the proof folder, carrying the ten new declarations; one further proof-bearing file changed, the lake build file, carrying no declarations at either head. The movement is eight commits of evaluation work — batched generation of four amendments on one graphics processor, evaluation hardening with exact replay and resumable chunks, and the completion of the reproducible mathematics evidence cohort, closed by a merge — ninety-two files in all, eighty added and twelve changed, with no file removed, the remaining additions and changes being evaluation, evidence, and record files beside the proof work. The recorded evaluation evidence in the tree at the fresh head is the repo's own record, read firsthand here and not re-run by this watch. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69, with a full re-census at the fresh head owed.

## Watch delta — 2026-12-05, the four-hundred-sixth hourly re-synthesis watch

The watch re-read this repo's live head at 15daea1fad687416ad9db96ad1fc5af155d2dc80 in the full enumeration and read the compare between the last recorded head 6cc08eb44b39116824559bd9d9eb68f36744e8af and the fresh head, and read the whole tree at both heads (350 entries at the last recorded head and 358 at the fresh head, neither truncated). Every proof-bearing file is byte-identical between the heads — the same blob for each of the fifteen files — so the proven set is unchanged: 129 declarations, the same name set at both heads, counted by the watch method over the tree at each head. The movement is two commits, the live incremental context and policy architecture landing with its tested reference and its merge: eleven files in all, eight added and three changed, with no file removed, the additions and changes being design, reference, validation, and harness files beside the proof work. The recorded validation evidence in the tree at the fresh head is the repo's own record, read firsthand here and not re-run by this watch. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69, with the placements at that pin.

## Watch delta — 2026-12-05, the four-hundred-seventh hourly re-synthesis watch

The watch re-read this repo's live head at 3ab53203ea88384f7694910b349ad298a598a052 in the full enumeration and read the compare between the last recorded head 15daea1fad687416ad9db96ad1fc5af155d2dc80 and the fresh head, and read the whole tree at both heads (358 entries at the last recorded head and 374 at the fresh head, neither truncated). The proven set grew between the heads and lost nothing: 135 declarations at the fresh head against 129 at the last recorded head, counted by the watch method over the tree at each head, with six distinct names gained, none lost, and no admitted-proof token and no custom axiom declaration in the new or changed Lean files. The growth is one new Lean file, an incremental development carrying six declarations — the trace checking, replay, repair, and result reuse results of the generalized live runtime; one further proof-bearing file changed, the lake file, carrying no declarations at either head, and the fourteen remaining proof-bearing files are byte-identical between the heads. The movement is three commits, two landings and a merge: twenty-four files in all, sixteen added and eight changed, with no file removed, the additions and changes being the generalized live context and coupled policy work with its tracked computation and durable replay, the unified exact validation and replay definition schemas, and their documents, harness, tests, and result records beside the proof work. The recorded validation evidence in the tree at the fresh head is the repo's own record, read firsthand here and not re-run by this watch. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69, with a full re-census at the fresh head owed.

## Watch delta — 2026-12-05, the four-hundred-ninth hourly re-synthesis watch

The watch re-read this repo's live head at efcc65d6b46aabd9245d76c0d2d79d3761362b9b in the full enumeration and read the compare between the last recorded head 3ab53203ea88384f7694910b349ad298a598a052 and the fresh head, and read the whole tree at both heads (374 entries at the last recorded head and 396 at the fresh head, neither truncated). The proven set grew between the heads and lost nothing: 143 declarations at the fresh head against 135 at the last recorded head, counted by the watch method over the tree at each head, with eight distinct names gained, none lost, and no admitted-proof token and no custom axiom declaration in the new or changed Lean files. The growth is one new Lean file, a change algebra development carrying eight declarations — the exact composition, filtering, product, replacement, and settlement results of the reactive change algebra, in the landing commits' own terms; one further proof-bearing file changed, the lake file, carrying no declarations at either head, and the fifteen remaining proof-bearing files are byte-identical between the heads. The movement is three commits, two landings and a merge: thirty-four files in all, twenty-two added and twelve changed, with no file removed, the remaining additions and changes being the reactive knowledge, contingent policy, and local execution work with its documents, harness, tests, and result records beside the proof work. The recorded validation evidence in the tree at the fresh head is the repo's own record, read firsthand here and not re-run by this watch. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69, with a full re-census at the fresh head owed.

## Watch delta — 2026-12-06, the four-hundred-twenty-third hourly re-synthesis watch

The watch re-read this repo's live head at fee54d6ecd4606dbb36334ac4569af6019cdfc3e in the full enumeration and read the compare between the last recorded head efcc65d6b46aabd9245d76c0d2d79d3761362b9b and the fresh head, and read the whole tree at both heads (396 files at the last recorded head and 420 at the fresh head, neither truncated). The proven set grew between the heads and lost nothing: 159 declarations at the fresh head against 143 at the last recorded head, counted by the watch method over the tree at each head, with sixteen distinct names gained, none lost, and no admitted-proof token and no custom axiom declaration in the new or changed Lean files. The growth is one new Lean file, a frontier development carrying sixteen declarations — the coverage combination, limit, reflexivity, scaling, transitivity, translation, union, upper bound, weighting, and worst case results, the score monotonicity result, and the observer preservation result for replacement, in the landing commits' own terms; one further proof-bearing file changed, the lake file, carrying no declarations at either head, and the sixteen remaining proof-bearing files are byte-identical between the heads. The movement is three commits, two landings and a merge: thirty-nine files in all, twenty-four added and fifteen changed, with no file removed, the remaining additions and changes being the compositional validation, context compiler, contingent frontier and mixture, generation binding, and journal storage work with its documents, harness, tests, and result records beside the proof work. The recorded validation evidence in the tree at the fresh head is the repo's own record, read firsthand here and not re-run by this watch. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69, with a full re-census at the fresh head owed.

## Watch delta — 2026-12-06, the four-hundred-twenty-fourth hourly re-synthesis watch

The watch re-read this repo's live head at 578aab0bb86667ef5bab2351d87747887dd9befb in the full enumeration and read the compare between the last recorded head fee54d6ecd4606dbb36334ac4569af6019cdfc3e and the fresh head, and read the whole tree at both heads (420 entries at the last recorded head and 733 at the fresh head, neither truncated). The proven set grew between the heads and lost nothing: 194 declarations at the fresh head against 159 at the last recorded head, counted by the watch method over the tree at each head, with thirty-three distinct names gained and none lost. The growth is one new Lean file, a Pareto policy development carrying thirty-five declarations — the checked frontier, lexicographic minimum, prefix safety, and checker rejection results of the audited frozen policy execution, in the landing commit's own terms; one further proof-bearing file changed, the lake file, carrying no declarations at either head, and the seventeen remaining proof-bearing files are byte-identical between the heads. The movement is two commits, one landing and a merge: three hundred files in all, two hundred eighty-four added and sixteen changed, with no file removed, the remaining additions and changes being the campaign, harness, contract, and recorded result files beside the proof work. The recorded campaign evidence in the tree at the fresh head is the repo's own record, read firsthand here and not re-run by this watch. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69, with a full re-census at the fresh head owed.

## Watch delta — 2026-12-06, the four-hundred-twenty-eighth hourly re-synthesis watch

The watch re-read this repo's live head at cb0391e1fff738cb417905259a98aa605e81da47 in the full enumeration and read the compare between the last recorded head 578aab0bb86667ef5bab2351d87747887dd9befb and the fresh head, and read the whole tree at both heads (neither truncated). The proven set grew between the heads and lost nothing: 231 declarations at the fresh head against 194 at the last recorded head, counted by the watch method over the tree at each head, with thirty-six distinct names gained, none lost, and no admitted-proof token and no custom axiom declaration in the new Lean file. The growth is one new Lean file, a search development carrying thirty-seven declarations — the enclosure and containment results, the checked cut and frontier exactness results, the checker rejection controls, and the gap and dominance results of the residual search landing, in the landing commits' own terms; the check script and the lake file changed beside it, carrying no declarations at either head, and every earlier Lean file is byte-identical between the heads. The movement is two commits: thirty-three files in all, twenty-one added and twelve changed, with no file removed, the remaining additions and changes being the residual search harness, its tests, its documents, and its recorded gate and qualification records beside the proof work. The recorded gate evidence in the tree at the fresh head is the repo's own record, read firsthand here and not re-run by this watch. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69, with a full re-census at the fresh head owed.

## Watch delta — 2026-12-06, the four-hundred-twenty-ninth hourly re-synthesis watch

The watch re-read this repo's live head at 571c8dfbf29ec0365904f95f4be86589bcb4edad in the full enumeration and read the compare between the last recorded head cb0391e1fff738cb417905259a98aa605e81da47 and the fresh head, and read the whole tree at both heads (754 entries at the last recorded head and 802 at the fresh head, neither truncated). The proven set grew between the heads and lost nothing: 246 declarations at the fresh head against 231 at the last recorded head, counted by the watch method over the tree at each head, with thirteen distinct names gained, none lost, and no admitted-proof token and no custom axiom declaration in the new or changed Lean files. The growth is one new Lean file, a factor policy development carrying fifteen declarations, beside the lake file changed, carrying no declarations at either head, and the nineteen remaining proof-bearing files byte-identical between the heads. The movement is four commits, three landings and a merge: sixty-five files in all, forty-eight added and seventeen changed, with no file removed, the remaining additions and changes being the live incremental documents, the joint decision and factor harness sources, and the recorded execution files beside the proof work — joint context-policy optimization and joint decisions with retained search and shared journal admission, in the landing commits' own terms. The recorded evidence in the tree at the fresh head is the repo's own record, read firsthand here and not re-run by this watch. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69, with a full re-census at the fresh head owed.

## Watch delta — 2026-12-06, the four-hundred-thirtieth hourly re-synthesis watch

The watch re-read this repo's live head at 63ad53fca233adcb7162e3cb43cff0b24855c024 in the full enumeration and read the compare between the last recorded head 571c8dfbf29ec0365904f95f4be86589bcb4edad and the fresh head, and read the whole tree at both heads (802 entries at the last recorded head and 827 at the fresh head, neither truncated). The proven set grew between the heads and lost nothing: 285 declarations at the fresh head against 246 at the last recorded head, counted by the watch method over the tree at each head, with thirty-five distinct names gained, none lost, and no admitted-proof token and no custom axiom declaration in the new or changed Lean files. The growth is one new Lean file, a factor plan development carrying thirty-nine declarations, beside the lake file changed, carrying no declarations at either head, and the twenty remaining proof-bearing files byte-identical between the heads. The movement is two commits, one landing and a merge: thirty files in all, twenty-five added and five changed, with no file removed, the remaining additions and changes being the structural specialization document, the residual factor harness sources and their tests, and the recorded gate logs, qualification records, and measurements beside the proof work — compiling residual programs into checked incremental factor decisions, in the landing commit's own terms. The recorded evidence in the tree at the fresh head is the repo's own record, read firsthand here and not re-run by this watch. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69, with a full re-census at the fresh head owed.

## Watch delta — 2026-12-07, the four-hundred-thirty-third hourly re-synthesis watch

The watch re-read this repo's live head at d2d815ddf426d6f0599dff587f6e3e367a1592a0 in the full enumeration and read the compare between the last recorded head 63ad53fca233adcb7162e3cb43cff0b24855c024 and the fresh head, and read the whole tree at both heads (827 entries at the last recorded head and 852 at the fresh head, neither truncated). Every proof-bearing file is byte-identical between the heads — the same blob for each of the twenty-two files — so the proven set is unchanged: 285 declarations with the same name set at both heads, counted by the watch method over the tree at each head, with no name gained and none lost. The movement is six commits, four landings and two merges: thirty-four files in all, twenty-five added and nine changed, with no file removed and none of them proof-bearing — the additions are the journaled inference harness sources and their tests, the native selection source set with its rebuild record, the end-to-end accounting and budget records, the integration validation record beside its checksums and gate record, and the task contract, and the changes are the check workflow, the readme, the two integration documents, and the residual factor harness sources and tests, the work being lazy constraint preservation during structural specialization and the compiled selection integration with journaled inference under a frozen empirical contract, in the landing commits' own terms. The recorded evidence in the tree at the fresh head is the repo's own record, read firsthand here and not re-run by this watch. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69, with a full re-census at the fresh head owed.

## Watch delta — 2026-12-07, the four-hundred-thirty-fourth hourly re-synthesis watch

The watch re-read this repo's live head at 6dd78132b71dd0107bd0476d263337219b092e2e in the full enumeration and read the compare between the last recorded head d2d815ddf426d6f0599dff587f6e3e367a1592a0 and the fresh head, and read the whole tree at both heads (852 entries at the last recorded head and 876 at the fresh head, neither truncated). Every proof-bearing file is byte-identical between the heads — the same blob for each of the twenty-two files — so the proven set is unchanged: 285 declarations with the same name set at both heads, counted by the watch method over the tree at each head, with no name gained and none lost. The movement is four commits, three landings and a merge: twenty-six files in all, twenty-four added and two changed, with no file removed and none of them proof-bearing — the additions are the executable work document, the executable program and work harness sources with their tests and provider, the recorded executable work results set, and the task contract, and the changes are the claims record and the readme, the work being the compilation of provider proposals into persistent independently checked executable answers, the integration of landed native Idol inference before executable work qualification, and source-bound executable work qualification with zero-budget workbooks clarified, in the landing commits' own terms. The recorded evidence in the tree at the fresh head is the repo's own record, read firsthand here and not re-run by this watch. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69, with a full re-census at the fresh head owed.

## Watch delta — 2026-12-07, the four-hundred-fortieth hourly re-synthesis watch

The watch re-read this repo's live head at 9fc9e56866123e4872e0763a9a9026566209721d in the full enumeration and read the compare between the last recorded head 6dd78132b71dd0107bd0476d263337219b092e2e and the fresh head, and read the whole tree at both heads (876 entries at the last recorded head and 934 at the fresh head, neither truncated). Every proof-bearing file is byte-identical between the heads — the same blob for each of the twenty-two Lean files — so the proven set is unchanged: 285 declarations with the same name set at both heads, counted by the watch method over the tree at each head, with no name gained and none lost. The movement is five commits, four landings and one merge: sixty-six files in all, fifty-eight added and eight changed, with no file removed and none of them proof-bearing — the additions are the harness sources and tests for evidence, publication, and tokenization checks beside the recorded empirical results set with its datasets, accounting and budget records, gate receipts, and smoke replay evidence, and the changes are the check workflow, the harness run, replay, and experiment sources with their tests and the recorded accounting and budget records, the work being the closure of the real smoke replay and the binding of independent journal, data, and scoring audits over the empirical harness results, in the landing commits' own terms. The recorded evidence in the tree at the fresh head is the repo's own record, read firsthand here and not re-run by this watch. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69, with a full re-census at the fresh head owed.

## Watch delta — 2026-12-07, the four-hundred-fiftieth hourly re-synthesis watch

The watch re-read this repo's live head at 7dac85f3b8463346d83557cd9988a2a66bd4540c in the full enumeration and read the compare between the last recorded head 9fc9e56866123e4872e0763a9a9026566209721d and the fresh head, and read the whole tree at both heads (934 files at the last recorded head and 984 at the fresh head, neither truncated). The proven set grew between the heads and lost nothing: 312 declarations at the fresh head against 285 at the last recorded head, counted by the watch method over the tree at each head, with twenty-seven distinct names gained and none lost. The growth is one new Lean file, the executable learning development, carrying all twenty-seven new declarations, beside one changed Lean file, the lake file, carrying no declarations at either head, and the remaining twenty-one proof-bearing files byte-identical between the heads. The movement is five commits, three landings and two merges: sixty-two files in all, fifty added and twelve changed, with no file removed, the remaining additions being the executable intelligence documents, the executable relations harness sources with their tests, and the recorded run evidence, and the remaining changes being harness, test, and record files, the work being checked relational program retention with source-cut obligations, program transport and compiler feedback qualification, and the publication of complete neural evidence with an isolated source-pinned replay, in the landing commits' own terms. The recorded evidence in the tree at the fresh head is the repo's own record, read firsthand here and not re-run by this watch. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69, with a full re-census at the fresh head owed.

## Watch delta — 2026-12-07, the four-hundred-fifty-first hourly re-synthesis watch

The watch re-read this repo's live head at d41b28050306fa1eca3f2fcc40325f4f13ab1073 in the full enumeration and read the compare between the last recorded head 7dac85f3b8463346d83557cd9988a2a66bd4540c and the fresh head, and read the whole tree at both heads (984 files at the last recorded head and 1,001 at the fresh head, neither truncated). Every proof-bearing file is byte-identical between the heads — the same blob for each of the twenty-three files — so the proven set is unchanged: 312 declarations at both heads with the same name set, counted by the watch method over the tree at each head, with no name gained and none lost. The movement is two commits, one landing and one merge: twenty files in all, seventeen added and three changed, with no file removed and none of them proof-bearing — the additions are the journal payload harness sources with their tests and the recorded cost diagnosis, offline profile, and payload spike evidence, and the changes are the readme, the executable intelligence next document, and the executable relations record, the work being the measurement of retained evidence costs and exact offline journal compaction, in the landing commit's own terms. The recorded evidence in the tree at the fresh head is the repo's own record, read firsthand here and not re-run by this watch. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69, with a full re-census at the fresh head owed.

## Watch delta — 2026-12-07, the four-hundred-fifty-second hourly re-synthesis watch

The watch re-read this repo's live head at 7e088a47b2eb1b2f7a99784c33b7dc5a3966bd17 in the full enumeration and read the compare between the last recorded head d41b28050306fa1eca3f2fcc40325f4f13ab1073 and the fresh head, and read the whole tree at both heads (1,085 entries at the last recorded head and 1,092 at the fresh head, neither truncated). Every proof-bearing file is byte-identical between the heads — the same blob for each of the twenty-three files — so the proven set is unchanged: 312 declarations at both heads with the same name set, counted by the watch method over the tree at each head, with no name gained and none lost. The movement is four commits, two landings and two merges: fifteen files in all, seven added and eight changed, with no file removed and none of them proof-bearing — the work being recoverable evidence preserved before bounded bulk transport with a failed evaluation status closed, and an opt-in typed declarative relational source compiled into the existing checked graph, in the landing commits' own terms, beside the recorded evaluation recovery evidence the second landing carries. The recorded evidence in the tree at the fresh head is the repo's own record, read firsthand here and not re-run by this watch. The census pin stands at 6151727a7ec67d15fdbb0fbfa48c2f305057aa69, with a full re-census at the fresh head owed.
