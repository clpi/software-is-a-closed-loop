# Compiler-information census: final adoption evidence

The source verification is complete at `clpi/software-compilers-lose-info` default `master@9fbb9dc87409a0a18e637273c0e728fea81f68de`. This bundle closes the separate family census-publication obligation. The complete [family census](../../census/software-compilers-lose-info.md) contains **71 Lean files, 926 explicit theorems, zero lemmas and zero UNREAD files**.

The checked candidate was `4d36367d545a0c4d96ffe12e11f84bd0a16a9f97`; candidate and actual merge have the identical tree `fc6285500a2a2bce37edbf1ba06f5787c00b475b`. The prior family census pin was `f531e31a4e647461a28228e4b9d64f40d1782908`. The historical census and every dated watch delta remain [preserved verbatim](../../census/history/software-compilers-lose-info-before-9fbb9dc.md).

## Completed evidence chain

| Evidence | What it establishes |
|---|---|
| [Independent whole-gate execution](independent/execution.json), [receipt](independent/gate-receipt.json), [full transcript](independent/full-gate.log) | Fresh immutable candidate checkout; clean before/after; complete cold proof, audit, controls, runtime and compiler-replay lanes; exit 0. |
| [Independent original census execution](independent/census/execution.json) | All 926 displayed source signatures structurally match Lean syntax; all 71 source fingerprints match. |
| [Independent cold wrapper](independent/cold-wrapper/execution.json) and [four outputs](independent/cold-wrapper/stdout.json) | Actual public wrapper rebuilt 37 dependencies and passed four separately specified solve/verify cases. |
| [Merge reconciliation](independent/merge/reconciliation.json) and [input comparison](independent/merge/gate-input-comparison.json) | Actual source merge has the checked tree, all 136 inputs, 71 source hashes and 926 census rows. |
| [Actual merge CI receipt](hosted/merge-ci-receipt.json) and [raw log](hosted/merge-job-146566739825.log) | Successful hosted execution at the actual merge commit, including its explicit checkout line and all 71 `CHECKED` modules. |
| [Fresh source/evidence recheck](current/evidence-recheck.json) and [136-input reconciliation](current/input-reconciliation.json) | Current remote metadata, all gate inputs, all 33 directory tree objects, signed commit object hash, the three raw CI logs, lexical hygiene and preserved receipts agree. |
| [Fresh census receipt](current/census/receipt.json), [review](current/census/review.md), [parser output](current/census/parser.stdout.jsonl) | This adoption's fresh Lean parser run again matches all 926 signature ASTs; every row has a classification and strength note. Explains the six declarations missed by the watch. |
| [Independent family review](current/family-adoption-review.md) and [receipt](current/family-adoption-review.json) | The six primary family updates preserve all full theorem rows, unrelated pins/text, and historical watch records, and state the verified claim boundaries. |

The full gate result is:

```text
PASS: 71 Lean files; 1876 theorem constants; 3522 safe constants audited; 145 controls rejected
```

The 926 count is explicit source theorem declarations. The 1,876 count includes elaborated/generated theorem constants. Neither is a count of independent new research claims. Standard logical dependencies permitted by the gate are `propext`, `Classical.choice` and `Quot.sound`; it reports zero custom axioms and zero authored implementation escapes. All owned Lean sources compile with warnings as errors.

## Exact source executions

| Execution | Actual checkout | Run and raw log |
|---|---|---|
| Candidate push | `4d36367d545a0c4d96ffe12e11f84bd0a16a9f97` | [47795456217](https://github.com/clpi/software-compilers-lose-info/actions/runs/47795456217); [raw log](hosted/candidate-job-146547970604.log) |
| PR integration | `27c51e9eb4e1047fbbac206669d3b055369151db` | [47795611786](https://github.com/clpi/software-compilers-lose-info/actions/runs/47795611786); [raw log](hosted/pr-job-146548504009.log) |
| Actual default merge | `9fbb9dc87409a0a18e637273c0e728fea81f68de` | [47800999612](https://github.com/clpi/software-compilers-lose-info/actions/runs/47800999612); [raw log](hosted/merge-job-146566739825.log) |

The merge log is exactly 79,439 bytes, SHA-256 `a826acb50f68af8d71e5cf546a67b9b26e6bc4d2f2aebb3b6deac7fc2ec0dc7d`. All three logs were retrieved again and matched their recorded hashes during this adoption. GitHub reports the merge signature valid; the local evidence method recomputes its Git object hash and does not claim an additional GPG trust verification.

## Count correction and proof strength

The 434th family watch's 920 count missed six inline `@[simp] theorem` declarations in `RobustPolicy.lean`: `maxScore_get`, `maxScore_zero_left`, `maxScore_zero_right`, `worst_nil`, `worst_cons`, and `legal_dead`. Five private theorems were already included. The complete accounting is 915 bare declarations + 5 private declarations + 6 inline attributed declarations = 926. The current review gives each missed theorem's full signature and classification.

All 926 full theorem rows are transferred unchanged. Their exact classifications range from concrete controls and fixtures through constructions, derived laws, exact algorithms and universal properties to explicit premise applications/extraction. Forty-five rows explicitly mark `PREMISE` in the classification or strength note. The source's detailed premise ledger identifies generic correctness, equivalence, factorization, prior-validity and other load-bearing hypotheses and distinguishes public constructions that discharge them.

The source proves observation-relative loss/recovery, minimum finite repair and contextual representations, exact finite release planning and complete robust Pareto policies for every deterministic full-visible-history controller in the supplied model. Its same-state envelope theorem preserves a fixed controller's feasible exact worst guarantee. Blanket inevitable compiler information loss is refuted by recoverable constructions. Physical compiler/model completeness, textual parsing/serialization, IO, undeclared future behavior, infinite horizons and universal machine-time optimality remain outside these results. Typed envelope normalization is not claimed to be recursively integrated into the public JSON compiler.

## Preservation and repeatability

[archive-manifest.json](archive-manifest.json) maps all 27 raw UTF-8 evidence files recovered from [source PR #6](https://github.com/clpi/software-compilers-lose-info/pull/6) to their stored paths and exact SHA-256 values. JSON receipt text is preserved without lossy reserialization of large natural numbers. Archived Lean parser methods use a `.lean.txt` suffix: they are recorded audit methods, not additions to the family proof build. Historical draft receipts explicitly retain their then-pending scope; the current family review supersedes their publication status.

Run the portable bundle check from any directory:

```sh
python3 /path/to/software-is-a-closed-loop/verification/compiler-info-9fbb9dc/verify_bundle.py
```

To additionally reconcile all 136 frozen source inputs and the canonical census with a separately acquired source checkout:

```sh
python3 /path/to/software-is-a-closed-loop/verification/compiler-info-9fbb9dc/verify_bundle.py --source /path/to/software-compilers-lose-info
```

The bundle check validates preserved bytes, receipt identities, exact source row transfer, all-file census metadata and the adopted pin. It does not execute the entire Lean/runtime gate. The archived audit runners preserve their original workspace/toolchain locations; they document the actual executions rather than pretending to be portable wrappers. To rerun the full source gate, check out the exact source commit, use its pinned toolchains, and run its unchanged `sh check.sh`.

This adoption freshly executed the source hygiene scanner and the complete census syntax comparison and freshly reconciled GitHub logs and source inputs. It did **not** repeat the approximately twenty-minute historical whole gate locally. The independent candidate execution and actual merge hosted execution are preserved completed evidence, not relabeled as new local executions.
