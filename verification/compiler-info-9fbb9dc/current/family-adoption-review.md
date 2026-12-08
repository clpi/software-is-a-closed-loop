# Independent review of compiler family adoption

## Result

PASS for the six primary documentary changes prepared on `clpi/software-is-a-closed-loop@5fa40b2d45584e8a84f51d2833bd1c1b4d0abbae`, adopting source/census pin `clpi/software-compilers-lose-info@9fbb9dc87409a0a18e637273c0e728fea81f68de`.

This is a targeted compiler census adoption. It does not claim a new estate-wide sweep, a new full Lean gate execution, or remote publication before those separate actions occur.

## Exact content and preservation checks

All 926 complete theorem statement/classification/strength-note rows in the family annex are byte-for-byte equal to their source-census rows, grouped under the same Lean-file sections. All 71 source fingerprints are identical. The earlier independent review separately verified each fingerprint against the source bytes and each source Git blob against the pinned tree, and executed all 926 signature AST comparisons.

Every one of the six primary placements explicitly names the same current source pin. `synthesis-pins.json` changes exactly one existing value: `census_pins.software-compilers-lose-info`, from `f531e31a4e647461a28228e4b9d64f40d1782908` to `9fbb9dc87409a0a18e637273c0e728fea81f68de`. Its already-current source-head entry stays unchanged. Every other key, value, formatting byte, global historical date, and sweep field is preserved.

The README change is a compiler-specific insertion; removing that insertion recovers every original byte. The proof-strength and synthesis changes replace only their existing compiler-specific sections; all prefixes and suffixes are byte-identical. The estate census changes only an opening compiler notice and its three-line compiler placement. No neighboring repository placement changes. This establishes that every dated watch tail remains unchanged.

The old compiler annex is stored verbatim at `census/history/software-compilers-lose-info-before-9fbb9dc.md`, SHA-256 `87b49bd0a50e9594a8bdcae0b992dbce07452e5958b32b405f2b0c325ea2d256`. The new primary annex resolves the source's relative evidence links to the actual source pin and removes self-relative `THIS COMMIT` references. Its two intentional family-relative links point to the preserved historical annex and final evidence index.

The undercount is corrected accurately: the historic 920 count omits the six inline `@[simp] theorem` declarations, while including the five private declarations. The new text does not invent six new proofs or alter dated watch evidence.

## Claim strength and scope

The current placements distinguish exact observation-relative loss/recovery from the refuted blanket inevitability claim. They describe exact finite sidecar/contextual algorithms, reversible and changing-source repair, trajectory/certificate results, and robust policies for all deterministic full-visible-history controllers in the declared finite adversarial model. These claims match the reviewed source statements.

The helper `Correct`, `Equivalent`, child-correspondence, pointwise-witness, foreign-compiler-factorization, prior-validity, and arbitrary-software-join obligations remain identified as premises or qualification contracts. The public constructions are credited only with discharging the specific helper obligations they actually prove.

The placements retain the required distinctions between the independent candidate whole gate, candidate-to-merge equal-tree/input reconciliation, actual merge hosted execution, and the documentary adoption. They do not relabel the candidate run as a local merge run. Counts distinguish 926 explicit source theorems from 1,876 elaborated theorem constants and 3,522 audited safe constants.

The following exclusions remain explicit and necessary: production compiler/model completeness, textual JSON parsing/printing, process IO, physical deployment, undeclared future hindsight, randomized expected objectives, infinite horizons, universal machine-time optimality, and automatic recursive envelope integration into the public JSON compiler. Same-state envelope normalization preserves fixed-controller feasibility and exact worst vectors, not terminal-list identity.

No release-blocking semantic overclaim or dropped historical evidence was found in these six primary changes.

## Separate pending work at review time

The final evidence index `verification/compiler-info-9fbb9dc/README.md` had not yet been populated when this review ran. The parent explicitly identified that population as the next step. It is recorded as pending in the receipt, not treated as a missing-link defect in the six-file content. Evidence-index population and remote publication/readback require their own final checks.

## Evidence

`family-adoption-receipt.json` records all six base/candidate SHA-256 values, the exact preserved historical annex, target-section comparisons, and the preservation assertions. `audit_family.py` independently performs the checks without importing or invoking the preparation script.
