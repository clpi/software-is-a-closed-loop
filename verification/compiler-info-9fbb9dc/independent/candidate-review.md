# Independent review at the frozen policy candidate

**PASS at `4d36367d545a0c4d96ffe12e11f84bd0a16a9f97`.**

Tree: `fc6285500a2a2bce37edbf1ba06f5787c00b475b`.
Parent: `fcf0ca2d6deb8cd0cc10cdac154c07a2b1e2775e`.
Reviewer: `/root/final_independent_review`, a nonauthor of the production code, controls, gate, census, and family adoption.

## Executed checks

All three checks ran sequentially in a fresh `git clone --no-local --no-checkout`, detached at the exact candidate. The separate Lean 4.19.0 installation has binary SHA-256 `92c3d35b5bfaa5e0fea413a775d504cf46cd95e1345df61c2274f76779e7e023`. This is an independent execution using the same pinned Lean release, not an assertion of a second kernel implementation.

| Check | Observed result |
|---|---|
| Unchanged `sh check.sh` | Exit 0, **1393.0928903829918 seconds**. `PASS: 71 Lean files; 1876 theorem constants; 3522 safe constants audited; 145 controls rejected`. The receipt records 926 explicit theorem/lemma declarations, zero custom axioms, zero source escapes, and warnings as errors. Standard allowed axioms are `propext`, `Classical.choice`, and `Quot.sound`. |
| Frozen census | Exit 0, **59.85248842800502 seconds**. All **926** displayed one-line signatures have the same structural Lean syntax tree as their original source signatures. All 71 source files and fingerprints match; zero lemmas and unread files. Only source-position metadata and optional `let`-separator semicolon nodes are ignored by the comparison. |
| Cold public wrapper | Exit 0, **267.6066171549901 seconds**. The unchanged `tools/repair.py` rebuilt all 37 public dependencies with warnings as errors and executed four pinned solve/verify fixtures. Output and literal instruction/policy identities match independent expectations; stderr is empty. |

The checkout was clean before and after the gate and syntax check and remained clean after public execution. Every one of the 136 gate input hashes equals both the candidate's Git blob and the fresh checkout bytes. The author's independently recorded 136 input hashes are exactly the same. The census SHA-256 is `18d078723ba7e1e2536da8967c868b22565c040a691e321544a13fe9adfa17f5`.

The required existing runtime suites all ran again. The new policy suite made 170 public invocations covering 3,734 positive requests, rejected 27 invalid requests, exercised 111 malformed-response controls, and checked 19 persisted certificate roundtrips, 19 external certificates, and nine bound fixtures. All six policy mismatch counters are zero; repeated output is byte-exact. The runtime evidence remains finite execution evidence rather than a universal performance claim.

The cold cases independently establish the expected observed behavior: aliased observations require a common action and give robust value 7; revealing observations permit a value-0 contingent policy; a valid redundant external certificate retains the exact supplied evidence and the same value-7 frontier; adversarial vectors `(10,0)` and `(0,10)` give the coordinatewise guarantee `(10,10)` without a single play jointly attaining it.

## Independent attacks and source binding

The prior independent semantic review covered hidden-state and hidden-cost leakage, duplicate observation labels, action timing and common availability, dead branches and empty-model vacuity, perfect recall after reconvergence, worst-coordinate correlation, local Pareto pruning, external certificate completeness, exact witness identity, receipt forgery, and same-state envelope preservation.

One concrete runtime validator defect was reproduced: a returned equally scoring policy could replace a legal witness actually selected by the external certificate. The author fixed validation to require the exact canonical normalization of that selected cover and added a standing malformed-response control. Independent before/after and final-schema receipts preserve the failure and successful rejection. Additional independent experiments compared physical-trace controller enumeration on 1,564 cases and fixed-controller envelope behavior on 1,024 models/11,392 assignments; no discrepancy remained. Independent receipt attacks rejected all 31 standing and 180 extra mutations.

All 16 reviewed implementation, oracle, gate, and workflow fingerprints were reconciled to the candidate. Fifteen are byte-identical; the CLI has only the separately reviewed doc-comment word change required by the conservative source scanner. No production edit was authored by this reviewer.

## Scope of the acceptance

The robust theorem compares every deterministic function of complete visible action/observation history under the independently stated finite-model execution semantics. Hidden worlds and accumulated charges are not controller arguments. A robust guarantee is a componentwise maximum; different coordinates may be maximized by different plays. The result specifies the exact attainable Pareto score set, with certified representative witnesses.

The external checker derives global legality and coverage from actual recursive local checks. It does not rely on a supplied global-optimality field or compare the certificate against the optimizer. Actual policy JSON AST outputs and action/observation instructions are bound to the literal accepted model and certificate. General byte parsing, printing, process IO, native-code correctness, and completeness of a production compiler model remain outside the universal proof.

Same-state upper envelopes preserve every fixed full-history controller's feasibility and exact worst guarantee under the stated state-based transition/cost model. They preserve physical support even with zero objectives. They do not preserve raw terminal lists, guarantee a joint maximizing physical play, or establish recursive compression by the public JSON compiler. Those boundaries are accurately stated in the complete census.

No remaining semantic defect was found in the reviewed scope. This record authorizes no claim about an unreviewed tree or an unspecified future.

## Landing reconciliation still required

The executed pin is the candidate above. After landing, independently read the actual default/merge SHA and tree, verify the expected parent relationship, and compare the merge's 136 gate inputs, 71 Lean source hashes, full census bytes, and reviewed fingerprints with this candidate. Record that as merge identity/input reconciliation; do not relabel this gate as an execution at the merge commit. The actual merge-pin hosted gate is separate evidence. The six-file family adoption must use the actual landed pin and final receipts while preserving unrelated repository entries and dated history.

`packet.json` indexes the complete raw receipts and outputs. `gate-log-manifest.json` covers all 169 preserved gate files; `gate-logs.tar.xz` contains those exact files, including raw JSON with arbitrary-size natural numbers unchanged.
