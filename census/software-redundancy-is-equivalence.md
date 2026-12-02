# Census — software-redundancy-is-equivalence

## Pin and identity

- Census pin and live head (read in the thirty-eighth
  enumeration, 2026-11-19):
  37514fb760ae8457bd4b75514b2dbcc4fbdccfef
- First census pin: 14992281af87ae924f6832cdb8de7ecacc5d9a92
  (the thirty-sixth enumeration), at which the repo was a
  specification and a proof skeleton. This census replaces
  that census in full: the head moved by five commits, and
  every file below was read in full at both pins by this
  watch.
- Visibility: public. Default branch: main.
- Description (the repo's own): redundant compute,
  re-founded on the canonical hypergraph: redundancy as
  equivalence of terms at symbolic resolution.
- Toolchain: Lean 4.19.0, pinned in the proof folder's
  toolchain file. No Mathlib. The tree is twenty-two
  files: the specification, a definitions record, and a
  readme at the root, unchanged at both pins; a proof
  folder of nine Lean files with a check script and a
  recorded gate log; and three new parts beside them —
  a resolution algorithm specification, a case register,
  and a built registry folder.
- Determination: proof-bearing by content, as at its
  first census. Its proven content at this pin is the
  full development below, stated at exactly the strength
  its files state.

## Thesis, in plain English

The redundant compute program, re-founded on the
canonical model. There is one hypergraph: the total
equivalence graph of equivalent terms, whose edges are
sets of equivalent symbolic expressions at the minimum
resolution, the symbol being the finest grain. Resolved
information is appended only, so drift is excluded by
construction. Redundancy, on this model, is a property
of equivalence classes: a term is redundant when its
edge holds at least one other term distinct from it by
spelling, and the excess of a graph is its count of
collected terms minus its count of edges. Colorings,
qualifications, and every proof of the program are
constructed from this one graph and from nothing else.
At the first pin this model stood as a specification at
settled intent with its claims proposed and a skeleton
proof tree. At this pin the rebuild has landed: the
model is implemented in Lean and every claim of the
specification's claims section is proved in the tree,
at the states recorded below.

## What landed between the pins

Five commits: the algorithm specification and its case
register seeded; the theory rebuilt on the canonical
model; the two branches merged; and the registry built
on the model with its second epoch solved. Fifteen
files changed: thirteen added and two modified — the
core proof file, rewritten and grown, and the recorded
gate log. The specification, the definitions record,
and the readme are byte-identical at both pins: the
claims proved are the claims the first census carried
as proposed, word for word the same specification.

## Theorem census — 217 declarations in eight Lean files

Counted by the watch method in this census: every
theorem or lemma declaration in every Lean file at the
pin, comments excluded, one method at both pins. At the
first pin the same method counts one declaration, the
seed fact. At this pin: the core file 35, the growth
operations file 72, the claims file 63, the registry
file 39, the derived views file 3, and the controls
file 5 — 217 in total, every name distinct. The audit
file and the premises file carry no theorems: the first
holds the printed axiom audit, the second the two
premise definitions. No admitted-proof token, no axiom
declaration, and no native-decision token stands in any
Lean file, by this census's own scan of every file.

The development, by part:

- The core file implements the specification's model
  sections: symbols and terms with decidable spelling
  equality; the three scopes and their nesting; the one
  lattice of states; the one hypergraph with its
  validity predicate; equivalence of terms; resolution
  levels; the finite resolved upper bound — a state of
  the lattice, the least saturated state above a level's
  state, and finite; the view; and redundancy as excess,
  with the counting facts the claims rest on (excess as
  the sum over edges of size minus one, and the witness
  fact that a graph of excess at least one holds two
  distinct terms standing together).
- The operations file implements append-only growth:
  the four operations (enter a term, join two terms,
  record a level, paint a color) and nothing else builds
  a graph. Each operation appends its entry to the log,
  preserves validity, and grows the graph under the
  growth relation; the file proves the operations'
  edge, excess, and collection readings, the reach and
  chain facts of the growth relation, and the run form
  over a list of operations.
- The claims file proves the specification's claims,
  each under the single-word name the specification
  assigns it, as the claims section below records.
- The registry file implements the registry of the
  specification's registry section: configurations taken
  up to configuration equivalence, the five fixed content
  measures, the deterministic score as a weighted sum
  over those measures, the append-only registry with
  exactly one entry per witnessed class, epoch appends
  as the only reweighting, and the registry invariant
  with its preservation under any list of witnessings.
- The views file carries the one derived layer the
  specification obliges: derived steps and derivability
  over them — derivability monotone in the collected
  terms, monotone in the recorded steps, and the
  elimination fact that adjoining an already derivable
  term changes the derivable reading not at all.
- The controls file carries the five standing controls,
  each now a proved statement over concrete data, as
  the controls section below records.
- The premises file states the two inherited premise
  labels as explicit premise definitions, each with its
  falsification route, as the premises section below
  records.

## The claims — all eight proven at this pin

The specification's claims section listed eight claims
as proposed semantics at the first pin. Each is proved
in the tree at this pin, from the model's definitions,
under the family gate:

- Monotonicity under expansion: every equivalent pair
  stays equivalent under growth; witnessed redundancy
  persists; and excess never decreases — the counting
  heart proved first (when every old edge is covered
  jointly by one new edge, the summed excess cannot
  grow), then the claim in its operation, run, and
  witness forms.
- Compounding: for two appends to a common graph, in
  either order — the excess after both is at least the
  excess after each alone, and is exactly the common
  graph's excess plus the count of effective joins in
  the two appends together, a join effective only in
  the combined appends counted exactly once. No additive
  claim over shared content is stated, as the
  specification directs. The proof builds a twin
  relation between the two orders and carries it through
  every operation.
- Appearance: a cross join between the two appends
  raises the excess at least one above the common
  graph's; and the control direction — under the
  separateness premise stated in the development (no
  cross join and no shared term joining the appends),
  the combined excess is exactly the sum of the two
  appends' separate deltas.
- Coloring: color union is commutative, associative,
  and idempotent up to membership; painting keeps every
  existing color; and the two-filter rule as a theorem
  about the derived mark — the intended mark is present
  exactly where both an observation entry and an intent
  entry for that qualification are present, with the
  painting discipline carried as the stated premise of
  the development's filter definitions.
- Bounds: the bound of a level is a state of the one
  lattice, the least saturated state above the level's
  state, and finite; under growth the bound as a reading
  only grows, while the recorded bound in the log never
  changes — the two halves proved of the two different
  objects, the reading and the record, kept apart by
  name as the specification directs.
- Reconciliation: appending two levels in either order
  yields final graphs whose standing-together reading
  agrees, whose edge content matches edge for edge in
  both directions with the same terms and the same
  colors, which both grow from the starting graph, and
  whose logs hold both record entries, each with the
  bound as taken at its own append moment.
- Scope: a growing run keeps every collected term
  collected with the same spelling, and every old edge
  grows — some later edge holds all its terms and all
  its colors; the scope nesting itself (the trivial
  scope inside the first scope, the full scope at the
  top) stands in the core file.
- Registry: uniqueness and provenance exact — after any
  witnessings from the founding registry, every
  witnessed configuration class has exactly one entry,
  every entry's provenance is exactly the witnessings
  of its class in append order, and every entry's
  configuration was witnessed; determinism — the color
  a noting records is the epoch and the score of the
  witnessed configuration under that epoch's scheme, a
  function of content alone, the same for equivalent
  configurations; and the epoch clauses — an epoch
  append appends exactly one epoch, earlier schemes are
  untouched, and colors recorded under earlier epochs
  stand as the entry's color list only grows.

## Controls — the five standing controls, proved

Each control is a proved statement over concrete data
in the controls file, and each is printed in the gate
log's audit:

- Zero: a valid graph with excess zero and at least one
  edge exists — two singleton edges. It refutes the
  universal redundancy claim, which is stated nowhere.
- Split: growth from a witnessed redundant concrete
  graph is witnessed redundant. It refutes the claim
  that redundancy can be split away by growth.
- Free: two appends with no cross join and no shared
  term produce no appearance, on a concrete instance.
- Order: two spellings differing only in argument order
  stand in distinct edges in a concrete graph until an
  equivalence entry joins them. It refutes silent
  identification of spellings.
- Filter: on a concrete graph, an edge painted observed
  only carries no intended mark, and an edge painted
  wanted only carries none either.

## Premises — the two inherited labels, stated

The premises file states both inherited labels as
explicit premise definitions in Lean form: witness
honesty (for a subject-supplied verification predicate,
every join entry of a graph's log carries a witness the
predicate verifies) and reading fidelity (for a
subject-supplied reading, every external fact a subject
names holds of its reading among the term facts named).
Each carries its falsification route in its own text.
The file states, and the development's structure
carries, that no theorem depends on either: they bind
where the model is applied, not what its theorems say.
State: premises, named and carried — never counted
proven.

## A flagged name loss — the seed fact

Defect-rule record, flagged rather than absorbed: the
name comparison between the pins, one mechanical method
at both, finds one lost name — the seed fact, the single
declaration of the first pin (two propositions joined by
a two way implication are equal, on propositional
extensionality only). The rewritten core file does not
restate it. Its disposition, on the record of the first
census: the seed was a fact of the logic, not of the
model, standing only so the family gate had a compiled
development with a printed audit to check, and the file
that carried it now carries the model itself, whose
audit prints thirty-eight theorems. The proven set as a
whole grew from one declaration to 217, and no theorem
of the program was lost — the lost name is the skeleton
placeholder the rebuild replaced. The loss is flagged
here and in the run record, not silently absorbed.

## The three new parts beside the proof

- The resolution algorithm specification: a specification
  document at settled intent about the algorithm's shape,
  by its own status line not implemented and not verified
  — no code and no proof in its lane implements it, and
  its claims stand as proposed semantics at the states its
  own claim lines give (theorem to be, premise, or open
  gap, the gaps named with owners). This census carries it
  at exactly that strength: a specification, not a result.
- The case register: the algorithm specification's case
  accounting, append-only by its own rules — eighty-three
  seed cases generated by crossing its named dimensions,
  each entered as accounted (a named rule and claim cover
  it, the claim at its own proposed state) or as a named
  gap. No case in the register is verified behavior, by
  the register's own state rule.
- The built registry: measured behavior at its named
  pins, by its own readme — fifteen entries, one per
  unique witnessed configuration, over 321 witnessed
  terms from the library extract at its named pin, every
  configuration at symbolic grain, excess and colored
  edges zero in every configuration (no record in the set
  witnesses an equivalence between distinct terms, stated
  there as a finding about the set). Two epochs stand:
  the founding unit scheme, and a solved second scheme
  found by exhaustive enumeration of one hundred thousand
  schemes by the registry's builder — executed evidence,
  at exactly the strength its record states: the best
  scheme over the searched set, no bound over schemes
  outside it claimed. The excess and colored weights are
  unidentifiable on this set, a gap its record owns. The
  builder is a foreign scaffolding program beside the
  data, named as such in its record.

## The predecessor, dispositioned

Unchanged from the first census: the repo's readme —
byte-identical at both pins — dispositions its
predecessor, the expands repo at its pin 1ea28648, as
founded on a list counting construction whose theorems
are not a foundation here; that predecessor's census and
ledger rows stand at their pins as the record of what it
proved about its construction. The disposition is carried
as the repo's own recorded ruling, relayed from its
readme until a firsthand check of the program record
replaces it.

## Gate state

The recorded gate log stands in the proof folder at the
pin: Lean 4.19.0; thirty-eight axiom prints — the audit
file's thirty-three named theorems and the five
controls — of which four depend on no axioms, two on
propositional extensionality only, and the rest on
subsets of the standard three; and the axiom subset
check passing, the allowed set being exactly those
three. The check script stands in the tree in its
widened form: it scans every Lean file for the banned
escape tokens, compiles every file with warnings as
errors, and fails on any printed axiom outside the
allowed set. Gate state: green at the census pin by the
repo's recorded log. This census ran no build of its own.

## Watch delta — 2026-11-20, the forty-sixth hourly re-synthesis watch

The watch re-read the live head at 37794d7492c1d2c0b01546e4762b3059007e68a3 in the full enumeration and read the whole tree at that head (28 files, not truncated). Every Lean file in the tree is byte-identical between the census pin 37514fb760ae8457bd4b75514b2dbcc4fbdccfef and the fresh head — the same blob for each of the nine files, carrying the same 217 declarations with the same name set, counted by the watch method over the tree at each pin. The movement between the heads, in two commits, is registry and approach space work only: six files added — a witnessed join record and the approach space with its build script, entries, epochs, and readme — and four files changed, the repo readme and the registry's entries, epochs, and readme, none of them Lean. The first witnessed join stands entered in the registry and the third epoch solved there, and the approach space stands founded by its semantic axes, all as registry and document content at their own states, counted nowhere in the proven column. The proven set this annex records is unchanged at the fresh head, at the strength and with the gate state the census above records: proven at the census pin on its recorded log.

## Watch delta — 2026-11-24, the hundred-forty-seventh hourly re-synthesis watch

The watch re-read this repo's live head at ee3bb8497cfe4773e05eac1d828586621356c471 in the full enumeration and re-censused it at theorem level in full at that head. The movement from the last recorded head 37794d7492c1d2c0b01546e4762b3059007e68a3 is one commit, the resolution algorithm landing, and five files changed with none removed and no line deleted: one Lean file added, the resolution file, at 3,450 lines; the algorithm specification and the case register each gaining a dated landing record; the audit file gaining its import of the new file and eighteen axiom print lines; and the recorded gate log gaining the eighteen matching print results.

Every other Lean file is byte-identical between the heads — the core, operations, claims, registry, views, controls, and premises files, and the build files — so no prior declaration was lost or altered. The declaration count, by the watch method at both heads, rises from 217 in eight Lean files to 292 in nine: the new file carries 75 declarations, the run decomposition and spend accounting facts of the resolution procedure and one proved theorem for each of the fourteen claims below. One bare spelling in the new file repeats a core auxiliary name, but it stands at the root while the core name stands in its auxiliary namespace, so the qualified names are distinct and no name is lost; the proven set grew and did not shrink, and no regression is flagged.

What the landing proves, at the strength its own record states: the fourteen theorem-to-be claims of the algorithm specification (claims one to thirteen and claim fifteen) stand proved in the tree, one theorem per claim, with three companion theorems carrying the intake clauses of claim six, the algebra part of claim ten, and the step form of claim twelve, and a resumption engine theorem carrying claim fifteen. By the specification's own rule the claims are implemented behavior at this landing and become verified behavior when the family gate checks the tree at the landed pin; the recorded gate log at this head is that check — fifty-six axiom prints in all, the eighteen new prints among them, every printed axiom inside the allowed set of the standard three, and the axiom subset check passing. Gate state: green at the fresh head by the repo's recorded log. This watch ran no build of its own. No admitted-proof token, no axiom declaration, and no native-decision token stands in any Lean file at the fresh head, by this watch's own scan.

What stands below proven, carried at its own state: claim fourteen and the specification's premises one to three stand as premises, unchanged. Of the eight gaps the specification carried: gaps one and five are closed by the implementation and by construction; the behavior part of gap eight is closed, while whether such a run counts as a projection of the target stays open with its owner; gaps two, three, four, six, and seven stand as premises or under their interim rules with owners unchanged. Five further gaps are newly registered in the landing record, each with its interim rule and the coordinator as owner: per-rule fuel and backoff, bidirectional scoring, instantiation depth, beam and bridge steps, and provenance. The case register's eighty-three seed cases each gained a dated line at this landing: seventy-nine decided by the implementation under the proved claims, and four carrying the standing premise states of gaps two, three, four, and seven. The two premises of the premises file, the five standing controls, and the eight claims of the main specification stand unchanged, their files byte-identical. Its census pin moves to ee3bb849 in this pass.

## Watch delta — 2026-11-24, the hundred-fifty-third hourly re-synthesis watch

The watch re-read this repo's live head at 26334ba4d7350fb148a52b2b9eb7048c74a6aadc in the full enumeration and re-censused it at theorem level in full at that head. The movement from the last recorded head ee3bb8497cfe4773e05eac1d828586621356c471 is one commit, the scheduler landing, and four files changed with none removed: one Lean file added, the scheduler file, at six hundred eighty-one lines; the audit file gaining its import of the new file and twenty-three axiom print lines; the recorded gate log gaining the twenty-three matching print results; and the algorithm record gaining a dated scheduler addendum of seventy lines.

Every other Lean file is byte-identical between the heads — the core, operations, claims, registry, views, controls, premises, and resolution files — so no prior declaration was lost or altered. The declaration count, by the watch method at both heads, rises from 292 in nine Lean files to 315 in ten: the new file carries twenty-three declarations, all in its scheduler namespace. No admitted-proof token, no axiom declaration, and no native-decision token stands in any Lean file at the fresh head, by this watch's own scan. The proven set grew and did not shrink, and no regression is flagged.

What the landing proves, at the strength its own record states: the five gaps the algorithm record carried as gaps nine to thirteen stand implemented in the proof tree. Per-rule fuel and backoff: a fire at zero allowance is refused, a merge clears the unmerged count and restores the base allowance, an unmerged fire refreshes the allowance to the base divided by two to the count, and the bound is proved — the refreshed allowance times two to the count does not exceed the base. Bidirectional scoring: a candidate score is the forward distance reduction plus the backward distance reduction, and selection is proved to return a candidate of maximal score from the pool. Instantiation depth: the bounded pass is proved to return no candidate past the cap. Beam and bridge steps: every bridge candidate survives the rank beam whatever its rank, proved, and every other survivor stands within the width by rank. Provenance: the arena is flat and dense under first-parent-wins minimum depth, a non-shallower re-derivation is refused, proved, and at epoch close the credit deltas flush into the global rule table, which the record states is the only provenance state that persists; the supplied reference control scenario stands proved by kernel computation at its exact values in the tree. The arithmetic is exact rational arithmetic carried in the file itself, and the reference rounding is not reproduced, as its own addendum states.

By the record's own rule the five gaps stand at implemented behavior at this landing and at verified behavior when the family gate checks the tree at the landed pin; the recorded gate log at this head is that check — the twenty-three new prints among its prints, every printed axiom inside the allowed set of the standard three, and the axiom subset check passing. Gate state: green at the fresh head by the repo's recorded log. This watch ran no build of its own. What stands below proven, carried at its own state: the run loop still applies operations under its proved claims, and wiring the run candidate pool through the bounded scheduler pass is the follow-on step the addendum names, not part of this landing. The two premises of the premises file, the five standing controls, and the eight claims of the main specification stand unchanged, their files byte-identical. Its census pin moves to 26334ba4 in this pass.

## Watch delta — 2026-11-24, the hundred-fifty-eighth hourly re-synthesis watch

The watch re-read this repo's live head at de7adecce8f6f2d8ac857773472928b010eec93f in the full enumeration and re-censused it at theorem level in full at that head. The movement from the last recorded head 26334ba4d7350fb148a52b2b9eb7048c74a6aadc is one commit, the wiring landing, and four files changed with none removed and no line deleted: one Lean file added, the wiring file, at seven hundred seventy-one lines; the audit file gaining its import of the new file and fifteen axiom print lines; the recorded gate log gaining the fifteen matching print results; and the algorithm record gaining a dated wiring addendum as its section twenty-three.

Every other Lean file is byte-identical between the heads — the core, operations, claims, registry, views, controls, premises, resolution, and scheduler files — so no prior declaration was lost or altered. The declaration count, by the watch method at both heads (distinct names; one name stands twice in the tree at both heads), rises from 315 in ten Lean files to 330 in eleven: the new file carries fifteen declarations, all in its wiring namespace. No admitted-proof token, no axiom declaration, and no native-decision token stands in any Lean file at the fresh head, by this watch's own scan. The proven set grew and did not shrink, and no regression is flagged.

What the landing proves, at the strength its own record states: the follow-on step the scheduler addendum named — wiring the run candidate pool through the bounded scheduler pass — stands implemented in the proof tree. Every resolver candidate is projected to a scheduler candidate from the resolver's own values, read at the pass's starting graph: its rule is its kind's position in the visiting order; its cone field is relevance at that graph against the run's candidate list; its depth is the deepest nesting of its terms, counted from the terms themselves; its gain is the visiting key packed as one number and negated, with pool-derived radices, so the beam's rank over gains is the rank by the run's own visiting order; and its bridge flag marks a candidate presenting a term not yet collected that another pool candidate also acts on. The wired pool is the pool's survivors of the bounded pass, in the pool's own order, and it is proved that everything in it is a pool member, in the cone, within the depth cap, and of a rule with fuel, and that a bridge candidate passing the three gates is in it whatever its rank. The wired pass and sweeps are the run's own pass and sweeps over the wired pool, with the scheduler plan threaded through, and every verdict of them is proved to be the visit of a pool candidate that passed every gate at its pass's starting graph. Each resolved visit is reported back through the scheduler's step function, counting as a merge exactly when the candidate's terms all stood collected at the pass's starting graph; a reported merge is proved to restore the base allowance and clear the stall, and a reported unmerged fire to refresh the allowance under the exponential backoff. The wired run is proved to decompose into one gated trace whose fold is the output graph, and the first claim holds for it — validity and growth of the output on a valid input. No proved theorem of the run or the scheduler is restated or weakened; the wiring's claims are proved from theirs.

By the record's own rule the wiring stands at implemented behavior at this landing and at verified behavior when the family gate checks the tree at the landed pin; the recorded gate log at this head is that check — eighty-eight axiom prints in all, the fifteen new prints among them, every printed axiom inside the allowed set of the standard three, and the axiom subset check passing. Gate state: green at the fresh head by the repo's recorded log. This watch ran no build of its own. What stands below proven, carried at its own state: the two premises of the premises file, the five standing controls, and the eight claims of the main specification stand unchanged, their files byte-identical, and the unwired run stands unchanged beside the wired run — a caller chooses the wired run by supplying a plan, a depth cap, and a beam width. Its census pin moves to de7adecc in this pass.

## Watch delta — 2026-11-29, the two-hundred-sixty-sixth hourly re-synthesis watch

The watch re-read this repo's live head at a4529276c2a4dd3d331448016a1cffce6ac72791 in the full enumeration and read the compare between the last recorded head de7adecce8f6f2d8ac857773472928b010eec93f and the fresh head, and read the whole tree at both heads (thirty-one entries at the last recorded head, thirty-two at the fresh head, neither truncated). The movement is one commit, a registry landing: one file added, the registry terms file, and one file changed, the registry readme. No Lean file changed among them, and every Lean file is byte-identical between the heads — the same blob for each of the twelve Lean files at both heads — so the proven set is unchanged: the same three hundred thirty declarations in eleven Lean files, counted by the watch method over the tree at each pin, with the same name set at both. The two premises of the premises file, the five standing controls, and the eight claims of the main specification stand unchanged, their files byte-identical, and the gate state stands as the wiring delta records at the census pin — green by the repo's recorded log, eighty-eight axiom prints, every printed axiom inside the allowed set of the standard three; the registry landing carries no new gate log, and this watch ran no build of its own. The census pin stands at de7adecc in this pass.

## Watch delta — 2026-11-30, the two-hundred-seventy-third hourly re-synthesis watch

The watch re-read this repo's live head at 5aed8f0c2c301986aa176dbe906f985073323882 in the full enumeration and read the compare between the last recorded head a4529276c2a4dd3d331448016a1cffce6ac72791 and the fresh head, and read the whole tree at both heads (thirty-five entries at the last recorded head, thirty-eight at the fresh head, neither truncated). The movement is two commits of registry and space work: three files added — a registry check script, and a paint record with its paint script — and six files changed, the registry entries, epochs, and readme, and the space build script, entries, and readme. No Lean file changed among them, and every Lean file is byte-identical between the heads — the same blob for each of the twelve Lean files at both heads — so the proven set is unchanged: the same three hundred thirty declarations, counted by the watch method at the census, with the same name set at both heads. The two premises of the premises file, the five standing controls, and the eight claims of the main specification stand unchanged, their files byte-identical, and the gate state stands as the wiring delta records at the census pin — green by the repo's recorded log, eighty-eight axiom prints, every printed axiom inside the allowed set of the standard three; this movement carries no new gate log, and this watch ran no build of its own. The census pin stands at de7adecc in this pass.

## Watch delta — 2026-12-01, the three-hundred-eighteenth hourly re-synthesis watch

The watch re-read this repo's live head at 881aa57f331063dd346f0ca90e7088e9a2f821ac in the full enumeration and read the compare between the last recorded head 5aed8f0c2c301986aa176dbe906f985073323882 and the fresh head, and read the whole tree at both heads (thirty-eight entries at the last recorded head, thirty-nine at the fresh head, neither truncated). The movement is three commits of approach space work: one file added, the space manifests file, and two files changed, the space entries file and the space readme. No Lean file changed among them, and every Lean file is byte-identical between the heads — the same blob for each of the twelve Lean files at both heads — so the proven set is unchanged: the same three hundred thirty declarations (three hundred twenty-nine distinct names, one name standing twice in the tree at both heads), counted by the watch method over the tree at each head, with the same name set at both, and no admitted-proof token and no custom axiom declaration in any file at either head. What the movement adds, at the strength its own record states: per approach setup manifests for the approach space register, and setup readings measured from those manifests — the space readme's appended count records eighteen new entry versions, each carrying one new measured reading on the setup axis, and counts over the latest versions of twenty-eight axes, eighteen entries in fifty-four versions, five hundred four readings of which one hundred one measured, five proposed, and three hundred ninety-eight unmeasured, with twelve of the twenty-eight axes carrying at least one measured reading; the third commit restores the register entries file with the setup append, its own message stating the previous commit dropped it on an upload size limit. Those counts are the repo's own recorded counts, read firsthand here and not re-run by this watch, and they are counted nowhere in the proven column. The two premises of the premises file, the five standing controls, and the eight claims of the main specification stand unchanged, their files byte-identical, and the gate state stands as the wiring delta records at the census pin — green by the repo's recorded log, eighty-eight axiom prints, every printed axiom inside the allowed set of the standard three; this movement carries no new gate log, and this watch ran no build of its own. The census pin stands at de7adecc in this pass.
