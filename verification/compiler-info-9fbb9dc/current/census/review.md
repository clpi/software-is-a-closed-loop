# Independent compiler census and claim-boundary review

## Result

PASS for the targeted family census adoption. No source modification is required by this review. The current snapshot is `clpi/software-compilers-lose-info@9fbb9dc87409a0a18e637273c0e728fea81f68de`, tree `fc6285500a2a2bce37edbf1ba06f5787c00b475b`.

The source tree contains 71 Lean files and 926 explicit theorem declarations, including private and attribute-prefixed declarations; zero lemma declarations. All 71 Lean files and `PROOF_STRENGTH.md` exactly match their remote Git blob identities. The census inventory and its SHA-256 fingerprints exactly cover those 71 files. Every one of 926 rows has a statement, classification, and substantive strength note. Source signatures contain the explicit hypotheses; load-bearing premise families are separately identified in the census premise ledger.

A fresh execution of the recovered independent Lean module parser structurally matched every one of the 926 rendered signatures against its actual source declaration. It ignores source-position metadata and the optional semicolon child of `Term.let`, as documented in the original method. All source hashes remained unchanged; the same source/report hashes match the archived independent immutable-candidate census. The parser's only modification was its absolute toolchain path. This is a fresh census parsing and identity check, not a fresh whole proof-gate execution or a second independent implementation of the parser.

Report SHA-256: `18d078723ba7e1e2536da8967c868b22565c040a691e321544a13fe9adfa17f5`.

## The 920 versus 926 discrepancy

The watch count misses exactly six inline `@[simp] theorem` declarations in `RobustPolicy.lean`. Five private declarations are already included in the watch's 920 count. Thus 915 bare line-start theorems + 5 private declarations + 6 inline attributed declarations = 926. No theorem was absent from the repository census.

| Exact one-line source signature | Classification | Strength note |
|---|---|---|
| `theorem maxScore_get {d : Nat} (left right : Score d) (i : Fin d) : (maxScore left right).get i = max (left.get i) (right.get i)` | CONSTRUCTION | The stored vector maximum has exactly the stated scalar maximum at every coordinate; arbitrary finite dimension and natural-valued entries. |
| `theorem maxScore_zero_left {d : Nat} (score : Score d) : maxScore (zeroScore d) score = score` | DERIVED | The all-zero natural vector is a left identity for coordinatewise maximum. |
| `theorem maxScore_zero_right {d : Nat} (score : Score d) : maxScore score (zeroScore d) = score` | DERIVED | The all-zero natural vector is a right identity for coordinatewise maximum. |
| `theorem worst_nil (d : Nat) : worst ([] : List (Score d)) = zeroScore d` | CONSTRUCTION | The arithmetic fold of an empty score list is the zero vector. Game feasibility separately forbids empty terminal outcomes; this equation creates no feasible policy. |
| `theorem worst_cons {d : Nat} (score : Score d) (rest : List (Score d)) : worst (score :: rest) = maxScore score (worst rest)` | CONSTRUCTION | The worst-score fold joins the first score with the fold of the remaining scores. |
| `theorem legal_dead {d : Nat} (policy : Policy) (score : Score d) : ¬ Legal (.dead : Game d) policy score` | DERIVED | No policy has a legal score at a dead game, including zero-dimensional objectives. |

## Classification totals

| Exact census classification | Theorems |
|---|---:|
| ALIAS | 6 |
| CONDITIONAL | 112 |
| CONDITIONAL / PREMISE at zero stages | 1 |
| CONDITIONAL / PREMISE-APPLICATION | 1 |
| CONSTRUCTION | 83 |
| CONTROL | 217 |
| DERIVED | 169 |
| EXACT ALGORITHM | 259 |
| FIXTURE | 25 |
| MEASURED-TABLE | 11 |
| PREMISE-APPLICATION | 26 |
| PREMISE-EXTRACTION | 1 |
| UNIVERSAL PROPERTY | 15 |
| Total | 926 |

Forty-five theorem rows explicitly contain `PREMISE` in their classification or strength note. The thirteen exact classification variants above must not be conflated with one proof-strength tier.

## Direct review of the latest controller and envelope claims

The current `ObservationController.Runs` definition is an independent recursive operational relation over a controller of type `History Action Observation -> Option Action`. It does not mention the compiled game, solver output, or an assumed `Correct` result. Its nonterminal rule requires one action enabled in every possible world and a successful continuation for every possible revealed observation. `controller_to_policy` and `policy_to_controller` construct both directions while preserving the entire ordered terminal-score list. The exact frontier theorem combines attainability with nondomination, so an unattainable apparently undominated vector is not admitted. `check_controller_score_iff` derives the same exact frontier from accepted recursive certificate checks.

The statements apply to each supplied finite stage list, finite initial world list, finite action list, and finite outcome lists. The underlying state/action/observation types may be arbitrary; finiteness is supplied by those lists and the finite horizon. The controller retains its complete visible action/observation history. Hidden physical state and accumulated costs are not passed to the controller. Unknown outcomes in the declared model are covered; missing physical transitions, undeclared future stages, randomized or expected objectives, and infinite horizons are not certified.

`ObservationEnvelope.compress_equivalent` constructs both directions of the qualified support/coordinate-coverage relation for the actual compression. `compress_controller_guarantee` then preserves the same fixed controller's feasibility and exact componentwise worst score. `Below` explicitly retains physical support independently of score dimensions, avoiding an empty or infeasible belief becoming feasible when the objective dimension is zero. The compression proof depends on outcomes and enabled actions depending on state and action rather than hidden accumulated cost; future-relevant history or cost dependence must be represented in State. This requirement is visible in the model's `outcomes : State -> Action -> List Outcome` signature.

The envelope need not occur as one concrete physical play and does not preserve the terminal list, branch ordering, or raw binary-policy identity. The prepared solver normalizes its initial belief. The separate `posteriorPrepared` laws permit normalization at a later observation boundary; neither the source nor the census claims automatic recursive compression in the public JSON compiler.

`RobustPolicyCli.solveJson_controller_exact` ties the literal accepted Json AST model fields, actual rendered frontier, each emitted action/observation instruction tree, legal certified witness, and exact full-history-controller Pareto scores together. `solveJson_exact` separately ties canonical certificate/frontier AST encodings to checked typed values. These statements do not prove byte parser/serializer correctness, process IO, external authentication, physical deployment, or universal correspondence with an Idol production compiler. The census states those boundaries accurately.

Generic `Correct`, `Equivalent`, pointwise witness, child-correspondence, and code-meaning lifting hypotheses remain explicit PREMISE obligations at their helper theorems; the public constructions discharge them. The inherited foreign-compiler factorization and external-representation laws also remain premises. Universal inevitable compiler information loss is correctly refuted by recoverable constructions. The proved claim is observation-relative loss/recovery and the explicitly modeled exact repair/synthesis results.

## Files and limitations

`receipt.json` records the fresh execution, all source SHA-256 fingerprints, tool identities, matching-signature count, and classification counts. `audit.py`, `IndependentCensus.lean`, and `parser.stdout.jsonl` preserve the reproducible method and output; parser stderr is empty.

This review checked all row/file coverage and all 926 signature ASTs, and directly reviewed the current full-history controller, physical-belief, envelope, and public output claim boundaries. It does not claim a new independent semantic rereading of all 926 proof bodies or a new cold whole-gate run. The unchanged exact source and original whole-gate/hosted receipts remain separate evidence.
