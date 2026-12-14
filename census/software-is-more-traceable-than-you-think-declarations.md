# Declaration appendix — software-is-more-traceable-than-you-think at af06d67

Every theorem and lemma declaration in every Lean file in the tree, one line each, mechanically extracted from the sources at the pin. Generated receipt files are included. Counting matches the kernel-level audit (3,347 including generated; see census).


## examples/InvoiceTrace.lean (5 declarations)

- theorem extraction_exact (r : Route) (events : List Event) (e : Event) : e ∈ evidence r events ↔ e ∈ events ∧ e ∈ needs r
- theorem preserves_verdict (r : Route) (events : List Event) : supported r (evidence r events) = supported r events
- theorem least_support (r : Route) (alt : List Event) (ok : supported r alt = true) : ∀ e ∈ evidence r journal, e ∈ alt
- theorem before_after : journal.length = 8 ∧ evidence overridePath journal = [override,signature] ∧ evidence pricingPath journal = [quote,tax,currency]
- theorem route_is_needed : ¬ ∃ f : Bool → List Event, ∀ r, f (supported r journal) = needs r

## examples/incremental/IndependentComponents.lean (3 declarations)

- theorem zero_checked : Families.checked zero = true
- theorem one_checked : Families.checked one = true
- theorem every_binary_composition (count : Nat) {selection : List Families.Component} (selected : selection ∈ Families.assignments (List.replicate count [zero, one])) (env : Pipeline.Environment) : ...

## examples/incremental/receipts/IncrementalReceipt0.lean (1 declarations)

- theorem history_length : history.length = 0

## examples/incremental/receipts/IncrementalReceipt1.lean (75 declarations)

- theorem delta_checked : Pipeline.check 0 delta = true
- theorem history_length : history.length = 23
- theorem certified : Pipeline.check 0 history = true
- theorem value_0_correct : Evaluation.Correct value_0 (2 : Int)
- theorem value_0_supported : InputSupport.Certificate value_0 support_0
- theorem value_0_global : Evaluation.globalSource (InputSupport.environment support_0) value_0 = (2 : Int) ∧ Evaluation.target value_0 = some (2 : Int)
- theorem value_1_correct : Evaluation.Correct value_1 (4 : Int)
- theorem value_1_supported : InputSupport.Certificate value_1 support_1
- theorem value_1_global : Evaluation.globalSource (InputSupport.environment support_1) value_1 = (4 : Int) ∧ Evaluation.target value_1 = some (4 : Int)
- theorem value_2_correct : Evaluation.Correct value_2 (8 : Int)
- theorem value_2_supported : InputSupport.Certificate value_2 support_2
- theorem value_2_global : Evaluation.globalSource (InputSupport.environment support_2) value_2 = (8 : Int) ∧ Evaluation.target value_2 = some (8 : Int)
- theorem value_3_correct : Evaluation.Correct value_3 (16 : Int)
- theorem value_3_supported : InputSupport.Certificate value_3 support_3
- theorem value_3_global : Evaluation.globalSource (InputSupport.environment support_3) value_3 = (16 : Int) ∧ Evaluation.target value_3 = some (16 : Int)
- theorem value_4_correct : Evaluation.Correct value_4 (32 : Int)
- theorem value_4_supported : InputSupport.Certificate value_4 support_4
- theorem value_4_global : Evaluation.globalSource (InputSupport.environment support_4) value_4 = (32 : Int) ∧ Evaluation.target value_4 = some (32 : Int)
- theorem value_5_correct : Evaluation.Correct value_5 (64 : Int)
- theorem value_5_supported : InputSupport.Certificate value_5 support_5
- theorem value_5_global : Evaluation.globalSource (InputSupport.environment support_5) value_5 = (64 : Int) ∧ Evaluation.target value_5 = some (64 : Int)
- theorem value_6_correct : Evaluation.Correct value_6 (128 : Int)
- theorem value_6_supported : InputSupport.Certificate value_6 support_6
- theorem value_6_global : Evaluation.globalSource (InputSupport.environment support_6) value_6 = (128 : Int) ∧ Evaluation.target value_6 = some (128 : Int)
- theorem value_7_correct : Evaluation.Correct value_7 (256 : Int)
- theorem value_7_supported : InputSupport.Certificate value_7 support_7
- theorem value_7_global : Evaluation.globalSource (InputSupport.environment support_7) value_7 = (256 : Int) ∧ Evaluation.target value_7 = some (256 : Int)
- theorem value_8_correct : Evaluation.Correct value_8 (512 : Int)
- theorem value_8_supported : InputSupport.Certificate value_8 support_8
- theorem value_8_global : Evaluation.globalSource (InputSupport.environment support_8) value_8 = (512 : Int) ∧ Evaluation.target value_8 = some (512 : Int)
- theorem value_9_correct : Evaluation.Correct value_9 (1024 : Int)
- theorem value_9_supported : InputSupport.Certificate value_9 support_9
- theorem value_9_global : Evaluation.globalSource (InputSupport.environment support_9) value_9 = (1024 : Int) ∧ Evaluation.target value_9 = some (1024 : Int)
- theorem value_10_correct : Evaluation.Correct value_10 (2048 : Int)
- theorem value_10_supported : InputSupport.Certificate value_10 support_10
- theorem value_10_global : Evaluation.globalSource (InputSupport.environment support_10) value_10 = (2048 : Int) ∧ Evaluation.target value_10 = some (2048 : Int)
- theorem value_11_correct : Evaluation.Correct value_11 (4096 : Int)
- theorem value_11_supported : InputSupport.Certificate value_11 support_11
- theorem value_11_global : Evaluation.globalSource (InputSupport.environment support_11) value_11 = (4096 : Int) ∧ Evaluation.target value_11 = some (4096 : Int)
- theorem value_12_correct : Evaluation.Correct value_12 (8192 : Int)
- theorem value_12_supported : InputSupport.Certificate value_12 support_12
- theorem value_12_global : Evaluation.globalSource (InputSupport.environment support_12) value_12 = (8192 : Int) ∧ Evaluation.target value_12 = some (8192 : Int)
- theorem value_13_correct : Evaluation.Correct value_13 (16384 : Int)
- theorem value_13_supported : InputSupport.Certificate value_13 support_13
- theorem value_13_global : Evaluation.globalSource (InputSupport.environment support_13) value_13 = (16384 : Int) ∧ Evaluation.target value_13 = some (16384 : Int)
- theorem value_14_correct : Evaluation.Correct value_14 (32768 : Int)
- theorem value_14_supported : InputSupport.Certificate value_14 support_14
- theorem value_14_global : Evaluation.globalSource (InputSupport.environment support_14) value_14 = (32768 : Int) ∧ Evaluation.target value_14 = some (32768 : Int)
- theorem value_15_correct : Evaluation.Correct value_15 (65536 : Int)
- theorem value_15_supported : InputSupport.Certificate value_15 support_15
- theorem value_15_global : Evaluation.globalSource (InputSupport.environment support_15) value_15 = (65536 : Int) ∧ Evaluation.target value_15 = some (65536 : Int)
- theorem value_16_correct : Evaluation.Correct value_16 (131072 : Int)
- theorem value_16_supported : InputSupport.Certificate value_16 support_16
- theorem value_16_global : Evaluation.globalSource (InputSupport.environment support_16) value_16 = (131072 : Int) ∧ Evaluation.target value_16 = some (131072 : Int)
- theorem value_17_correct : Evaluation.Correct value_17 (262144 : Int)
- theorem value_17_supported : InputSupport.Certificate value_17 support_17
- theorem value_17_global : Evaluation.globalSource (InputSupport.environment support_17) value_17 = (262144 : Int) ∧ Evaluation.target value_17 = some (262144 : Int)
- theorem value_18_correct : Evaluation.Correct value_18 (524288 : Int)
- theorem value_18_supported : InputSupport.Certificate value_18 support_18
- theorem value_18_global : Evaluation.globalSource (InputSupport.environment support_18) value_18 = (524288 : Int) ∧ Evaluation.target value_18 = some (524288 : Int)
- theorem value_19_correct : Evaluation.Correct value_19 (1048576 : Int)
- theorem value_19_supported : InputSupport.Certificate value_19 support_19
- theorem value_19_global : Evaluation.globalSource (InputSupport.environment support_19) value_19 = (1048576 : Int) ∧ Evaluation.target value_19 = some (1048576 : Int)
- theorem value_20_correct : Evaluation.Correct value_20 (2097152 : Int)
- theorem value_20_supported : InputSupport.Certificate value_20 support_20
- theorem value_20_global : Evaluation.globalSource (InputSupport.environment support_20) value_20 = (2097152 : Int) ∧ Evaluation.target value_20 = some (2097152 : Int)
- theorem value_21_correct : Evaluation.Correct value_21 (7 : Int)
- theorem value_21_supported : InputSupport.Certificate value_21 support_21
- theorem value_21_global : Evaluation.globalSource (InputSupport.environment support_21) value_21 = (7 : Int) ∧ Evaluation.target value_21 = some (7 : Int)
- theorem value_22_correct : Evaluation.Correct value_22 (-7 : Int)
- theorem value_22_supported : InputSupport.Certificate value_22 support_22
- theorem value_22_global : Evaluation.globalSource (InputSupport.environment support_22) value_22 = (-7 : Int) ∧ Evaluation.target value_22 = some (-7 : Int)
- theorem observed_0_current : Evaluation.globalSource current_environment IncrementalReceipt1.value_20 = (2097152 : Int) ∧ Evaluation.target IncrementalReceipt1.value_20 = some (2097152 : Int)
- theorem observed_1_current : Evaluation.globalSource current_environment IncrementalReceipt1.value_22 = (-7 : Int) ∧ Evaluation.target IncrementalReceipt1.value_22 = some (-7 : Int)
- theorem semantics (env : Pipeline.Environment) : ∃ result, Pipeline.source env [] history = some result ∧ Pipeline.target env [] history = some result ∧ result.length = history.length

## examples/incremental/receipts/IncrementalReceipt2.lean (66 declarations)

- theorem history_length : history.length = 23
- theorem value_23_supported : InputSupport.Certificate value_23 support_23
- theorem value_23_global : Evaluation.globalSource (InputSupport.environment support_23) value_23 = (3 : Int) ∧ Evaluation.target value_23 = some (3 : Int)
- theorem value_24_correct : Evaluation.Correct value_24 (6 : Int)
- theorem value_24_supported : InputSupport.Certificate value_24 support_24
- theorem value_24_global : Evaluation.globalSource (InputSupport.environment support_24) value_24 = (6 : Int) ∧ Evaluation.target value_24 = some (6 : Int)
- theorem value_25_correct : Evaluation.Correct value_25 (12 : Int)
- theorem value_25_supported : InputSupport.Certificate value_25 support_25
- theorem value_25_global : Evaluation.globalSource (InputSupport.environment support_25) value_25 = (12 : Int) ∧ Evaluation.target value_25 = some (12 : Int)
- theorem value_26_correct : Evaluation.Correct value_26 (24 : Int)
- theorem value_26_supported : InputSupport.Certificate value_26 support_26
- theorem value_26_global : Evaluation.globalSource (InputSupport.environment support_26) value_26 = (24 : Int) ∧ Evaluation.target value_26 = some (24 : Int)
- theorem value_27_correct : Evaluation.Correct value_27 (48 : Int)
- theorem value_27_supported : InputSupport.Certificate value_27 support_27
- theorem value_27_global : Evaluation.globalSource (InputSupport.environment support_27) value_27 = (48 : Int) ∧ Evaluation.target value_27 = some (48 : Int)
- theorem value_28_correct : Evaluation.Correct value_28 (96 : Int)
- theorem value_28_supported : InputSupport.Certificate value_28 support_28
- theorem value_28_global : Evaluation.globalSource (InputSupport.environment support_28) value_28 = (96 : Int) ∧ Evaluation.target value_28 = some (96 : Int)
- theorem value_29_correct : Evaluation.Correct value_29 (192 : Int)
- theorem value_29_supported : InputSupport.Certificate value_29 support_29
- theorem value_29_global : Evaluation.globalSource (InputSupport.environment support_29) value_29 = (192 : Int) ∧ Evaluation.target value_29 = some (192 : Int)
- theorem value_30_correct : Evaluation.Correct value_30 (384 : Int)
- theorem value_30_supported : InputSupport.Certificate value_30 support_30
- theorem value_30_global : Evaluation.globalSource (InputSupport.environment support_30) value_30 = (384 : Int) ∧ Evaluation.target value_30 = some (384 : Int)
- theorem value_31_correct : Evaluation.Correct value_31 (768 : Int)
- theorem value_31_supported : InputSupport.Certificate value_31 support_31
- theorem value_31_global : Evaluation.globalSource (InputSupport.environment support_31) value_31 = (768 : Int) ∧ Evaluation.target value_31 = some (768 : Int)
- theorem value_32_correct : Evaluation.Correct value_32 (1536 : Int)
- theorem value_32_supported : InputSupport.Certificate value_32 support_32
- theorem value_32_global : Evaluation.globalSource (InputSupport.environment support_32) value_32 = (1536 : Int) ∧ Evaluation.target value_32 = some (1536 : Int)
- theorem value_33_correct : Evaluation.Correct value_33 (3072 : Int)
- theorem value_33_supported : InputSupport.Certificate value_33 support_33
- theorem value_33_global : Evaluation.globalSource (InputSupport.environment support_33) value_33 = (3072 : Int) ∧ Evaluation.target value_33 = some (3072 : Int)
- theorem value_34_correct : Evaluation.Correct value_34 (6144 : Int)
- theorem value_34_supported : InputSupport.Certificate value_34 support_34
- theorem value_34_global : Evaluation.globalSource (InputSupport.environment support_34) value_34 = (6144 : Int) ∧ Evaluation.target value_34 = some (6144 : Int)
- theorem value_35_correct : Evaluation.Correct value_35 (12288 : Int)
- theorem value_35_supported : InputSupport.Certificate value_35 support_35
- theorem value_35_global : Evaluation.globalSource (InputSupport.environment support_35) value_35 = (12288 : Int) ∧ Evaluation.target value_35 = some (12288 : Int)
- theorem value_36_correct : Evaluation.Correct value_36 (24576 : Int)
- theorem value_36_supported : InputSupport.Certificate value_36 support_36
- theorem value_36_global : Evaluation.globalSource (InputSupport.environment support_36) value_36 = (24576 : Int) ∧ Evaluation.target value_36 = some (24576 : Int)
- theorem value_37_correct : Evaluation.Correct value_37 (49152 : Int)
- theorem value_37_supported : InputSupport.Certificate value_37 support_37
- theorem value_37_global : Evaluation.globalSource (InputSupport.environment support_37) value_37 = (49152 : Int) ∧ Evaluation.target value_37 = some (49152 : Int)
- theorem value_38_correct : Evaluation.Correct value_38 (98304 : Int)
- theorem value_38_supported : InputSupport.Certificate value_38 support_38
- theorem value_38_global : Evaluation.globalSource (InputSupport.environment support_38) value_38 = (98304 : Int) ∧ Evaluation.target value_38 = some (98304 : Int)
- theorem value_39_correct : Evaluation.Correct value_39 (196608 : Int)
- theorem value_39_supported : InputSupport.Certificate value_39 support_39
- theorem value_39_global : Evaluation.globalSource (InputSupport.environment support_39) value_39 = (196608 : Int) ∧ Evaluation.target value_39 = some (196608 : Int)
- theorem value_40_correct : Evaluation.Correct value_40 (393216 : Int)
- theorem value_40_supported : InputSupport.Certificate value_40 support_40
- theorem value_40_global : Evaluation.globalSource (InputSupport.environment support_40) value_40 = (393216 : Int) ∧ Evaluation.target value_40 = some (393216 : Int)
- theorem value_41_correct : Evaluation.Correct value_41 (786432 : Int)
- theorem value_41_supported : InputSupport.Certificate value_41 support_41
- theorem value_41_global : Evaluation.globalSource (InputSupport.environment support_41) value_41 = (786432 : Int) ∧ Evaluation.target value_41 = some (786432 : Int)
- theorem value_42_correct : Evaluation.Correct value_42 (1572864 : Int)
- theorem value_42_supported : InputSupport.Certificate value_42 support_42
- theorem value_42_global : Evaluation.globalSource (InputSupport.environment support_42) value_42 = (1572864 : Int) ∧ Evaluation.target value_42 = some (1572864 : Int)
- theorem value_43_correct : Evaluation.Correct value_43 (3145728 : Int)
- theorem value_43_supported : InputSupport.Certificate value_43 support_43
- theorem value_43_global : Evaluation.globalSource (InputSupport.environment support_43) value_43 = (3145728 : Int) ∧ Evaluation.target value_43 = some (3145728 : Int)
- theorem observed_0_current : Evaluation.globalSource current_environment IncrementalReceipt2.value_43 = (3145728 : Int) ∧ Evaluation.target IncrementalReceipt2.value_43 = some (3145728 : Int)
- theorem observed_1_current : Evaluation.globalSource current_environment IncrementalReceipt1.value_22 = (-7 : Int) ∧ Evaluation.target IncrementalReceipt1.value_22 = some (-7 : Int)
- theorem semantics (env : Pipeline.Environment) : ∃ result, Pipeline.source env [] history = some result ∧ Pipeline.target env [] history = some result ∧ result.length = history.length

## examples/incremental/receipts/IncrementalReceipt3.lean (39 declarations)

- theorem delta_checked : Pipeline.check 23 delta = true
- theorem history_length : history.length = 34
- theorem certified : Pipeline.check 0 history = true
- theorem value_44_correct : Evaluation.Correct value_44 (-1536 : Int)
- theorem value_44_supported : InputSupport.Certificate value_44 support_44
- theorem value_44_global : Evaluation.globalSource (InputSupport.environment support_44) value_44 = (-1536 : Int) ∧ Evaluation.target value_44 = some (-1536 : Int)
- theorem value_45_correct : Evaluation.Correct value_45 (-3072 : Int)
- theorem value_45_supported : InputSupport.Certificate value_45 support_45
- theorem value_45_global : Evaluation.globalSource (InputSupport.environment support_45) value_45 = (-3072 : Int) ∧ Evaluation.target value_45 = some (-3072 : Int)
- theorem value_46_correct : Evaluation.Correct value_46 (-6144 : Int)
- theorem value_46_supported : InputSupport.Certificate value_46 support_46
- theorem value_46_global : Evaluation.globalSource (InputSupport.environment support_46) value_46 = (-6144 : Int) ∧ Evaluation.target value_46 = some (-6144 : Int)
- theorem value_47_correct : Evaluation.Correct value_47 (-12288 : Int)
- theorem value_47_supported : InputSupport.Certificate value_47 support_47
- theorem value_47_global : Evaluation.globalSource (InputSupport.environment support_47) value_47 = (-12288 : Int) ∧ Evaluation.target value_47 = some (-12288 : Int)
- theorem value_48_correct : Evaluation.Correct value_48 (-24576 : Int)
- theorem value_48_supported : InputSupport.Certificate value_48 support_48
- theorem value_48_global : Evaluation.globalSource (InputSupport.environment support_48) value_48 = (-24576 : Int) ∧ Evaluation.target value_48 = some (-24576 : Int)
- theorem value_49_correct : Evaluation.Correct value_49 (-49152 : Int)
- theorem value_49_supported : InputSupport.Certificate value_49 support_49
- theorem value_49_global : Evaluation.globalSource (InputSupport.environment support_49) value_49 = (-49152 : Int) ∧ Evaluation.target value_49 = some (-49152 : Int)
- theorem value_50_correct : Evaluation.Correct value_50 (-98304 : Int)
- theorem value_50_supported : InputSupport.Certificate value_50 support_50
- theorem value_50_global : Evaluation.globalSource (InputSupport.environment support_50) value_50 = (-98304 : Int) ∧ Evaluation.target value_50 = some (-98304 : Int)
- theorem value_51_correct : Evaluation.Correct value_51 (-196608 : Int)
- theorem value_51_supported : InputSupport.Certificate value_51 support_51
- theorem value_51_global : Evaluation.globalSource (InputSupport.environment support_51) value_51 = (-196608 : Int) ∧ Evaluation.target value_51 = some (-196608 : Int)
- theorem value_52_correct : Evaluation.Correct value_52 (-393216 : Int)
- theorem value_52_supported : InputSupport.Certificate value_52 support_52
- theorem value_52_global : Evaluation.globalSource (InputSupport.environment support_52) value_52 = (-393216 : Int) ∧ Evaluation.target value_52 = some (-393216 : Int)
- theorem value_53_correct : Evaluation.Correct value_53 (-786432 : Int)
- theorem value_53_supported : InputSupport.Certificate value_53 support_53
- theorem value_53_global : Evaluation.globalSource (InputSupport.environment support_53) value_53 = (-786432 : Int) ∧ Evaluation.target value_53 = some (-786432 : Int)
- theorem value_54_correct : Evaluation.Correct value_54 (-1572864 : Int)
- theorem value_54_supported : InputSupport.Certificate value_54 support_54
- theorem value_54_global : Evaluation.globalSource (InputSupport.environment support_54) value_54 = (-1572864 : Int) ∧ Evaluation.target value_54 = some (-1572864 : Int)
- theorem observed_0_current : Evaluation.globalSource current_environment IncrementalReceipt3.value_54 = (-1572864 : Int) ∧ Evaluation.target IncrementalReceipt3.value_54 = some (-1572864 : Int)
- theorem observed_1_current : Evaluation.globalSource current_environment IncrementalReceipt1.value_22 = (-7 : Int) ∧ Evaluation.target IncrementalReceipt1.value_22 = some (-7 : Int)
- theorem semantics (env : Pipeline.Environment) : ∃ result, Pipeline.source env [] history = some result ∧ Pipeline.target env [] history = some result ∧ result.length = history.length

## examples/incremental/receipts/IncrementalReceipt4.lean (75 declarations)

- theorem delta_checked : Pipeline.check 34 delta = true
- theorem history_length : history.length = 57
- theorem certified : Pipeline.check 0 history = true
- theorem value_55_correct : Evaluation.Correct value_55 (2 : Int)
- theorem value_55_supported : InputSupport.Certificate value_55 support_55
- theorem value_55_global : Evaluation.globalSource (InputSupport.environment support_55) value_55 = (2 : Int) ∧ Evaluation.target value_55 = some (2 : Int)
- theorem value_56_correct : Evaluation.Correct value_56 (4 : Int)
- theorem value_56_supported : InputSupport.Certificate value_56 support_56
- theorem value_56_global : Evaluation.globalSource (InputSupport.environment support_56) value_56 = (4 : Int) ∧ Evaluation.target value_56 = some (4 : Int)
- theorem value_57_correct : Evaluation.Correct value_57 (8 : Int)
- theorem value_57_supported : InputSupport.Certificate value_57 support_57
- theorem value_57_global : Evaluation.globalSource (InputSupport.environment support_57) value_57 = (8 : Int) ∧ Evaluation.target value_57 = some (8 : Int)
- theorem value_58_correct : Evaluation.Correct value_58 (16 : Int)
- theorem value_58_supported : InputSupport.Certificate value_58 support_58
- theorem value_58_global : Evaluation.globalSource (InputSupport.environment support_58) value_58 = (16 : Int) ∧ Evaluation.target value_58 = some (16 : Int)
- theorem value_59_correct : Evaluation.Correct value_59 (32 : Int)
- theorem value_59_supported : InputSupport.Certificate value_59 support_59
- theorem value_59_global : Evaluation.globalSource (InputSupport.environment support_59) value_59 = (32 : Int) ∧ Evaluation.target value_59 = some (32 : Int)
- theorem value_60_correct : Evaluation.Correct value_60 (64 : Int)
- theorem value_60_supported : InputSupport.Certificate value_60 support_60
- theorem value_60_global : Evaluation.globalSource (InputSupport.environment support_60) value_60 = (64 : Int) ∧ Evaluation.target value_60 = some (64 : Int)
- theorem value_61_correct : Evaluation.Correct value_61 (128 : Int)
- theorem value_61_supported : InputSupport.Certificate value_61 support_61
- theorem value_61_global : Evaluation.globalSource (InputSupport.environment support_61) value_61 = (128 : Int) ∧ Evaluation.target value_61 = some (128 : Int)
- theorem value_62_correct : Evaluation.Correct value_62 (256 : Int)
- theorem value_62_supported : InputSupport.Certificate value_62 support_62
- theorem value_62_global : Evaluation.globalSource (InputSupport.environment support_62) value_62 = (256 : Int) ∧ Evaluation.target value_62 = some (256 : Int)
- theorem value_63_correct : Evaluation.Correct value_63 (512 : Int)
- theorem value_63_supported : InputSupport.Certificate value_63 support_63
- theorem value_63_global : Evaluation.globalSource (InputSupport.environment support_63) value_63 = (512 : Int) ∧ Evaluation.target value_63 = some (512 : Int)
- theorem value_64_correct : Evaluation.Correct value_64 (1024 : Int)
- theorem value_64_supported : InputSupport.Certificate value_64 support_64
- theorem value_64_global : Evaluation.globalSource (InputSupport.environment support_64) value_64 = (1024 : Int) ∧ Evaluation.target value_64 = some (1024 : Int)
- theorem value_65_correct : Evaluation.Correct value_65 (2048 : Int)
- theorem value_65_supported : InputSupport.Certificate value_65 support_65
- theorem value_65_global : Evaluation.globalSource (InputSupport.environment support_65) value_65 = (2048 : Int) ∧ Evaluation.target value_65 = some (2048 : Int)
- theorem value_66_correct : Evaluation.Correct value_66 (4096 : Int)
- theorem value_66_supported : InputSupport.Certificate value_66 support_66
- theorem value_66_global : Evaluation.globalSource (InputSupport.environment support_66) value_66 = (4096 : Int) ∧ Evaluation.target value_66 = some (4096 : Int)
- theorem value_67_correct : Evaluation.Correct value_67 (8192 : Int)
- theorem value_67_supported : InputSupport.Certificate value_67 support_67
- theorem value_67_global : Evaluation.globalSource (InputSupport.environment support_67) value_67 = (8192 : Int) ∧ Evaluation.target value_67 = some (8192 : Int)
- theorem value_68_correct : Evaluation.Correct value_68 (16384 : Int)
- theorem value_68_supported : InputSupport.Certificate value_68 support_68
- theorem value_68_global : Evaluation.globalSource (InputSupport.environment support_68) value_68 = (16384 : Int) ∧ Evaluation.target value_68 = some (16384 : Int)
- theorem value_69_correct : Evaluation.Correct value_69 (32768 : Int)
- theorem value_69_supported : InputSupport.Certificate value_69 support_69
- theorem value_69_global : Evaluation.globalSource (InputSupport.environment support_69) value_69 = (32768 : Int) ∧ Evaluation.target value_69 = some (32768 : Int)
- theorem value_70_correct : Evaluation.Correct value_70 (65536 : Int)
- theorem value_70_supported : InputSupport.Certificate value_70 support_70
- theorem value_70_global : Evaluation.globalSource (InputSupport.environment support_70) value_70 = (65536 : Int) ∧ Evaluation.target value_70 = some (65536 : Int)
- theorem value_71_correct : Evaluation.Correct value_71 (131072 : Int)
- theorem value_71_supported : InputSupport.Certificate value_71 support_71
- theorem value_71_global : Evaluation.globalSource (InputSupport.environment support_71) value_71 = (131072 : Int) ∧ Evaluation.target value_71 = some (131072 : Int)
- theorem value_72_correct : Evaluation.Correct value_72 (262144 : Int)
- theorem value_72_supported : InputSupport.Certificate value_72 support_72
- theorem value_72_global : Evaluation.globalSource (InputSupport.environment support_72) value_72 = (262144 : Int) ∧ Evaluation.target value_72 = some (262144 : Int)
- theorem value_73_correct : Evaluation.Correct value_73 (524288 : Int)
- theorem value_73_supported : InputSupport.Certificate value_73 support_73
- theorem value_73_global : Evaluation.globalSource (InputSupport.environment support_73) value_73 = (524288 : Int) ∧ Evaluation.target value_73 = some (524288 : Int)
- theorem value_74_correct : Evaluation.Correct value_74 (1048576 : Int)
- theorem value_74_supported : InputSupport.Certificate value_74 support_74
- theorem value_74_global : Evaluation.globalSource (InputSupport.environment support_74) value_74 = (1048576 : Int) ∧ Evaluation.target value_74 = some (1048576 : Int)
- theorem value_75_correct : Evaluation.Correct value_75 (2097152 : Int)
- theorem value_75_supported : InputSupport.Certificate value_75 support_75
- theorem value_75_global : Evaluation.globalSource (InputSupport.environment support_75) value_75 = (2097152 : Int) ∧ Evaluation.target value_75 = some (2097152 : Int)
- theorem value_76_correct : Evaluation.Correct value_76 (7 : Int)
- theorem value_76_supported : InputSupport.Certificate value_76 support_76
- theorem value_76_global : Evaluation.globalSource (InputSupport.environment support_76) value_76 = (7 : Int) ∧ Evaluation.target value_76 = some (7 : Int)
- theorem value_77_correct : Evaluation.Correct value_77 (-7 : Int)
- theorem value_77_supported : InputSupport.Certificate value_77 support_77
- theorem value_77_global : Evaluation.globalSource (InputSupport.environment support_77) value_77 = (-7 : Int) ∧ Evaluation.target value_77 = some (-7 : Int)
- theorem observed_0_current : Evaluation.globalSource current_environment IncrementalReceipt4.value_75 = (2097152 : Int) ∧ Evaluation.target IncrementalReceipt4.value_75 = some (2097152 : Int)
- theorem observed_1_current : Evaluation.globalSource current_environment IncrementalReceipt4.value_77 = (-7 : Int) ∧ Evaluation.target IncrementalReceipt4.value_77 = some (-7 : Int)
- theorem semantics (env : Pipeline.Environment) : ∃ result, Pipeline.source env [] history = some result ∧ Pipeline.target env [] history = some result ∧ result.length = history.length

## examples/range-ledger/BridgeRepair.lean (6 declarations)

- theorem returned_cut (ws : List Wire) (m : Nat) (found : blind ws = some m) : 0 < m ∧ m < 15 ∧ ∀ w ∈ ws, value (bit m) w = 0
- theorem cut_distinguishes (m : Fin 16) (nontrivial : 0 < m.val ∧ m.val < 15) : ∃ i j : Fin 4, bit m.val i ≠ bit m.val j
- theorem two_never_enough (ws : List Wire) (cap : ws.length ≤ 2) : (blind ws).isSome = true
- theorem ambiguity (ws : List Wire) (cap : ws.length ≤ 2) : ∃ p : Fin 4 → Int, (∀ w ∈ ws, value p w = 0) ∧ ∃ i j, p i ≠ p j
- theorem three_suffice (p : Fin 4 → Int) (i : Fin 4) : recover (value p ab) (value p bc) (value p cd) i = p i - p 0
- theorem bad_three : (blind [ab,ac,bc]).isSome = true ∧ blind [ab,bc,cd] = none

## examples/witnesses/receipts/ProvenanceReceipt0.lean (6 declarations)

- theorem history_length : history.length = 0
- theorem valid : StableProvenance.Valid state
- theorem current_indexed (head : Nat) : StableProvenance.current state.revisions head = currentIndex head
- theorem selections_sound (history : List StableProvenance.Record) (index : Nat → Option StableProvenance.Record) (lookup_sound : ∀ id, StableProvenance.lookup history id = index id) (selections : L...
- theorem current_append_many (before after : List StableProvenance.Revision) (head : Nat) : StableProvenance.current (before ++ after) head = match StableProvenance.current after head with | some ta...
- theorem provenance : ∀ record ∈ history, StableProvenance.lookup history record.id = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenance.auditHead record) = true...

## examples/witnesses/receipts/ProvenanceReceipt1.lean (94 declarations)

- theorem delta_checked : StableProvenance.check 0 delta = true
- theorem history_length : history.length = 90
- theorem certified : StableProvenance.check 0 history = true
- theorem lookup_indexed (id : Nat) : StableProvenance.lookup history id = indexed id
- theorem selections_checked : ProvenanceReceipt0.selectionCheck indexed selection_delta = true
- theorem valid : StableProvenance.Valid state
- theorem current_indexed (head : Nat) : StableProvenance.current state.revisions head = currentIndex head
- theorem active_checked : ActiveSelection.check indexed active_delta = true
- theorem active_valid : ActiveSelection.Valid history activeCurrent
- theorem provenance : ∀ record ∈ history, StableProvenance.lookup history record.id = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenance.auditHead record) = true...
- theorem selected_0 : activeCurrent 32 = some 33
- theorem selected_0_exact : StableProvenance.lookup history 33 = some ⟨33, 32, [32, 1, 3, 5, 15]⟩
- theorem selected_0_returns : ∃ record, record.id = 33 ∧ record.head = 32 ∧ StableProvenance.lookup history 33 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_1 : activeCurrent 34 = some 35
- theorem selected_1_exact : StableProvenance.lookup history 35 = some ⟨35, 34, [34, 9]⟩
- theorem selected_1_returns : ∃ record, record.id = 35 ∧ record.head = 34 ∧ StableProvenance.lookup history 35 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_2 : activeCurrent 36 = some 37
- theorem selected_2_exact : StableProvenance.lookup history 37 = some ⟨37, 36, [36, 11, 13]⟩
- theorem selected_2_returns : ∃ record, record.id = 37 ∧ record.head = 36 ∧ StableProvenance.lookup history 37 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_3 : activeCurrent 38 = some 39
- theorem selected_3_exact : StableProvenance.lookup history 39 = some ⟨39, 38, [38, 33, 5]⟩
- theorem selected_3_returns : ∃ record, record.id = 39 ∧ record.head = 38 ∧ StableProvenance.lookup history 39 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_4 : activeCurrent 40 = some 41
- theorem selected_4_exact : StableProvenance.lookup history 41 = some ⟨41, 40, [40, 33, 7]⟩
- theorem selected_4_returns : ∃ record, record.id = 41 ∧ record.head = 40 ∧ StableProvenance.lookup history 41 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_5 : activeCurrent 42 = some 43
- theorem selected_5_exact : StableProvenance.lookup history 43 = some ⟨43, 42, [42, 33, 1]⟩
- theorem selected_5_returns : ∃ record, record.id = 43 ∧ record.head = 42 ∧ StableProvenance.lookup history 43 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_6 : activeCurrent 44 = some 45
- theorem selected_6_exact : StableProvenance.lookup history 45 = some ⟨45, 44, [44, 37, 11]⟩
- theorem selected_6_returns : ∃ record, record.id = 45 ∧ record.head = 44 ∧ StableProvenance.lookup history 45 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_7 : activeCurrent 46 = some 47
- theorem selected_7_exact : StableProvenance.lookup history 47 = some ⟨47, 46, [46, 37, 13]⟩
- theorem selected_7_returns : ∃ record, record.id = 47 ∧ record.head = 46 ∧ StableProvenance.lookup history 47 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_8 : activeCurrent 48 = some 49
- theorem selected_8_exact : StableProvenance.lookup history 49 = some ⟨49, 48, [48, 33, 3]⟩
- theorem selected_8_returns : ∃ record, record.id = 49 ∧ record.head = 48 ∧ StableProvenance.lookup history 49 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_9 : activeCurrent 50 = some 51
- theorem selected_9_exact : StableProvenance.lookup history 51 = some ⟨51, 50, [50, 35, 9]⟩
- theorem selected_9_returns : ∃ record, record.id = 51 ∧ record.head = 50 ∧ StableProvenance.lookup history 51 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_10 : activeCurrent 52 = some 53
- theorem selected_10_exact : StableProvenance.lookup history 53 = some ⟨53, 52, [52, 33, 15]⟩
- theorem selected_10_returns : ∃ record, record.id = 53 ∧ record.head = 52 ∧ StableProvenance.lookup history 53 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvena...
- theorem selected_11 : activeCurrent 54 = some 55
- theorem selected_11_exact : StableProvenance.lookup history 55 = some ⟨55, 54, [54, 33, 17]⟩
- theorem selected_11_returns : ∃ record, record.id = 55 ∧ record.head = 54 ∧ StableProvenance.lookup history 55 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvena...
- theorem selected_12 : activeCurrent 56 = some 57
- theorem selected_12_exact : StableProvenance.lookup history 57 = some ⟨57, 56, [56, 33, 19]⟩
- theorem selected_12_returns : ∃ record, record.id = 57 ∧ record.head = 56 ∧ StableProvenance.lookup history 57 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvena...
- theorem selected_13 : activeCurrent 58 = some 59
- theorem selected_13_exact : StableProvenance.lookup history 59 = some ⟨59, 58, [58, 21]⟩
- theorem selected_13_returns : ∃ record, record.id = 59 ∧ record.head = 58 ∧ StableProvenance.lookup history 59 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvena...
- theorem selected_14 : activeCurrent 60 = some 61
- theorem selected_14_exact : StableProvenance.lookup history 61 = some ⟨61, 60, [60, 23]⟩
- theorem selected_14_returns : ∃ record, record.id = 61 ∧ record.head = 60 ∧ StableProvenance.lookup history 61 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvena...
- theorem selected_15 : activeCurrent 62 = some 63
- theorem selected_15_exact : StableProvenance.lookup history 63 = some ⟨63, 62, [62, 39, 41, 53, 55, 27, 29]⟩
- theorem selected_15_returns : ∃ record, record.id = 63 ∧ record.head = 62 ∧ StableProvenance.lookup history 63 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvena...
- theorem selected_16 : activeCurrent 64 = some 65
- theorem selected_16_exact : StableProvenance.lookup history 65 = some ⟨65, 64, [64, 63, 39, 41]⟩
- theorem selected_16_returns : ∃ record, record.id = 65 ∧ record.head = 64 ∧ StableProvenance.lookup history 65 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvena...
- theorem selected_17 : activeCurrent 66 = some 67
- theorem selected_17_exact : StableProvenance.lookup history 67 = some ⟨67, 66, [66, 43, 49, 53, 55, 25]⟩
- theorem selected_17_returns : ∃ record, record.id = 67 ∧ record.head = 66 ∧ StableProvenance.lookup history 67 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvena...
- theorem selected_18 : activeCurrent 68 = some 69
- theorem selected_18_exact : StableProvenance.lookup history 69 = some ⟨69, 68, [68, 67, 43, 49]⟩
- theorem selected_18_returns : ∃ record, record.id = 69 ∧ record.head = 68 ∧ StableProvenance.lookup history 69 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvena...
- theorem selected_19 : activeCurrent 70 = some 71
- theorem selected_19_exact : StableProvenance.lookup history 71 = some ⟨71, 70, [70, 51, 31]⟩
- theorem selected_19_returns : ∃ record, record.id = 71 ∧ record.head = 70 ∧ StableProvenance.lookup history 71 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvena...
- theorem selected_20 : activeCurrent 72 = some 73
- theorem selected_20_exact : StableProvenance.lookup history 73 = some ⟨73, 72, [72, 71, 51]⟩
- theorem selected_20_returns : ∃ record, record.id = 73 ∧ record.head = 72 ∧ StableProvenance.lookup history 73 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvena...
- theorem selected_21 : activeCurrent 74 = some 75
- theorem selected_21_exact : StableProvenance.lookup history 75 = some ⟨75, 74, [74, 45, 47]⟩
- theorem selected_21_returns : ∃ record, record.id = 75 ∧ record.head = 74 ∧ StableProvenance.lookup history 75 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvena...
- theorem selected_22 : activeCurrent 76 = some 77
- theorem selected_22_exact : StableProvenance.lookup history 77 = some ⟨77, 76, [76, 75, 45, 47]⟩
- theorem selected_22_returns : ∃ record, record.id = 77 ∧ record.head = 76 ∧ StableProvenance.lookup history 77 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvena...
- theorem selected_23 : activeCurrent 78 = some 79
- theorem selected_23_exact : StableProvenance.lookup history 79 = some ⟨79, 78, [78, 25, 69]⟩
- theorem selected_23_returns : ∃ record, record.id = 79 ∧ record.head = 78 ∧ StableProvenance.lookup history 79 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvena...
- theorem selected_24 : activeCurrent 80 = some 82
- theorem selected_24_exact : StableProvenance.lookup history 82 = some ⟨82, 80, [80, 27, 81, 65, 23]⟩
- theorem selected_24_returns : ∃ record, record.id = 82 ∧ record.head = 80 ∧ StableProvenance.lookup history 82 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvena...
- theorem selected_25 : activeCurrent 83 = some 85
- theorem selected_25_exact : StableProvenance.lookup history 85 = some ⟨85, 83, [83, 29, 84, 65, 23]⟩
- theorem selected_25_returns : ∃ record, record.id = 85 ∧ record.head = 83 ∧ StableProvenance.lookup history 85 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvena...
- theorem selected_26 : activeCurrent 86 = some 87
- theorem selected_26_exact : StableProvenance.lookup history 87 = some ⟨87, 86, [86, 31, 73]⟩
- theorem selected_26_returns : ∃ record, record.id = 87 ∧ record.head = 86 ∧ StableProvenance.lookup history 87 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvena...
- theorem selected_27 : activeCurrent 88 = some 89
- theorem selected_27_exact : StableProvenance.lookup history 89 = some ⟨89, 88, [88, 1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49, 51, 53, 55, 57, 59...
- theorem selected_27_returns : ∃ record, record.id = 89 ∧ record.head = 88 ∧ StableProvenance.lookup history 89 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvena...

## examples/witnesses/receipts/ProvenanceReceipt2.lean (25 declarations)

- theorem delta_checked : StableProvenance.check 90 delta = true
- theorem history_length : history.length = 98
- theorem certified : StableProvenance.check 0 history = true
- theorem lookup_indexed (id : Nat) : StableProvenance.lookup history id = indexed id
- theorem selections_checked : ProvenanceReceipt0.selectionCheck indexed selection_delta = true
- theorem valid : StableProvenance.Valid state
- theorem current_indexed (head : Nat) : StableProvenance.current state.revisions head = currentIndex head
- theorem active_checked : ActiveSelection.check indexed active_delta = true
- theorem active_valid : ActiveSelection.Valid history activeCurrent
- theorem provenance : ∀ record ∈ history, StableProvenance.lookup history record.id = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenance.auditHead record) = true...
- theorem selected_0 : activeCurrent 70 = some 94
- theorem selected_0_exact : StableProvenance.lookup history 94 = some ⟨94, 70, [70, 51, 93, 31]⟩
- theorem selected_0_returns : ∃ record, record.id = 94 ∧ record.head = 70 ∧ StableProvenance.lookup history 94 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_1 : activeCurrent 72 = some 95
- theorem selected_1_exact : StableProvenance.lookup history 95 = some ⟨95, 72, [72, 94, 51, 93]⟩
- theorem selected_1_returns : ∃ record, record.id = 95 ∧ record.head = 72 ∧ StableProvenance.lookup history 95 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_2 : activeCurrent 86 = some 96
- theorem selected_2_exact : StableProvenance.lookup history 96 = some ⟨96, 86, [86, 31, 95]⟩
- theorem selected_2_returns : ∃ record, record.id = 96 ∧ record.head = 86 ∧ StableProvenance.lookup history 96 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_3 : activeCurrent 88 = some 97
- theorem selected_3_exact : StableProvenance.lookup history 97 = some ⟨97, 88, [88, 89, 91, 93, 94, 95, 96]⟩
- theorem selected_3_returns : ∃ record, record.id = 97 ∧ record.head = 88 ∧ StableProvenance.lookup history 97 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_4 : activeCurrent 92 = some 93
- theorem selected_4_exact : StableProvenance.lookup history 93 = some ⟨93, 92, [92, 35, 91]⟩
- theorem selected_4_returns : ∃ record, record.id = 93 ∧ record.head = 92 ∧ StableProvenance.lookup history 93 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...

## examples/witnesses/receipts/ProvenanceReceipt3.lean (37 declarations)

- theorem delta_checked : StableProvenance.check 98 delta = true
- theorem history_length : history.length = 112
- theorem certified : StableProvenance.check 0 history = true
- theorem lookup_indexed (id : Nat) : StableProvenance.lookup history id = indexed id
- theorem selections_checked : ProvenanceReceipt0.selectionCheck indexed selection_delta = true
- theorem valid : StableProvenance.Valid state
- theorem current_indexed (head : Nat) : StableProvenance.current state.revisions head = currentIndex head
- theorem active_checked : ActiveSelection.check indexed active_delta = true
- theorem active_valid : ActiveSelection.Valid history activeCurrent
- theorem provenance : ∀ record ∈ history, StableProvenance.lookup history record.id = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenance.auditHead record) = true...
- theorem selected_0 : activeCurrent 36 = some 100
- theorem selected_0_exact : StableProvenance.lookup history 100 = some ⟨100, 36, [36, 11, 13, 99]⟩
- theorem selected_0_returns : ∃ record, record.id = 100 ∧ record.head = 36 ∧ StableProvenance.lookup history 100 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProven...
- theorem selected_1 : activeCurrent 44 = some 101
- theorem selected_1_exact : StableProvenance.lookup history 101 = some ⟨101, 44, [44, 100, 11]⟩
- theorem selected_1_returns : ∃ record, record.id = 101 ∧ record.head = 44 ∧ StableProvenance.lookup history 101 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProven...
- theorem selected_2 : activeCurrent 46 = some 102
- theorem selected_2_exact : StableProvenance.lookup history 102 = some ⟨102, 46, [46, 100, 13]⟩
- theorem selected_2_returns : ∃ record, record.id = 102 ∧ record.head = 46 ∧ StableProvenance.lookup history 102 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProven...
- theorem selected_3 : activeCurrent 74 = some 105
- theorem selected_3_exact : StableProvenance.lookup history 105 = some ⟨105, 74, [74, 101, 102]⟩
- theorem selected_3_returns : ∃ record, record.id = 105 ∧ record.head = 74 ∧ StableProvenance.lookup history 105 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProven...
- theorem selected_4 : activeCurrent 76 = some 106
- theorem selected_4_exact : StableProvenance.lookup history 106 = some ⟨106, 76, [76, 105, 101, 102]⟩
- theorem selected_4_returns : ∃ record, record.id = 106 ∧ record.head = 76 ∧ StableProvenance.lookup history 106 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProven...
- theorem selected_5 : activeCurrent 88 = some 111
- theorem selected_5_exact : StableProvenance.lookup history 111 = some ⟨111, 88, [88, 97, 99, 100, 101, 102, 104, 105, 106, 108, 110]⟩
- theorem selected_5_returns : ∃ record, record.id = 111 ∧ record.head = 88 ∧ StableProvenance.lookup history 111 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProven...
- theorem selected_6 : activeCurrent 103 = some 104
- theorem selected_6_exact : StableProvenance.lookup history 104 = some ⟨104, 103, [103, 100, 99]⟩
- theorem selected_6_returns : ∃ record, record.id = 104 ∧ record.head = 103 ∧ StableProvenance.lookup history 104 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProve...
- theorem selected_7 : activeCurrent 107 = some 108
- theorem selected_7_exact : StableProvenance.lookup history 108 = some ⟨108, 107, [107, 104]⟩
- theorem selected_7_returns : ∃ record, record.id = 108 ∧ record.head = 107 ∧ StableProvenance.lookup history 108 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProve...
- theorem selected_8 : activeCurrent 109 = some 110
- theorem selected_8_exact : StableProvenance.lookup history 110 = some ⟨110, 109, [109, 108, 104]⟩
- theorem selected_8_returns : ∃ record, record.id = 110 ∧ record.head = 109 ∧ StableProvenance.lookup history 110 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProve...

## examples/witnesses/receipts/ProvenanceReceipt4.lean (22 declarations)

- theorem delta_checked : StableProvenance.check 112 delta = true
- theorem history_length : history.length = 119
- theorem certified : StableProvenance.check 0 history = true
- theorem lookup_indexed (id : Nat) : StableProvenance.lookup history id = indexed id
- theorem selections_checked : ProvenanceReceipt0.selectionCheck indexed selection_delta = true
- theorem valid : StableProvenance.Valid state
- theorem current_indexed (head : Nat) : StableProvenance.current state.revisions head = currentIndex head
- theorem active_checked : ActiveSelection.check indexed active_delta = true
- theorem active_valid : ActiveSelection.Valid history activeCurrent
- theorem provenance : ∀ record ∈ history, StableProvenance.lookup history record.id = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenance.auditHead record) = true...
- theorem selected_0 : activeCurrent 80 = some 116
- theorem selected_0_exact : StableProvenance.lookup history 116 = some ⟨116, 80, [80, 27, 81, 65, 113]⟩
- theorem selected_0_returns : ∃ record, record.id = 116 ∧ record.head = 80 ∧ StableProvenance.lookup history 116 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProven...
- theorem selected_1 : activeCurrent 83 = some 117
- theorem selected_1_exact : StableProvenance.lookup history 117 = some ⟨117, 83, [83, 29, 84, 65, 113]⟩
- theorem selected_1_returns : ∃ record, record.id = 117 ∧ record.head = 83 ∧ StableProvenance.lookup history 117 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProven...
- theorem selected_2 : activeCurrent 88 = some 118
- theorem selected_2_exact : StableProvenance.lookup history 118 = some ⟨118, 88, [88, 111, 113, 115, 116, 117]⟩
- theorem selected_2_returns : ∃ record, record.id = 118 ∧ record.head = 88 ∧ StableProvenance.lookup history 118 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProven...
- theorem selected_3 : activeCurrent 114 = some 115
- theorem selected_3_exact : StableProvenance.lookup history 115 = some ⟨115, 114, [114, 113]⟩
- theorem selected_3_returns : ∃ record, record.id = 115 ∧ record.head = 114 ∧ StableProvenance.lookup history 115 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProve...

## examples/witnesses/receipts/ProvenanceReceipt5.lean (48 declarations)

- theorem delta_checked : StableProvenance.check 119 delta = true
- theorem history_length : history.length = 119
- theorem certified : StableProvenance.check 0 history = true
- theorem lookup_indexed (id : Nat) : StableProvenance.lookup history id = indexed id
- theorem selections_checked : ProvenanceReceipt0.selectionCheck indexed selection_delta = true
- theorem valid : StableProvenance.Valid state
- theorem current_indexed (head : Nat) : StableProvenance.current state.revisions head = currentIndex head
- theorem active_checked : ActiveSelection.check indexed active_delta = true
- theorem active_valid : ActiveSelection.Valid history activeCurrent
- theorem provenance : ∀ record ∈ history, StableProvenance.lookup history record.id = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenance.auditHead record) = true...
- theorem selected_0 : activeCurrent 36 = some 37
- theorem selected_0_exact : StableProvenance.lookup history 37 = some ⟨37, 36, [36, 11, 13]⟩
- theorem selected_0_returns : ∃ record, record.id = 37 ∧ record.head = 36 ∧ StableProvenance.lookup history 37 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_1 : activeCurrent 44 = some 45
- theorem selected_1_exact : StableProvenance.lookup history 45 = some ⟨45, 44, [44, 37, 11]⟩
- theorem selected_1_returns : ∃ record, record.id = 45 ∧ record.head = 44 ∧ StableProvenance.lookup history 45 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_2 : activeCurrent 46 = some 47
- theorem selected_2_exact : StableProvenance.lookup history 47 = some ⟨47, 46, [46, 37, 13]⟩
- theorem selected_2_returns : ∃ record, record.id = 47 ∧ record.head = 46 ∧ StableProvenance.lookup history 47 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_3 : activeCurrent 70 = some 71
- theorem selected_3_exact : StableProvenance.lookup history 71 = some ⟨71, 70, [70, 51, 31]⟩
- theorem selected_3_returns : ∃ record, record.id = 71 ∧ record.head = 70 ∧ StableProvenance.lookup history 71 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_4 : activeCurrent 72 = some 73
- theorem selected_4_exact : StableProvenance.lookup history 73 = some ⟨73, 72, [72, 71, 51]⟩
- theorem selected_4_returns : ∃ record, record.id = 73 ∧ record.head = 72 ∧ StableProvenance.lookup history 73 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_5 : activeCurrent 74 = some 75
- theorem selected_5_exact : StableProvenance.lookup history 75 = some ⟨75, 74, [74, 45, 47]⟩
- theorem selected_5_returns : ∃ record, record.id = 75 ∧ record.head = 74 ∧ StableProvenance.lookup history 75 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_6 : activeCurrent 76 = some 77
- theorem selected_6_exact : StableProvenance.lookup history 77 = some ⟨77, 76, [76, 75, 45, 47]⟩
- theorem selected_6_returns : ∃ record, record.id = 77 ∧ record.head = 76 ∧ StableProvenance.lookup history 77 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_7 : activeCurrent 80 = some 82
- theorem selected_7_exact : StableProvenance.lookup history 82 = some ⟨82, 80, [80, 27, 81, 65, 23]⟩
- theorem selected_7_returns : ∃ record, record.id = 82 ∧ record.head = 80 ∧ StableProvenance.lookup history 82 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_8 : activeCurrent 83 = some 85
- theorem selected_8_exact : StableProvenance.lookup history 85 = some ⟨85, 83, [83, 29, 84, 65, 23]⟩
- theorem selected_8_returns : ∃ record, record.id = 85 ∧ record.head = 83 ∧ StableProvenance.lookup history 85 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_9 : activeCurrent 86 = some 87
- theorem selected_9_exact : StableProvenance.lookup history 87 = some ⟨87, 86, [86, 31, 73]⟩
- theorem selected_9_returns : ∃ record, record.id = 87 ∧ record.head = 86 ∧ StableProvenance.lookup history 87 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvenan...
- theorem selected_10 : activeCurrent 88 = some 89
- theorem selected_10_exact : StableProvenance.lookup history 89 = some ⟨89, 88, [88, 1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49, 51, 53, 55, 57, 59...
- theorem selected_10_returns : ∃ record, record.id = 89 ∧ record.head = 88 ∧ StableProvenance.lookup history 89 = some record ∧ (Traceability.fold StableProvenance.lift history).nodes (StableProvena...
- theorem removed_0 : activeCurrent 92 = none
- theorem removed_1 : activeCurrent 103 = none
- theorem removed_2 : activeCurrent 107 = none
- theorem removed_3 : activeCurrent 109 = none
- theorem removed_4 : activeCurrent 114 = none

## proof/ActiveSelection.lean (14 declarations)

- theorem empty_valid {history : List StableProvenance.Record} : Valid history empty
- theorem empty_index_sound (id : Nat) : StableProvenance.lookup [] id = emptyIndex id
- theorem checkPatch_selected {index : Index} {patch : Patch} {target : Nat} (selected : patch.target = some target) (accepted : checkPatch index patch = true) : ∃ record, index target = some record ...
- theorem update_same (current : Current) (patch : Patch) : update current patch patch.head = patch.target
- theorem update_other (current : Current) (patch : Patch) {head : Nat} (different : head ≠ patch.head) : update current patch head = current head
- theorem apply_append (current : Current) (before after : List Patch) : apply current (before ++ after) = apply (apply current before) after
- theorem last_patch_wins (current : Current) (before : List Patch) (patch : Patch) : apply current (before ++ [patch]) patch.head = patch.target
- theorem remove_current (current : Current) (head : Nat) : apply current [⟨head, none⟩] head = none
- theorem update_valid {history : List StableProvenance.Record} {current : Current} {index : Index} {patch : Patch} (prior : Valid history current) (index_sound : ∀ id, StableProvenance.lookup histor...
- theorem apply_valid {history : List StableProvenance.Record} {current : Current} {index : Index} {patches : List Patch} (prior : Valid history current) (index_sound : ∀ id, StableProvenance.lookup ...
- theorem overlay_valid {before after : List StableProvenance.Record} {current : Current} {index : Index} {patches : List Patch} (prior : Valid before current) (retained : ∀ id record, StableProvenan...
- theorem overlay_extension_valid {before suffix : List StableProvenance.Record} {current : Current} {index : Index} {patches : List Patch} (prior : Valid before current) (index_sound : ∀ id, StableP...
- theorem checked_extension {before suffix : List StableProvenance.Record} {current : Current} {index : Index} {base : Nat} {patches : List Patch} (history_checked : StableProvenance.check 0 before =...
- theorem returns {history : List StableProvenance.Record} {current : Current} (history_checked : StableProvenance.check 0 history = true) (valid : Valid history current) {head target : Nat} (selecte...

## proof/ActiveSelectionControls.lean (10 declarations)

- theorem before_index_sound : ∀ id, StableProvenance.lookup before id = beforeIndex id
- theorem initial_active_view_is_derived : Valid before initial
- theorem changed_head_extension_is_derived : StableProvenance.check 0 history = true ∧ Valid history changed ∧ ∀ id, StableProvenance.lookup history id = afterIndex id
- theorem removal_preserves_independent_binding_and_history : apply changed [⟨10, none⟩] 10 = none ∧ apply changed [⟨10, none⟩] 20 = some 1 ∧ StableProvenance.lookup history 2 = some revised ∧ (Trace...
- theorem older_record_can_be_reselected : check afterIndex [⟨10, some 0⟩] = true ∧ apply changed [⟨10, some 0⟩] 10 = some 0 ∧ apply changed [⟨10, some 0⟩] 20 = some 1 ∧ StableProvenance.lookup histo...
- theorem wrong_head_and_absent_target_are_refused : check afterIndex [⟨10, some 1⟩] = false ∧ check afterIndex [⟨10, some 99⟩] = false
- theorem removals_need_no_record_query : check emptyIndex [⟨10, none⟩, ⟨20, none⟩] = true ∧ apply changed [⟨10, none⟩, ⟨20, none⟩] 10 = none ∧ apply changed [⟨10, none⟩, ⟨20, none⟩] 20 = none
- theorem unchanged_independent_binding_returns_its_record : ∃ record, record.id = 1 ∧ record.head = 20 ∧ StableProvenance.lookup history 1 = some record ∧ (Traceability.fold StableProvenance.lift hi...
- theorem old_index_entries_survive_extension : afterIndex 0 = beforeIndex 0 ∧ afterIndex 1 = beforeIndex 1 ∧ afterIndex 2 = some revised ∧ afterIndex 3 = none
- theorem invented_index_target_has_no_index_certificate : check forgedIndex [⟨10, some 99⟩] = true ∧ ¬ (∀ id, StableProvenance.lookup history id = forgedIndex id)

## proof/Controls.lean (12 declarations)

- theorem count_once : countfold [0] 0 = 1
- theorem count_twice : countfold ([0] ++ [0]) 0 = 2
- theorem count_claim_fails : ¬ (∀ l : List Nat, countfold (l ++ l) = countfold l)
- theorem swap_same_set : ∀ x : Nat, x ∈ [0, 1] ↔ x ∈ [1, 0]
- theorem first_claim_fails : ¬ (∀ l₁ l₂ : List Nat, (∀ x, x ∈ l₁ ↔ x ∈ l₂) → firstfold ownlift l₁ = firstfold ownlift l₂)
- theorem prem_differ : fullprem ≠ noprem
- theorem grain_absent : (fold grainlift [0]).edges noprem = false
- theorem grain_coarse_present : ∃ d', (fold grainlift [0]).edges d' = true ∧ d'.head = noprem.head
- theorem grain_claim_fails : ¬ (∀ d : Derivation Nat, (∃ d', (fold grainlift [0]).edges d' = true ∧ d'.head = d.head) → (fold grainlift [0]).edges d = true)
- theorem residue_survivor_absent : (fold ownlift ([0, 1].filter (fun e => decide (e = 1)))).nodes 0 = false
- theorem residue_present : (residuefold ownlift (fun e => decide (e = 1)) [0, 1]).nodes 0 = true
- theorem residue_claim_fails : residuefold ownlift (fun e => decide (e = 1)) [0, 1] ≠ fold ownlift ([0, 1].filter (fun e => decide (e = 1)))

## proof/Environment.lean (30 declarations)

- theorem compatible_exact (left right : Support) : compatible left right = true ↔ ∀ first ∈ left, ∀ second ∈ right, first.1 = second.1 → first.2 = second.2
- theorem mem_appendNew (binding added : String × Int) (support : Support) : binding ∈ appendNew support added ↔ binding ∈ support ∨ binding = added
- theorem mem_unite (binding : String × Int) (left right : Support) : binding ∈ unite left right ↔ binding ∈ left ∨ binding ∈ right
- theorem unite_no_new (left right : Support) (included : ∀ binding ∈ right, binding ∈ left) : unite left right = left
- theorem merge_spec {left right result : Support} (accepted : merge left right = some result) : compatible left right = true ∧ result = unite left right
- theorem merge_members {left right result : Support} (accepted : merge left right = some result) (binding : String × Int) : binding ∈ result ↔ binding ∈ left ∨ binding ∈ right
- theorem merge_consistent {left right result : Support} (left_valid : Consistent left) (right_valid : Consistent right) (accepted : merge left right = some result) : Consistent result
- theorem merge_matches {left right result : Support} (accepted : merge left right = some result) (env : Pipeline.Environment) : Matches result env ↔ Matches left env ∧ Matches right env
- theorem matches_compatible {left right : Support} {env : Pipeline.Environment} (first : Matches left env) (second : Matches right env) : compatible left right = true
- theorem merge_complete {left right : Support} {env : Pipeline.Environment} (first : Matches left env) (second : Matches right env) : ∃ result, merge left right = some result ∧ Matches result env
- theorem merge_self (support : Support) (valid : Consistent support) : merge support support = some support
- theorem environment_matches {support : Support} (valid : Consistent support) : Matches support (environment support)
- theorem checkMatches_exact (support : Support) (env : Pipeline.Environment) : checkMatches support env = true ↔ Matches support env
- theorem literal_certificate {value : Int} {code : List Pipeline.Instruction} : Certificate (.literal value code) []
- theorem input_certificate {name : String} {captured : Int} {code : List Pipeline.Instruction} : Certificate (.input name captured code) [(name, captured)]
- theorem add_certificate {left right : Tree} {left_support right_support result : Support} {code : List Pipeline.Instruction} (first : Certificate left left_support) (second : Certificate right righ...
- theorem mul_certificate {left right : Tree} {left_support right_support result : Support} {code : List Pipeline.Instruction} (first : Certificate left left_support) (second : Certificate right righ...
- theorem neg_certificate {child : Tree} {support : Support} {code : List Pipeline.Instruction} (prior : Certificate child support) : Certificate (.neg child code) support
- theorem certificate_matches {tree : Tree} {support : Support} (certificate : Certificate tree support) : Matches support (environment support)
- theorem certificate_agrees {tree : Tree} {support : Support} (certificate : Certificate tree support) : Agrees (environment support) tree
- theorem global_correct {tree : Tree} {support : Support} {result : Int} (certificate : Certificate tree support) (correct : Correct tree result) : globalSource (environment support) tree = result ∧...
- theorem checked_result {env : Pipeline.Environment} {tree : Tree} {support : Support} {result : Int} (certificate : Certificate tree support) (checked : checkMatches support env = true) (correct : ...
- theorem check_sound {tree : Tree} {support : Support} (accepted : check tree = some support) : Certificate tree support
- theorem check_complete {env : Pipeline.Environment} {tree : Tree} (consistent : Agrees env tree) : ∃ support, check tree = some support ∧ Matches support env
- theorem check_accepts_iff (tree : Tree) : (∃ support, check tree = some support) ↔ ∃ env, Agrees env tree
- theorem check_rejects_iff (tree : Tree) : check tree = none ↔ ¬ ∃ env, Agrees env tree
- theorem matches_frame {support : Support} {before after : Pipeline.Environment} (matched : Matches support before) (unchanged : EqualOn support before after) : Matches support after
- theorem framed_result {tree : Tree} {support : Support} {result : Int} {before after : Pipeline.Environment} (certificate : Certificate tree support) (checked : checkMatches support before = true) ...
- theorem update_outside_support {support : Support} (env : Pipeline.Environment) (name : String) (value : Int) (absent : ∀ binding ∈ support, binding.1 ≠ name) : EqualOn support env (update env name...
- theorem outside_edit_reuses_result {tree : Tree} {support : Support} {result : Int} {env : Pipeline.Environment} (certificate : Certificate tree support) (checked : checkMatches support env = true)...

## proof/EnvironmentControls.lean (16 declarations)

- theorem conflicting_capture_merge_is_refused : merge [("x", 1)] [("x", 2)] = none
- theorem conflicting_capture_tree_is_refused : check conflictingCaptures = none
- theorem conflicting_capture_support_cannot_be_forged (support : Support) : ¬ Certificate conflictingCaptures support
- theorem dropping_the_conflict_is_not_an_accepted_merge : merge [("x", 1)] [("x", 2)] ≠ some [("x", 1)]
- theorem both_parent_supports_are_certified : Certificate twoInputs bothInputs
- theorem both_parent_values_are_correct : Correct twoInputs 3
- theorem both_parent_values_have_one_global_environment : globalSource (environment bothInputs) twoInputs = 3 ∧ target twoInputs = some 3
- theorem dropping_the_right_parent_support_is_refused : ¬ Certificate twoInputs [("x", 1)]
- theorem erasing_all_input_support_is_refused : ¬ Certificate capturedOne []
- theorem repeated_capture_support_is_shared : check repeatedInput = some [("x", 1)]
- theorem repeated_capture_still_contributes_twice : globalSource (environment [("x", 1)]) repeatedInput = 2 ∧ target repeatedInput = some 2
- theorem merge_order_is_left_then_new_right_bindings : merge [("x", 1), ("y", 2)] [("y", 2), ("z", 3)] = some [("x", 1), ("y", 2), ("z", 3)]
- theorem changed_referenced_input_is_not_current : checkMatches bothInputs (update (environment bothInputs) "y" 9) = false
- theorem unchanged_support_accepts_an_unrelated_edit : checkMatches bothInputs (update (environment bothInputs) "outside" 99) = true
- theorem unrelated_edit_reuses_the_existing_result : globalSource (update (environment bothInputs) "outside" 99) twoInputs = 3 ∧ target twoInputs = some 3
- theorem a_changed_referenced_input_changes_the_global_source : globalSource (update (environment bothInputs) "y" 9) twoInputs = 10 ∧ target twoInputs = some 3

## proof/Evaluation.lean (7 declarations)

- theorem literal_correct {value result : Int} {code : List Instruction} (checked : code = compile (.literal value)) (computed : value = result) : Correct (.literal value code) result
- theorem input_correct {name : String} {captured result : Int} {code : List Instruction} (checked : code = compile (.input name)) (computed : captured = result) : Correct (.input name captured code)...
- theorem add_correct {left right : Tree} {a b result : Int} {code : List Instruction} (left_correct : Correct left a) (right_correct : Correct right b) (checked : code = compile .add) (computed : a ...
- theorem mul_correct {left right : Tree} {a b result : Int} {code : List Instruction} (left_correct : Correct left a) (right_correct : Correct right b) (checked : code = compile .mul) (computed : a ...
- theorem neg_correct {child : Tree} {value result : Int} {code : List Instruction} (child_correct : Correct child value) (checked : code = compile .neg) (computed : -value = result) : Correct (.neg ...
- theorem correct_unique_value {tree : Tree} {first second : Int} (first_correct : Correct tree first) (second_correct : Correct tree second) : first = second
- theorem agrees_correct {env : Environment} {tree : Tree} {result : Int} (consistent : Agrees env tree) (correct : Correct tree result) : globalSource env tree = result ∧ target tree = some result

## proof/EvaluationControls.lean (3 declarations)

- theorem conflicting_captures_have_captured_correctness : Correct conflictingCaptures 3
- theorem conflicting_captures_have_no_global_environment : ∀ env : Pipeline.Environment, ¬ Agrees env conflictingCaptures
- theorem fabricated_captured_value_is_refused : ¬ Correct conflictingCaptures 999

## proof/Families.lean (15 declarations)

- theorem checked_component_correct {component : Component} (accepted : checked component = true) (env : Environment) : ∃ value, sourceComponent env component = some value ∧ targetComponent env compo...
- theorem independent_tuple_correct {components : List Component} (accepted : ∀ component ∈ components, checked component = true) (env : Environment) : ∃ values, sourceTuple env components = some val...
- theorem flatMap_constant_length {α β : Type} (items : List α) (f : α → List β) (count : Nat) (lengths : ∀ item ∈ items, (f item).length = count) : (items.flatMap f).length = items.length * count
- theorem assignment_count_exact {α : Type} (factors : List (List α)) : (assignments factors).length = assignmentCount factors
- theorem selected_length {α : Type} {factors : List (List α)} {selected : List α} (member : selected ∈ assignments factors) : selected.length = factors.length
- theorem selected_member {α : Type} {factors : List (List α)} {selected : List α} (selection : selected ∈ assignments factors) {item : α} (member : item ∈ selected) : ∃ alternatives ∈ factors, item ...
- theorem every_selection_correct {factors : List (List Component)} (accepted : ∀ alternatives ∈ factors, ∀ component ∈ alternatives, checked component = true) {selected : List Component} (selection ...
- theorem repeated_factor_count {α : Type} (alternatives : List α) (count : Nat) : assignmentCount (List.replicate count alternatives) = alternatives.length ^ count
- theorem binary_assignment_count {α : Type} (left right : α) (count : Nat) : (assignments (List.replicate count [left, right])).length = 2 ^ count
- theorem binary_stored_references {α : Type} (left right : α) (count : Nat) : storedReferences (List.replicate count [left, right]) = 2 * count
- theorem binaryTuples_assignments (count : Nat) : binaryTuples count = assignments (List.replicate count [false, true])
- theorem prefix_preserves_nodup {α : Type} (item : α) {tuples : List (List α)} (distinct : tuples.Nodup) : (tuples.map (item :: ·)).Nodup
- theorem binaryTuples_nodup (count : Nat) : (binaryTuples count).Nodup
- theorem binary_compact_distinct (count : Nat) : (binaryTuples count).Nodup ∧ (binaryTuples count).length = 2 ^ count ∧ storedReferences (List.replicate count [false, true]) = 2 * count
- theorem binary_component_family_correct (left right : Component) (leftChecked : checked left = true) (rightChecked : checked right = true) (count : Nat) : (assignments (List.replicate count [left, ...

## proof/HeadedReturn.lean (8 declarations)

- theorem returns_headed {Node Ev : Type} (lift : Ev → Graph Node) (headed : Headed lift) {l : List Ev} {n : Node} (witnessed : (fold lift l).nodes n = true) : ∃ d, (fold lift l).edges d = true ∧ d.h...
- theorem head_witnessed {Node Ev : Type} (lift : Ev → Graph Node) (closed : Closed lift) {l : List Ev} {d : Derivation Node} (present : (fold lift l).edges d = true) : (fold lift l).nodes d.head = true
- theorem returns_headed_iff {Node Ev : Type} (lift : Ev → Graph Node) (headed : Headed lift) (closed : Closed lift) {l : List Ev} {n : Node} : (fold lift l).nodes n = true ↔ ∃ d, (fold lift l).edges...
- theorem returned_premises_witnessed {Node Ev : Type} (lift : Ev → Graph Node) (grounded : Grounded lift) {l : List Ev} {d : Derivation Node} {m : Node} (present : (fold lift l).edges d = true) (pre...
- theorem headed_iff_singleton {Node Ev : Type} (lift : Ev → Graph Node) : Headed lift ↔ ∀ e n, (fold lift [e]).nodes n = true → ∃ d, (fold lift [e]).edges d = true ∧ d.head = n
- theorem unique_iff_contributed_unique {Node Ev : Type} (lift : Ev → Graph Node) {l : List Ev} : (∀ d d' : Derivation Node, (fold lift l).edges d = true → (fold lift l).edges d' = true → d.head = d'...
- theorem recordLift_headed {Node Ev : Type} [DecidableEq Node] [DecidableEq (Derivation Node)] (record : Ev → Derivation Node) : Headed (recordLift record)
- theorem recordLift_closed {Node Ev : Type} [DecidableEq Node] [DecidableEq (Derivation Node)] (record : Ev → Derivation Node) : Closed (recordLift record)

## proof/HeadedReturnControls.lean (15 declarations)

- theorem nodeOnly_not_headed : ¬ Headed ReturnControls.nodeOnly
- theorem edgeOnly_not_closed : ¬ Closed ReturnControls.edgeOnly
- theorem headlift_headed : Headed headlift
- theorem headlift_closed : Closed headlift
- theorem headlift_returns : ∃ d, (fold headlift [0, 1]).edges d = true ∧ d.head = 1 ∧ ∃ e, e ∈ [0, 1] ∧ (headlift e).nodes 1 = true ∧ (headlift e).edges d = true
- theorem witnessed_needed : ¬ (∀ n : Nat, ∃ d, (fold headlift [0]).edges d = true ∧ d.head = n)
- theorem grounded_needed : ¬ (∀ (d : Derivation Nat) (m : Nat), (fold headlift [0]).edges d = true → d.premises m = true → (fold headlift [0]).nodes m = true)
- theorem splitlift_headed : Headed splitlift
- theorem splitlift_closed : Closed splitlift
- theorem splitlift_grounded : Grounded splitlift
- theorem splitlift_functional (e : Nat) (d d' : Derivation Bool) (hd : (splitlift e).edges d = true) (hd' : (splitlift e).edges d' = true) (hh : d.head = d'.head) : d = d'
- theorem fullB_ne_noB : fullB ≠ noB
- theorem return_not_unique : (fold splitlift [0, 1]).edges fullB = true ∧ (fold splitlift [0, 1]).edges noB = true ∧ fullB.head = noB.head ∧ fullB ≠ noB
- theorem atmostone_singletons : ∀ e, atmostone (fold ownlift [e])
- theorem atmostone_not_lifted : ¬ atmostone (fold ownlift [0, 1])

## proof/Incremental.lean (31 declarations)

- theorem row_stable {Value : Type} {cache : Cache Value} {index : Nat} {entry : Entry Value} (found : cache[index]? = some entry) (more : Cache Value) : (cache ++ more)[index]? = some entry
- theorem resolve_append {Value : Type} {cache : Cache Value} {premises : List Nat} {values : List Value} (ready : resolve cache premises = some values) (more : Cache Value) : resolve (cache ++ more)...
- theorem resolve_all_prior {Value : Type} {cache : Cache Value} {premises : List Nat} {values : List Value} (ready : resolve cache premises = some values) : ∀ index ∈ premises, index < cache.length
- theorem lookup_sound {Value : Type} {cache : Cache Value} {key : TaskKey} {entry : Entry Value} (found : lookup cache key = some entry) : entry ∈ cache ∧ entry.key = key
- theorem lookup_none {Value : Type} {cache : Cache Value} {key : TaskKey} : lookup cache key = none ↔ ∀ entry ∈ cache, entry.key ≠ key
- theorem step_hit {Value : Type} (op : Scope → List Value → Value) {cache : Cache Value} {key : TaskKey} {entry : Entry Value} (found : lookup cache key = some entry) : step op cache key = some cache
- theorem step_valid {Value : Type} (op : Scope → List Value → Value) {cache next : Cache Value} {key : TaskKey} (prior : ValidLog op cache) (accepted : step op cache key = some next) : ValidLog op next
- theorem run_valid {Value : Type} (op : Scope → List Value → Value) {cache next : Cache Value} {requests : List TaskKey} (prior : ValidLog op cache) (accepted : run op cache requests = some next) : ...
- theorem valid_sound {Value : Type} {op : Scope → List Value → Value} {cache : Cache Value} (valid : ValidLog op cache) : Sound op cache
- theorem reuse_agrees_with_fresh {Value : Type} (op : Scope → List Value → Value) {cache : Cache Value} {key : TaskKey} {entry : Entry Value} (valid : ValidLog op cache) (found : lookup cache key = ...
- theorem run_append {Value : Type} (op : Scope → List Value → Value) (cache : Cache Value) (left right : List TaskKey) : run op cache (left ++ right) = (run op cache left).bind (fun next => run op n...
- theorem rebuild_append {Value : Type} (op : Scope → List Value → Value) (cache : Cache Value) (left right : List TaskKey) : rebuild op cache (left ++ right) = (rebuild op cache left).bind (fun next...
- theorem valid_rebuild_exact {Value : Type} {op : Scope → List Value → Value} {cache : Cache Value} (valid : ValidLog op cache) : rebuild op [] (cache.map Entry.key) = some cache
- theorem run_cold_exact {Value : Type} (op : Scope → List Value → Value) {requests : List TaskKey} {cache : Cache Value} (accepted : run op [] requests = some cache) : rebuild op [] (cache.map Entry...
- theorem step_preserves_prefix {Value : Type} (op : Scope → List Value → Value) {cache next : Cache Value} {key : TaskKey} (accepted : step op cache key = some next) : ∃ more, next = cache ++ more
- theorem run_preserves_prefix {Value : Type} (op : Scope → List Value → Value) {cache next : Cache Value} {requests : List TaskKey} (accepted : run op cache requests = some next) : ∃ more, next = ca...
- theorem valid_unique_keys {Value : Type} {op : Scope → List Value → Value} {cache : Cache Value} (valid : ValidLog op cache) : (cache.map Entry.key).Nodup
- theorem work_append {Value : Type} (cache more : Cache Value) : work (cache ++ more) = work cache + work more
- theorem cumulative_work {Value : Type} (op : Scope → List Value → Value) {cache next : Cache Value} {requests : List TaskKey} (accepted : run op cache requests = some next) : ∃ more, next = cache +...
- theorem hit_zero_work {Value : Type} (op : Scope → List Value → Value) {cache : Cache Value} {key : TaskKey} {entry : Entry Value} (found : lookup cache key = some entry) : step op cache key = some...
- theorem miss_one_work {Value : Type} (op : Scope → List Value → Value) {cache : Cache Value} {key : TaskKey} {values : List Value} (fresh : lookup cache key = none) (ready : resolve cache key.premi...
- theorem resolve_member {Value : Type} {cache : Cache Value} {premises : List Nat} {values : List Value} (ready : resolve cache premises = some values) {value : Value} (member : value ∈ values) : ∃ ...
- theorem resolve_length {Value : Type} {cache : Cache Value} {premises : List Nat} {values : List Value} (ready : resolve cache premises = some values) : values.length = premises.length
- theorem cumulative_contract {Value : Type} {op : Scope → List Value → Value} {P : Value → Prop} (localSound : ∀ scope values, (∀ value ∈ values, P value) → P (op scope values)) {cache : Cache Value...
- theorem valid_backward {Value : Type} {op : Scope → List Value → Value} {cache : Cache Value} (valid : ValidLog op cache) {index : Nat} {entry : Entry Value} (found : cache[index]? = some entry) : ...
- theorem dependency_rank {Value : Type} {op : Scope → List Value → Value} {cache : Cache Value} (valid : ValidLog op cache) {parent child : Nat} (path : Depends cache parent child) : child < parent
- theorem no_self_support {Value : Type} {op : Scope → List Value → Value} {cache : Cache Value} (valid : ValidLog op cache) (index : Nat) : ¬ Depends cache index index
- theorem keyWork_append {Value : Type} (key : TaskKey) (cache more : Cache Value) : keyWork key (cache ++ more) = keyWork key cache + keyWork key more
- theorem keyWork_singleton {Value : Type} (key : TaskKey) (entry : Entry Value) : keyWork key [entry] = if entry.key = key then 1 else 0
- theorem fresh_key_zero_work {Value : Type} {key : TaskKey} {cache : Cache Value} (fresh : lookup cache key = none) : keyWork key cache = 0
- theorem key_work_at_most_one {Value : Type} {op : Scope → List Value → Value} {cache : Cache Value} (valid : ValidLog op cache) (key : TaskKey) : keyWork key cache ≤ 1

## proof/IncrementalControls.lean (4 declarations)

- theorem seed_rows_are_valid : ValidLog operation seeds
- theorem all_premises_are_required : step operation initialRows (joint [0, 1]) = none ∧ step operation seeds (joint [0, 1]) = some composed
- theorem omitted_scope_coordinates_would_alias_distinct_tasks : changedScopes.map (fun scope => lookup initialRows ⟨scope, []⟩) = List.replicate 8 none
- theorem sparse_completion_preserves_real_premises : Projection.publish operation pendingTasks Projection.empty [1, 2] = some projected ∧ Projection.remap projected.origins [1, 1] = some [0, 0]

## proof/Pipeline.lean (14 declarations)

- theorem compile_correct (env : Environment) (op : Operation) (args : List Int) : execute env args (compile op) = interpret env op args
- theorem gather_resolve (cache : Incremental.Cache Int) (premises : List Nat) : gather (cache.map Incremental.Entry.value) premises = Incremental.resolve cache premises
- theorem checkRow_exact (available : Nat) (row : Row) : checkRow available row = true ↔ row.code = compile row.operation ∧ row.premises.length = arity row.operation ∧ ∀ index ∈ row.premises, index <...
- theorem checked_row_correct {available : Nat} {row : Row} (accepted : checkRow available row = true) (env : Environment) (values : List Int) : targetStep env values row = sourceStep env values row
- theorem checked_semantics {available : Nat} {rows : List Row} (accepted : check available rows = true) (env : Environment) (values : List Int) : target env values rows = source env values rows
- theorem check_append (available : Nat) (before after : List Row) : check available (before ++ after) = (check available before && check (available + before.length) after)
- theorem certify_extension {before after : List Row} {count : Nat} (prior : check 0 before = true) (length : before.length = count) (delta : check count after = true) : check 0 (before ++ after) = true
- theorem extension_length {before after : List Row} {count extra : Nat} (prior : before.length = count) (delta : after.length = extra) : (before ++ after).length = count + extra
- theorem checked_all_prior {available : Nat} {row : Row} (accepted : checkRow available row = true) : ∀ index ∈ row.premises, index < available
- theorem checked_arity {available : Nat} {row : Row} (accepted : checkRow available row = true) : row.premises.length = arity row.operation
- theorem gather_ready (values : List Int) (premises : List Nat) (ready : ∀ index ∈ premises, index < values.length) : ∃ args, gather values premises = some args ∧ args.length = premises.length
- theorem interpret_ready (env : Environment) (op : Operation) (args : List Int) (length : args.length = arity op) : ∃ value, interpret env op args = some value
- theorem checked_source_success {available : Nat} {rows : List Row} (accepted : check available rows = true) (env : Environment) (values : List Int) (length : values.length = available) : ∃ result, ...
- theorem checked_program_correct {rows : List Row} (accepted : check 0 rows = true) (env : Environment) : ∃ result, source env [] rows = some result ∧ target env [] rows = some result ∧ result.lengt...

## proof/Projection.lean (20 declarations)

- theorem position_sound {origins : List Nat} {task index : Nat} (found : position origins task = some index) : origins[index]? = some task
- theorem position_injective {origins : List Nat} {left right index : Nat} (first : position origins left = some index) (second : position origins right = some index) : left = right
- theorem position_append {origins : List Nat} {task index : Nat} (found : position origins task = some index) (more : List Nat) : position (origins ++ more) task = some index
- theorem remap_append {origins tasks indices : List Nat} (mapped : remap origins tasks = some indices) (more : List Nat) : remap (origins ++ more) tasks = some indices
- theorem resolve_remap {Value : Type} (origins : List Nat) (rows : Cache Value) {tasks indices : List Nat} (mapped : remap origins tasks = some indices) : gatherOrigins origins rows tasks = resolve ...
- theorem remap_length {origins tasks indices : List Nat} (mapped : remap origins tasks = some indices) : indices.length = tasks.length
- theorem remap_injective {origins left right indices : List Nat} (first : remap origins left = some indices) (second : remap origins right = some indices) : left = right
- theorem remapped_keys_reflect_equality {origins : List Nat} {left right : TaskKey} {leftRefs rightRefs : List Nat} (first : remap origins left.premises = some leftRefs) (second : remap origins righ...
- theorem position_exists {origins : List Nat} {task : Nat} (member : task ∈ origins) : ∃ index, position origins task = some index
- theorem position_none {origins : List Nat} {task : Nat} : position origins task = none ↔ task ∉ origins
- theorem position_new {origins : List Nat} {task : Nat} (absent : position origins task = none) : position (origins ++ [task]) task = some origins.length
- theorem complete_spec {Value : Type} (op : Scope → List Value → Value) (tasks : List TaskKey) {state next : State Value} {task : Nat} (accepted : complete op tasks state task = some next) : ∃ key r...
- theorem complete_uses_original_dependencies {Value : Type} (op : Scope → List Value → Value) (tasks : List TaskKey) {state next : State Value} {task : Nat} (accepted : complete op tasks state task ...
- theorem complete_valid {Value : Type} (op : Scope → List Value → Value) (tasks : List TaskKey) {state next : State Value} {task : Nat} (prior : ValidLog op state.rows) (accepted : complete op tasks...
- theorem complete_length {Value : Type} (op : Scope → List Value → Value) (tasks : List TaskKey) {state next : State Value} {task : Nat} (sameLength : state.origins.length = state.rows.length) (acce...
- theorem complete_origins_unique {Value : Type} (op : Scope → List Value → Value) (tasks : List TaskKey) {state next : State Value} {task : Nat} (prior : state.origins.Nodup) (accepted : complete op...
- theorem complete_publishes_result {Value : Type} (op : Scope → List Value → Value) (tasks : List TaskKey) {state next : State Value} {task : Nat} (sameLength : state.origins.length = state.rows.len...
- theorem publish_valid {Value : Type} (op : Scope → List Value → Value) (tasks : List TaskKey) {state next : State Value} {order : List Nat} (prior : ValidLog op state.rows) (accepted : publish op t...
- theorem publish_length {Value : Type} (op : Scope → List Value → Value) (tasks : List TaskKey) {state next : State Value} {order : List Nat} (sameLength : state.origins.length = state.rows.length) ...
- theorem projected_cold_exact {Value : Type} (op : Scope → List Value → Value) (tasks : List TaskKey) {next : State Value} {order : List Nat} (accepted : publish op tasks empty order = some next) : ...

## proof/Provenance.lean (11 declarations)

- theorem capacity_bounds {tasks : List TaskKey} {key : TaskKey} (member : key ∈ tasks) : key.premises.length ≤ capacity tasks
- theorem occurrence_decode (tasks : List TaskKey) (event : Event tasks) (position : Fin tasks[event.val].premises.length) : decode tasks (occurrence tasks event position) = some tasks[event.val].pre...
- theorem decode_ordered (tasks : List TaskKey) (event : Event tasks) : (List.ofFn (occurrence tasks event)).map (decode tasks) = tasks[event.val].premises.map some
- theorem occurrence_position_injective (tasks : List TaskKey) (event : Event tasks) {left right : Fin tasks[event.val].premises.length} (same : occurrence tasks event left = occurrence tasks event r...
- theorem record_premises_exact (tasks : List TaskKey) (event : Event tasks) (node : Node tasks) : (record tasks event).premises node = true ↔ ∃ position, node = occurrence tasks event position
- theorem witness_member (tasks : List TaskKey) (origins : List Nat) (event : Event tasks) (member : event.val ∈ origins) : event ∈ witnesses tasks origins
- theorem retained_return (tasks : List TaskKey) (origins : List Nat) (event : Event tasks) (member : event ∈ witnesses tasks origins) : (Traceability.fold (lift tasks) (witnesses tasks origins)).nod...
- theorem completed_return {Value : Type} (op : Scope → List Value → Value) (tasks : List TaskKey) {state next : Projection.State Value} {task : Nat} (accepted : Projection.complete op tasks state ta...
- theorem publish_origins {Value : Type} (op : Scope → List Value → Value) (tasks : List TaskKey) {state next : Projection.State Value} {order : List Nat} (accepted : Projection.publish op tasks stat...
- theorem published_tasks_exist {Value : Type} (op : Scope → List Value → Value) (tasks : List TaskKey) {state next : Projection.State Value} {order : List Nat} (accepted : Projection.publish op task...
- theorem published_return {Value : Type} (op : Scope → List Value → Value) (tasks : List TaskKey) {next : Projection.State Value} {order : List Nat} (accepted : Projection.publish op tasks Projectio...

## proof/ReturnControls.lean (10 declarations)

- theorem head_without_derivation : (fold nodeOnly [()]).nodes noPremises.head = true ∧ (fold nodeOnly [()]).edges noPremises = false
- theorem head_only_claim_fails : ¬ (∀ (lift : Unit → Graph Bool) (l : List Unit) (d : Derivation Bool), (fold lift l).nodes d.head = true → (fold lift l).edges d = true)
- theorem derivation_without_head : (fold edgeOnly [()]).edges noPremises = true ∧ (fold edgeOnly [()]).nodes noPremises.head = false
- theorem edge_implies_head_claim_fails : ¬ (∀ (lift : Unit → Graph Bool) (l : List Unit) (d : Derivation Bool), (fold lift l).edges d = true → (fold lift l).nodes d.head = true)
- theorem witnessed_head_does_not_select_premises : (fold exactLift [()]).nodes noPremises.head = true ∧ onePremise.head = noPremises.head ∧ (fold exactLift [()]).edges onePremise = true ∧ (fold exac...
- theorem same_head_distinct_recorded_premises : (fold (recordLift record) [false, true]).nodes noPremises.head = true ∧ (fold (recordLift record) [false, true]).edges noPremises = true ∧ (fold (reco...
- theorem contributor_refuses_missing_edge : (fold nodeOnly [()]).nodes noPremises.head = true ∧ contributor nodeOnly [()] noPremises = none
- theorem contributor_selection_is_order_sensitive : fold aliasedLift [false, true] = fold aliasedLift [true, false] ∧ contributor aliasedLift [false, true] noPremises = some false ∧ contributor alia...
- theorem source_from_fold_claim_fails : ¬ (∃ decode : Graph Bool → Bool, ∀ e : Bool, decode (fold aliasedLift [e]) = e)
- theorem time_from_fold_claim_fails : ¬ (∃ decode : Graph Bool → Nat, ∀ time : Nat, decode (foldtimed aliasedLift [Timed.mk false time]) = time)

## proof/Sharing.lean (12 declarations)

- theorem cache_succ {Value : Type} (op : Scope → List Value → Value) (stage : Stage) (count : Nat) : cache op stage (count + 1) = cache op stage count ++ [row op stage count]
- theorem cache_length {Value : Type} (op : Scope → List Value → Value) (stage : Stage) (count : Nat) : (cache op stage count).length = count
- theorem cache_row {Value : Type} (op : Scope → List Value → Value) (stage : Stage) {index count : Nat} (bound : index < count) : (cache op stage count)[index]? = some (row op stage index)
- theorem requests_succ (stage : Stage) (count : Nat) : requests stage (count + 1) = requests stage count ++ [key stage count]
- theorem key_fresh {Value : Type} (op : Scope → List Value → Value) (stage : Stage) (count : Nat) : lookup (cache op stage count) (key stage count) = none
- theorem resolve_children {Value : Type} (op : Scope → List Value → Value) (stage : Stage) (count : Nat) : resolve (cache op stage count) (key stage count).premises = some (match count with | 0 => [...
- theorem step_succ {Value : Type} (op : Scope → List Value → Value) (stage : Stage) (count : Nat) : step op (cache op stage count) (key stage count) = some (cache op stage (count + 1))
- theorem run_diamond {Value : Type} (op : Scope → List Value → Value) (stage : Stage) (count : Nat) : run op [] (requests stage count) = some (cache op stage count)
- theorem diamond_valid {Value : Type} (op : Scope → List Value → Value) (stage : Stage) (count : Nat) : ValidLog op (cache op stage count)
- theorem unfolded_value {Value : Type} (op : Scope → List Value → Value) (stage : Stage) (depth : Nat) : (unfolded op stage depth).1 = value op stage depth
- theorem unfolded_calls {Value : Type} (op : Scope → List Value → Value) (stage : Stage) (depth : Nat) : (unfolded op stage depth).2 = 2 ^ (depth + 1) - 1
- theorem diamond_compression {Value : Type} (op : Scope → List Value → Value) (stage : Stage) (depth : Nat) : run op [] (requests stage (depth + 1)) = some (cache op stage (depth + 1)) ∧ work (cache...

## proof/StableProvenance.lean (39 declarations)

- theorem checkRow_exact (available : Nat) (record : Record) : checkRow available record = true ↔ record.id = available ∧ ∀ id ∈ record.premises, id < available
- theorem check_append (available : Nat) (before after : List Record) : check available (before ++ after) = (check available before && check (available + before.length) after)
- theorem certify_extension {before after : List Record} {count : Nat} (prior : check 0 before = true) (length : before.length = count) (delta : check count after = true) : check 0 (before ++ after) ...
- theorem extension_length {before after : List Record} {count extra : Nat} (prior : before.length = count) (delta : after.length = extra) : (before ++ after).length = count + extra
- theorem checked_lookup {available : Nat} {history : List Record} (accepted : check available history = true) {id : Nat} {record : Record} (found : lookup history id = some record) : record.id = ava...
- theorem checked_member_lookup {history : List Record} (accepted : check 0 history = true) {record : Record} (member : record ∈ history) : lookup history record.id = some record
- theorem checked_unique_identity {history : List Record} (accepted : check 0 history = true) {left right : Record} (leftMember : left ∈ history) (rightMember : right ∈ history) (sameId : left.id = r...
- theorem checked_all_premises {history : List Record} (accepted : check 0 history = true) {record : Record} (member : record ∈ history) : ∀ id ∈ record.premises, ∃ parent, lookup history id = some p...
- theorem lookup_append {history : List Record} {id : Nat} {record : Record} (found : lookup history id = some record) (delta : List Record) : lookup (history ++ delta) id = some record
- theorem decoding_extension {history : List Record} {id : Nat} {record : Record} (found : lookup history id = some record) (delta : List Record) : lookup (history ++ delta) id = some record ∧ decode...
- theorem empty_valid : Valid empty
- theorem select_spec {state next : State} {head target : Nat} (accepted : select state head target = some next) : ∃ record, lookup state.history target = some record ∧ record.head = head ∧ next = ⟨s...
- theorem current_append (revisions : List Revision) (revision : Revision) (head : Nat) : current (revisions ++ [revision]) head = if revision.head = head then some revision.target else current revis...
- theorem current_has_revision {revisions : List Revision} {head target : Nat} (found : current revisions head = some target) : ∃ revision ∈ revisions, revision.head = head ∧ revision.target = target
- theorem append_valid {state next : State} {head : Nat} {premises : List Nat} (prior : Valid state) (accepted : append state head premises = some next) : Valid next
- theorem select_valid {state next : State} {head target : Nat} (prior : Valid state) (accepted : select state head target = some next) : Valid next
- theorem step_valid {state next : State} {action : Action} (prior : Valid state) (accepted : step state action = some next) : Valid next
- theorem run_valid {state next : State} {actions : List Action} (prior : Valid state) (accepted : run state actions = some next) : Valid next
- theorem run_append (state : State) (before after : List Action) : run state (before ++ after) = (run state before).bind (fun middle => run middle after)
- theorem step_prefixes {state next : State} {action : Action} (accepted : step state action = some next) : ∃ records revisions, next.history = state.history ++ records ∧ next.revisions = state.revis...
- theorem run_prefixes {state next : State} {actions : List Action} (accepted : run state actions = some next) : ∃ records revisions, next.history = state.history ++ records ∧ next.revisions = state....
- theorem run_retains_lookup {state next : State} {actions : List Action} (accepted : run state actions = some next) {id : Nat} {record : Record} (found : lookup state.history id = some record) : loo...
- theorem revert_retained {state next : State} {actions : List Action} (accepted : run state actions = some next) {id : Nat} {record : Record} (found : lookup state.history id = some record) : select...
- theorem select_changes_only_current {state next : State} {head target : Nat} (accepted : select state head target = some next) : next.history = state.history ∧ current next.revisions head = some ta...
- theorem current_resolves {state : State} (valid : Valid state) {head target : Nat} (selected : current state.revisions head = some target) : ∃ record, lookup state.history target = some record ∧ re...
- theorem occurrences_get (owner position : Nat) (premises : List Nat) (index : Nat) : (occurrencesFrom owner position premises)[index]? = premises[index]?.map (fun id => Node.occurrence owner (posit...
- theorem occurrence_member_exact (record : Record) (node : Node) : node ∈ occurrences record ↔ ∃ position id, record.premises[position]? = some id ∧ node = .occurrence record.id position id
- theorem ordered_decoding (record : Record) : (occurrences record).map prerequisite = record.premises.map some
- theorem occurrence_coordinates {owner position id owner' position' id' : Nat} (same : Node.occurrence owner position id = .occurrence owner' position' id') : owner = owner' ∧ position = position' ∧...
- theorem lift_query_exact (record query : Record) : (lift record).edges (encode query) = true ↔ record = query
- theorem fold_query_exact (history : List Record) (query : Record) : (Traceability.fold lift history).edges (encode query) = contains history query
- theorem member_returns {history : List Record} {record : Record} (member : record ∈ history) : (Traceability.fold lift history).nodes (auditHead record) = true ∧ (Traceability.fold lift history).ed...
- theorem returns_stable_head {history : List Record} {node : Node} (witnessed : (Traceability.fold lift history).nodes node = true) : ∃ record, record ∈ history ∧ auditHead record = node ∧ (Traceabi...
- theorem checked_history_returns {history : List Record} (accepted : check 0 history = true) : ∀ record ∈ history, lookup history record.id = some record ∧ (Traceability.fold lift history).nodes (au...
- theorem provenance_extension {before : List Record} {id : Nat} {record : Record} (found : lookup before id = some record) (after : List Record) : lookup (before ++ after) id = some record ∧ decode ...
- theorem append_publishes {state next : State} {head : Nat} {premises : List Nat} (accepted : append state head premises = some next) : let record : Record
- theorem selected_record_returns {state : State} (valid : Valid state) {head target : Nat} (selected : current state.revisions head = some target) : ∃ record, record.id = target ∧ record.head = head...
- theorem lookup_suffix {before after : List Record} {base index : Nat} (length : before.length = base) : lookup (before ++ after) (base + index) = lookup after index
- theorem suffix_record_returns {before after : List Record} {base index : Nat} {record : Record} (length : before.length = base) (found : lookup after index = some record) : lookup (before ++ after)...

## proof/StableProvenanceControls.lean (11 declarations)

- theorem seed_is_operationally_valid : run empty [.append 10 [], .append 11 [], .append 20 [0, 0]] = some seed ∧ Valid seed
- theorem repeated_positions_are_preserved : occurrences repeated = [.occurrence 2 0 0, .occurrence 2 1 0] ∧ Node.occurrence 2 0 0 ≠ .occurrence 2 1 0 ∧ decode seed.history 2 = some [0, 0] ∧ premiseA...
- theorem same_logical_head_keeps_conflicting_records : repeated.head = revised.head ∧ repeated.premises ≠ revised.premises ∧ auditHead repeated ≠ auditHead revised ∧ (Traceability.fold lift changed....
- theorem revision_and_revert_do_not_delete_history : append seed 20 [1, 0] = some changed ∧ select changed 20 2 = some reverted ∧ current changed.revisions 20 = some 3 ∧ current reverted.revisions 2...
- theorem old_decoding_does_not_change_after_append : decode seed.history 2 = some [0, 0] ∧ decode changed.history 2 = some [0, 0] ∧ premiseAt changed.history 2 0 = premiseAt seed.history 2 0 ∧ premi...
- theorem reordered_or_added_premises_are_rejected_as_same_query : (lift revised).edges (encode ⟨3, 20, [0, 1]⟩) = false ∧ (lift revised).edges (encode ⟨3, 20, [1, 0, 0]⟩) = false ∧ (lift repeated).e...
- theorem forward_and_self_references_are_refused : append empty 7 [0] = none ∧ append seed 20 [3] = none ∧ append seed 20 [4] = none ∧ check 3 [⟨3, 20, [4]⟩] = false
- theorem overwriting_a_stable_identity_is_refused : check 0 [⟨1, 10, []⟩] = false ∧ check 3 [⟨2, 20, [1, 0]⟩] = false ∧ check 0 (seed.history ++ [⟨2, 20, [1, 0]⟩]) = false
- theorem absent_or_wrong_head_selection_is_refused : select seed 99 2 = none ∧ select seed 20 100 = none ∧ select seed 10 2 = none
- theorem partitioned_append_and_revert_agree : run seed [.append 20 [1, 0], .select 20 2] = some reverted ∧ (run seed [.append 20 [1, 0]]).bind (fun next => run next [.select 20 2]) = some reverted ...
- theorem arbitrary_extra_bits_defeat_unrestricted_query_exactness : (lift repeated).edges outsideQuery = true ∧ outsideQuery.premises (.occurrence 999 0 1) = true ∧ (encode repeated).premises (.occu...

## proof/Traceability.lean (23 declarations)

- theorem bool_eq_of_agree {a b : Bool} (h : a = true ↔ b = true) : a = b
- theorem graph_ext {Node : Type} {g h : Graph Node} (hn : ∀ n, g.nodes n = h.nodes n) (he : ∀ d, g.edges d = h.edges d) : g = h
- theorem join_assoc {Node : Type} (a b c : Graph Node) : join (join a b) c = join a (join b c)
- theorem join_comm {Node : Type} (a b : Graph Node) : join a b = join b a
- theorem join_idem {Node : Type} (a : Graph Node) : join a a = a
- theorem join_empty_left {Node : Type} (a : Graph Node) : join empty a = a
- theorem join_empty_right {Node : Type} (a : Graph Node) : join a empty = a
- theorem fold_append {Node Ev : Type} (lift : Ev → Graph Node) (l₁ l₂ : List Ev) : fold lift (l₁ ++ l₂) = join (fold lift l₁) (fold lift l₂)
- theorem fold_nodes {Node Ev : Type} (lift : Ev → Graph Node) {l : List Ev} {n : Node} : (fold lift l).nodes n = true ↔ ∃ e, e ∈ l ∧ (lift e).nodes n = true
- theorem fold_edges {Node Ev : Type} (lift : Ev → Graph Node) {l : List Ev} {d : Derivation Node} : (fold lift l).edges d = true ↔ ∃ e, e ∈ l ∧ (lift e).edges d = true
- theorem contributor_isSome {Node Ev : Type} (lift : Ev → Graph Node) (l : List Ev) (d : Derivation Node) : (contributor lift l d).isSome = (fold lift l).edges d
- theorem contributor_sound {Node Ev : Type} (lift : Ev → Graph Node) {l : List Ev} {d : Derivation Node} {e : Ev} (found : contributor lift l d = some e) : e ∈ l ∧ (lift e).edges d = true
- theorem returns_recorded_edge_weaker {Node Ev : Type} (lift : Ev → Graph Node) {l : List Ev} {d : Derivation Node} (recorded : (fold lift l).edges d = true) : ∃ e, contributor lift l d = some e ∧ e...
- theorem returns_recorded_head {Node Ev : Type} [DecidableEq Node] [DecidableEq (Derivation Node)] (record : Ev → Derivation Node) {l : List Ev} {n : Node} (witnessed : (fold (recordLift record) l)....
- theorem fold_ext {Node Ev : Type} (lift : Ev → Graph Node) {l₁ l₂ : List Ev} (h : ∀ e, e ∈ l₁ ↔ e ∈ l₂) : fold lift l₁ = fold lift l₂
- theorem fold_perm {Node Ev : Type} (lift : Ev → Graph Node) {l₁ l₂ : List Ev} (h : List.Perm l₁ l₂) : fold lift l₁ = fold lift l₂
- theorem fold_append_self {Node Ev : Type} (lift : Ev → Graph Node) (l : List Ev) : fold lift (l ++ l) = fold lift l
- theorem foldtimed_ext {Node Ev Time : Type} (lift : Ev → Graph Node) {l₁ l₂ : List (Timed Ev Time)} (h : ∀ e, e ∈ l₁.map Timed.event ↔ e ∈ l₂.map Timed.event) : foldtimed lift l₁ = foldtimed lift l₂
- theorem map_event {Ev Time : Type} (es : List Ev) (t : Ev → Time) : (es.map fun e => Timed.mk e (t e)).map Timed.event = es
- theorem foldtimed_retime {Node Ev Time : Type} (lift : Ev → Graph Node) (es : List Ev) (f g : Ev → Time) : foldtimed lift (es.map fun e => Timed.mk e (f e)) = foldtimed lift (es.map fun e => Timed....
- theorem retract_nodes {Node Ev : Type} (lift : Ev → Graph Node) (keep : Ev → Bool) {l : List Ev} {n : Node} : (fold lift (l.filter keep)).nodes n = true ↔ ∃ e, e ∈ l ∧ keep e = true ∧ (lift e).node...
- theorem retract_edges {Node Ev : Type} (lift : Ev → Graph Node) (keep : Ev → Bool) {l : List Ev} {d : Derivation Node} : (fold lift (l.filter keep)).edges d = true ↔ ∃ e, e ∈ l ∧ keep e = true ∧ (l...
- theorem retract_eq {Node Ev : Type} (lift : Ev → Graph Node) (keep : Ev → Bool) {l s : List Ev} (h : ∀ e, e ∈ s ↔ e ∈ l ∧ keep e = true) : fold lift (l.filter keep) = fold lift s

## subsumption/evidence/anchor-attack/receipts/SQ_ec42c12c5574b66b_6bc8750f8efd262960ad1d5bd8226faf0a4e20282b5623a0ec8f46c1a152bc18.lean (12 declarations)

- theorem coverage_identity_checked : claimedCoverage = selected
- theorem selected_distinct : selected.Nodup
- theorem history_checked : run initial actions = some selectionState
- theorem revision_checked : selectionState.current = claimedRevision
- theorem selection_checked : (active selectionState).Perm selected
- theorem row_0_valid : lookupClause registry row_0.id = some row_0.sources ∧ (Subsumes mode row_0.sources targets ↔ row_0.holds = true)
- theorem retained_table_valid : TableValid mode targets registry oldRows
- theorem table_valid : TableValid mode targets registry rows
- theorem coverage_patch_checked : (patch oldSelected added removed).Perm selected
- theorem coverage_checked : covered rows selected = true
- theorem history_result_proven : runQuery rows actions = some claimedHolds ∧ (claimedHolds = true ↔ SemanticQuery mode targets registry (active selectionState))
- theorem witnesses_proven : ∀ id, id ∈ claimedWitnesses ↔ id ∈ selected ∧ ∃ sources, lookupClause registry id = some sources ∧ Subsumes mode sources targets

## subsumption/evidence/anchor-attack/receipts/SR_ec42c12c5574b66b_5145f3fd3b8cb4e8a795cbaf160535fbce5e34df0cd19313a5dde85654e6bc64.lean (13 declarations)

- theorem source_permutation : grouped.Perm sources
- theorem target_occurrences_unique : (targets.map Prod.fst).Nodup
- theorem axis_0_checked : catalogue source_0 targets = axis_0
- theorem catalogues_checked : catalogues sources targets = [axis_0]
- theorem factor_0_checked : (exhaustive mode block_0).Perm factor_0
- theorem factors_checked : (factorSolutions mode blocks).map List.length = factors.map List.length
- theorem partition_checked : blocks.flatten = catalogues grouped targets
- theorem independence_checked : independentBlocks mode blocks = true
- theorem factorization_proven : represented mode blocks = exhaustive mode blocks.flatten
- theorem global_count_proven : (exhaustive mode blocks.flatten).length = claimedCount
- theorem original_count_proven : (exhaustive mode (catalogues sources targets)).length = claimedCount
- theorem decision_checked : factoredDecision mode blocks = claimedHolds
- theorem decision_semantics : factoredDecision mode blocks = true ↔ Subsumes mode sources targets

## subsumption/proof/ActiveQuery.lean (19 declarations)

- theorem lookup_append (registry suffix : Registry) (id : Nat) (sources : List Literal) (found : lookupClause registry id = some sources) : lookupClause (registry ++ suffix) id = some sources
- theorem table_valid_nil (mode : Mode) (targets : List (Nat × Literal)) (registry : Registry) : TableValid mode targets registry []
- theorem table_valid_append (mode : Mode) (targets : List (Nat × Literal)) (registry : Registry) (old fresh : List PairRow) (prior : TableValid mode targets registry old) (new : TableValid mode targ...
- theorem table_valid_registry_append (mode : Mode) (targets : List (Nat × Literal)) (registry suffix : Registry) (rows : List PairRow) (prior : TableValid mode targets registry rows) : TableValid mo...
- theorem covered_exact (rows : List PairRow) (active : List Nat) : covered rows active = true ↔ ∀ id ∈ active, ∃ row ∈ rows, row.id = id
- theorem candidate_result_exact (mode : Mode) (targets : List (Nat × Literal)) (registry : Registry) (rows : List PairRow) (id : Nat) (valid : TableValid mode targets registry rows) (coverage : ∃ ro...
- theorem query_exact (mode : Mode) (targets : List (Nat × Literal)) (registry : Registry) (rows : List PairRow) (active : List Nat) (valid : TableValid mode targets registry rows) (complete : covere...
- theorem query_false_exact (mode : Mode) (targets : List (Nat × Literal)) (registry : Registry) (rows : List PairRow) (active : List Nat) (valid : TableValid mode targets registry rows) (complete : ...
- theorem witnesses_exact (mode : Mode) (targets : List (Nat × Literal)) (registry : Registry) (rows : List PairRow) (active : List Nat) (id : Nat) (valid : TableValid mode targets registry rows) (co...
- theorem patch_member (active added removed : List Nat) (id : Nat) : id ∈ patch active added removed ↔ (id ∈ active ∧ id ∉ removed) ∨ id ∈ added
- theorem covered_patch (old fresh : List PairRow) (active added removed : List Nat) (prior : covered old active = true) (new : covered (old ++ fresh) added = true) : covered (old ++ fresh) (patch ac...
- theorem covered_permutation (rows : List PairRow) (before after : List Nat) (permutation : before.Perm after) (prior : covered rows before = true) : covered rows after = true
- theorem run_append (state : SelectionState) (before after : List Action) : run state (before ++ after) = (run state before).bind (fun middle => run middle after)
- theorem extend_run_checked (before after : List Action) (prior next : SelectionState) (old : run initial before = some prior) (fresh : run prior after = some next) : run initial (before ++ after) =...
- theorem checkout_restores (state : SelectionState) (revision : Nat) (present : revision < state.views.length) : step state (.checkout revision) = some ⟨state.views, revision⟩
- theorem step_preserves_history (state next : SelectionState) (action : Action) (accepted : step state action = some next) : ∃ suffix, next.views = state.views ++ suffix
- theorem run_preserves_history (state next : SelectionState) (actions : List Action) (accepted : run state actions = some next) : ∃ suffix, next.views = state.views ++ suffix
- theorem query_permutation (rows : List PairRow) (before after : List Nat) (permutation : before.Perm after) : query rows before = query rows after
- theorem checked_history_query (actions : List Action) (state : SelectionState) (selected : List Nat) (mode : Mode) (targets : List (Nat × Literal)) (registry : Registry) (rows : List PairRow) (clai...

## subsumption/proof/ActiveQueryControls.lean (27 declarations)

- theorem miss_decision : decision .multiset [q] targets = false
- theorem hit_decision : decision .multiset [p] targets = true
- theorem miss_semantics : Subsumes .multiset [q] targets ↔ false = true
- theorem hit_semantics : Subsumes .multiset [p] targets ↔ true = true
- theorem miss_table_checked : TableValid .multiset targets registry [miss]
- theorem hit_table_checked : TableValid .multiset targets registry [hit]
- theorem table_checked : TableValid .multiset targets registry rows
- theorem first_history : run initial firstActions = some first
- theorem second_history : run initial secondActions = some second
- theorem third_history : run initial thirdActions = some third
- theorem returned_history : run initial returnedActions = some returned
- theorem first_coverage : covered [miss] [10] = true
- theorem second_coverage : covered rows [10, 20] = true
- theorem removal_coverage : covered rows [10] = true
- theorem first_checked_query : runQuery [miss] firstActions = some false ∧ (false = true ↔ SemanticQuery .multiset targets registry (active first))
- theorem added_candidate_changes_the_answer : runQuery rows secondActions = some true ∧ (true = true ↔ SemanticQuery .multiset targets registry (active second))
- theorem removal_changes_the_answer : runQuery rows thirdActions = some false ∧ (false = true ↔ SemanticQuery .multiset targets registry (active third))
- theorem checkout_recovers_a_retained_answer : runQuery rows returnedActions = some true ∧ (true = true ↔ SemanticQuery .multiset targets registry (active returned))
- theorem missing_coverage_is_a_real_counterexample : query [miss] [10, 20] = false ∧ SemanticQuery .multiset targets registry [10, 20] ∧ covered [miss] [10, 20] = false
- theorem inactive_positive_is_not_a_witness : witnesses rows [10] = []
- theorem complete_witnesses_after_append : witnesses rows [10, 20] = [20]
- theorem wrong_revision_parent_rejected : step first (.edit 0 2 [20] []) = none
- theorem unknown_checkout_rejected : step first (.checkout 9) = none
- theorem duplicate_added_id_rejected : step first (.edit 1 2 [20, 20] []) = none
- theorem removing_an_inactive_id_rejected : step first (.edit 1 2 [] [20]) = none
- theorem stale_selected_set_rejected : ¬ (active first).Perm [10, 20]
- theorem changed_registry_rejects_retained_pair : ¬ TableValid .multiset targets [(10, [q]), (20, [q])] [hit]

## subsumption/proof/ComponentSubsumption.lean (34 declarations)

- theorem separated_exact (mode : Mode) (left right : List (Candidate V)) : separated mode left right = true ↔ Separated mode left right
- theorem separated_mono (mode : Mode) (left right smallerLeft smallerRight : List (Candidate V)) (apart : Separated mode left right) (leftSub : ∀ c ∈ smallerLeft, c ∈ left) (rightSub : ∀ c ∈ smaller...
- theorem agree_append_of_separated (mode : Mode) (left right : List (Candidate V)) (apart : Separated mode left right) : Agree ((left ++ right).flatMap Candidate.bindings) ↔ Agree (left.flatMap Cand...
- theorem occupancy_append_of_separated (mode : Mode) (left right : List (Candidate V)) (apart : Separated mode left right) : Occupancy mode (left ++ right) ↔ Occupancy mode left ∧ Occupancy mode right
- theorem admissible_append (mode : Mode) (left right : List (Candidate V)) (apart : Separated mode left right) : admissible mode (left ++ right) = true ↔ admissible mode left = true ∧ admissible mod...
- theorem configurations_append (left right : List (List (Candidate V))) : ProductSpace.configurations (left ++ right) = (ProductSpace.configurations left).flatMap fun a => (ProductSpace.configuratio...
- theorem configuration_subset (axes : List (List (Candidate V))) (selected : List (Candidate V)) (present : selected ∈ ProductSpace.configurations axes) : ∀ c ∈ selected, c ∈ axes.flatten
- theorem flatMap_congr_on {A B : Type} (xs : List A) (f g : A → List B) (equal : ∀ a ∈ xs, f a = g a) : xs.flatMap f = xs.flatMap g
- theorem filter_flatMap_conditional {A B : Type} (xs : List A) (p : A → Bool) (f : A → List B) : (xs.filter p).flatMap f = xs.flatMap (fun a => if p a then f a else [])
- theorem filter_constant_false {A : Type} (xs : List A) : xs.filter (fun _ => false) = []
- theorem exhaustive_append (mode : Mode) (left right : List (List (Candidate V))) (apart : Separated mode left.flatten right.flatten) : exhaustive mode (left ++ right) = (exhaustive mode left).flatM...
- theorem represented_cons (mode : Mode) (block : List (List (Candidate V))) (rest : List (List (List (Candidate V)))) : represented mode (block :: rest) = (exhaustive mode block).flatMap fun a => (r...
- theorem factorization_exact (mode : Mode) (blocks : List (List (List (Candidate V)))) (independent : independentBlocks mode blocks = true) : represented mode blocks = exhaustive mode blocks.flatten
- theorem factorization_membership (mode : Mode) (blocks : List (List (List (Candidate V)))) (independent : independentBlocks mode blocks = true) (selected : List (Candidate V)) : selected ∈ represen...
- theorem represented_count (mode : Mode) (blocks : List (List (List (Candidate V)))) : (represented mode blocks).length = ProductSpace.volume ((factorSolutions mode blocks).map List.length)
- theorem exhaustive_count_product (mode : Mode) (blocks : List (List (List (Candidate V)))) (independent : independentBlocks mode blocks = true) : (exhaustive mode blocks.flatten).length = ProductSp...
- theorem configurations_nonempty {A : Type} (axes : List (List A)) : ProductSpace.configurations axes ≠ [] ↔ axes.all (fun axis => !axis.isEmpty) = true
- theorem factored_decision_exact (mode : Mode) (blocks : List (List (List (Candidate V)))) (independent : independentBlocks mode blocks = true) : factoredDecision mode blocks = true ↔ exhaustive mod...
- theorem factored_accepts_iff (mode : Mode) (blocks : List (List (List (Candidate V)))) (independent : independentBlocks mode blocks = true) : factoredDecision mode blocks = true ↔ ∃ selected, Produ...
- theorem factored_first_order_sound (mode : Mode) (sources : List FirstOrderMatching.Literal) (targets : List (Nat × FirstOrderMatching.Literal)) (blocks : List (List (List (Candidate FirstOrderMatc...
- theorem factored_first_order_exact (mode : Mode) (sources : List FirstOrderMatching.Literal) (targets : List (Nat × FirstOrderMatching.Literal)) (blocks : List (List (List (Candidate FirstOrderMatc...
- theorem factored_first_order_permuted_exact (mode : Mode) (sources grouped : List FirstOrderMatching.Literal) (permutation : grouped.Perm sources) (targets : List (Nat × FirstOrderMatching.Literal)...
- theorem separated_append_right (mode : Mode) (left first second : List (Candidate V)) (one : Separated mode left first) (two : Separated mode left second) : Separated mode left (first ++ second)
- theorem independent_append (mode : Mode) (old delta : List (List (List (Candidate V)))) (prior : independentBlocks mode old = true) (fresh : independentBlocks mode delta = true) (cross : separated ...
- theorem separated_symm (mode : Mode) (left right : List (Candidate V)) (apart : Separated mode left right) : Separated mode right left
- theorem separated_append_left (mode : Mode) (first second right : List (Candidate V)) (one : Separated mode first right) (two : Separated mode second right) : Separated mode (first ++ second) right
- theorem grow_axes_pool_subset (old delta : List (List (Candidate V))) : ∀ c ∈ (growAxes old delta).flatten, c ∈ old.flatten ++ delta.flatten
- theorem grow_blocks_pool_subset (old delta : List (List (List (Candidate V)))) : ∀ c ∈ (growBlocks old delta).flatten.flatten, c ∈ old.flatten.flatten ++ delta.flatten.flatten
- theorem independent_grow (mode : Mode) (old delta : List (List (List (Candidate V)))) (prior : independentBlocks mode old = true) (fresh : deltaIndependent mode old delta = true) : independentBlock...
- theorem factor_solutions_append (mode : Mode) (old delta : List (List (List (Candidate V)))) : factorSolutions mode (old ++ delta) = factorSolutions mode old ++ factorSolutions mode delta
- theorem factored_decision_append (mode : Mode) (old delta : List (List (List (Candidate V)))) : factoredDecision mode (old ++ delta) = (factoredDecision mode old && factoredDecision mode delta)
- theorem cumulative_factor_certificate (mode : Mode) (old delta : List (List (List (Candidate V)))) (retained newFactors : List (List (List (Candidate V)))) (priorFactors : retained = factorSolution...
- theorem binary_factor_volume (count : Nat) : ProductSpace.volume (List.replicate count 2) = 2 ^ count
- theorem binary_family_count (mode : Mode) (blocks : List (List (List (Candidate V)))) (count : Nat) (lengths : (factorSolutions mode blocks).map List.length = List.replicate count 2) (independent :...

## subsumption/proof/ComponentSubsumptionControls.lean (27 declarations)

- theorem distinct_heads_disjoint_variables_have_four_witnesses : independentBlocks .multiset blocks = true ∧ (SingletonSubsumption.exhaustive .multiset (catalogues source targets)).length = 4
- theorem four_witness_family_is_not_unique : (SingletonSubsumption.exhaustive .multiset (catalogues source targets)).length ≠ 1
- theorem four_witness_family_decides_without_product : factoredDecision .multiset blocks = true
- theorem four_witness_raw_semantics : Subsumes .multiset source targets
- theorem unit_source_does_not_force_unique_target : (catalogue (p (.var 0)) [(0, p (.sym 10)), (1, p (.sym 11))]).length = 2
- theorem duplicate_occurrences_are_distinct_witnesses : (catalogue (p (.var 0)) [(0, p (.sym 10)), (1, p (.sym 10))]).length = 2
- theorem repeated_variable_conflict_rejects : derive (.app (.var 0) (.var 0)) (.app (.sym 10) (.sym 11)) = none
- theorem repeated_variable_agreement_retains_both_occurrences : derive (.app (.var 0) (.var 0)) (.app (.sym 10) (.sym 10)) = some [(0, .sym 10), (0, .sym 10)]
- theorem nested_function_match_is_derived : derive (.app (.sym 5) (.app (.sym 6) (.var 0))) (.app (.sym 5) (.app (.sym 6) (.app (.sym 7) (.var 9)))) = some [(0, .app (.sym 7) (.var 9))]
- theorem target_variables_are_rigid : derive (.sym 0) (.var 0) = none
- theorem local_successes_do_not_justify_shared_variable_split : factoredDecision .multiset wronglySplit = true ∧ independentBlocks .multiset wronglySplit = false
- theorem coupled_shared_variable_conflict_rejects : FirstOrderMatching.decision .multiset sharedSources sharedTargets = false
- theorem coupled_conflict_has_no_semantic_substitution : ¬ Subsumes .multiset sharedSources sharedTargets
- theorem multiset_reused_target_rejects : FirstOrderMatching.decision .multiset [p (.var 0), p (.var 1)] [(0, p (.sym 10))] = false
- theorem plain_reused_target_accepts : FirstOrderMatching.decision .plain [p (.var 0), p (.var 1)] [(0, p (.sym 10))] = true
- theorem negative_index_result_can_become_positive : query .multiset [[p (.sym 11)]] [(0, p (.sym 10))] = false ∧ query .multiset [[p (.sym 11)], [p (.var 0)]] [(0, p (.sym 10))] = true
- theorem target_append_can_invalidate_negative_pair_result : FirstOrderMatching.decision .multiset [p (.sym 10)] [(0, p (.sym 11))] = false ∧ FirstOrderMatching.decision .multiset [p (.sym 10)] [(0,...
- theorem polarity_is_part_of_matching_signature : catalogue (p (.var 0)) [(0, ⟨false, 0, .sym 10⟩)] = []
- theorem forged_binding_is_not_in_derived_catalogue : (⟨0, 0, [(0, Term.sym 99)]⟩ : Candidate Term) ∉ catalogue (p (.var 0)) [(0, p (.sym 10))]
- theorem unordered_equality_orientations_remain_distinct_generic_candidates : (SingletonSubsumption.exhaustive .plain [[(⟨0, 0, [(0, 10), (1, 11)]⟩ : Candidate Nat), ⟨0, 1, [(0, 11), (1, 10)]⟩]]).le...
- theorem identical_bindings_do_not_erase_orientation_identity : (SingletonSubsumption.exhaustive .plain [[(⟨0, 0, [(0, 10)]⟩ : Candidate Nat), ⟨0, 1, [(0, 10)]⟩]]).length = 2
- theorem empty_source_has_one_empty_selection : SingletonSubsumption.exhaustive .multiset (catalogues [] []) = [[]]
- theorem nonempty_source_empty_target_rejects : FirstOrderMatching.decision .multiset [p (.var 0)] [] = false
- theorem appended_alternatives_preserve_independence_by_delta_check : independentBlocks .multiset (growBlocks oldBlocks deltaBlocks) = true
- theorem appended_alternatives_expand_one_witness_to_four : (represented .multiset oldBlocks).length = 1 ∧ (represented .multiset (growBlocks oldBlocks deltaBlocks)).length = 4
- theorem fresh_shared_variable_breaks_delta_guard : deltaIndependent .multiset oldBlocks [[[]], [[(⟨3, 0, [(0, Term.sym 21)]⟩ : Candidate Term)]]] = false
- theorem dropped_source_row_fails_partition : (growBlocks oldBlocks []).flatten ≠ catalogues source oldTargets

## subsumption/proof/DeltaJoin.lean (11 declarations)

- theorem flatMap_perm_congr {B : Type} (xs : List A) (f g : A → List B) (same : ∀ x ∈ xs, (f x).Perm (g x)) : (xs.flatMap f).Perm (xs.flatMap g)
- theorem flatMap_append_perm {B : Type} (xs : List A) (f g : A → List B) : (xs.flatMap (fun x => f x ++ g x)).Perm (xs.flatMap f ++ xs.flatMap g)
- theorem configurations_grow_perm (axes : List (List A × List A)) : (ProductSpace.configurations (grownAxes axes)).Perm (ProductSpace.configurations (oldAxes axes) ++ freshConfigurations axes)
- theorem freshConfigurations_no_change (axes : List (List A)) : freshConfigurations (axes.map fun old => (old, [])) = []
- theorem raw_delta_count (axes : List (List A × List A)) : ProductSpace.volume ((grownAxes axes).map List.length) = ProductSpace.volume ((oldAxes axes).map List.length) + (freshConfigurations axes)....
- theorem partition_unique (axes : List (List A × List A)) (unique : ∀ choices ∈ grownAxes axes, choices.Nodup) : (ProductSpace.configurations (oldAxes axes)).Nodup ∧ (freshConfigurations axes).Nodup...
- theorem exhaustive_grow_perm (mode : Mode) (axes : List (List (Candidate V) × List (Candidate V))) : (exhaustive mode (grownAxes axes)).Perm (exhaustive mode (oldAxes axes) ++ freshSolutions mode a...
- theorem retained_factor_perm (mode : Mode) (axes : List (List (Candidate V) × List (Candidate V))) (oldFactor freshFactor result : List (List (Candidate V))) (prior : (exhaustive mode (oldAxes axes...
- theorem retained_count (mode : Mode) (axes : List (List (Candidate V) × List (Candidate V))) (oldFactor freshFactor : List (List (Candidate V))) (prior : (exhaustive mode (oldAxes axes)).Perm oldFa...
- theorem retained_membership (mode : Mode) (axes : List (List (Candidate V) × List (Candidate V))) (selected : List (Candidate V)) : selected ∈ exhaustive mode (grownAxes axes) ↔ selected ∈ exhausti...
- theorem retained_nonempty (mode : Mode) (axes : List (List (Candidate V) × List (Candidate V))) : !(exhaustive mode (grownAxes axes)).isEmpty = (!(exhaustive mode (oldAxes axes)).isEmpty || !(fresh...

## subsumption/proof/DeltaJoinControls.lean (12 declarations)

- theorem simultaneous_fresh_choices_are_needed : freshSolutions .multiset coupled = [[b, d]]
- theorem retained_old_solution : exhaustive .multiset (oldAxes coupled) = [[a, c]]
- theorem cumulative_coupled_factor : (exhaustive .multiset (grownAxes coupled)).Perm [[a, c], [b, d]]
- theorem cumulative_coupled_count : (exhaustive .multiset (grownAxes coupled)).length = 2
- theorem changing_only_one_axis_is_incomplete : onlyOneFresh = [] ∧ freshSolutions .multiset coupled ≠ []
- theorem overlapping_delta_branches_double_count : overlappingFresh = [[b, d], [b, d]] ∧ (freshSolutions .multiset coupled).length = 1
- theorem cannot_retain_only_the_old_factor : ¬ (exhaustive .multiset (grownAxes coupled)).Perm [[a, c]]
- theorem no_fresh_axes_keep_the_zero_axis_solution : exhaustive (V
- theorem empty_axis_can_gain_its_first_solution : exhaustive .plain (oldAxes [([], [a])]) = [] ∧ freshSolutions .plain [([], [a])] = [[a]]
- theorem equal_values_keep_occurrence_multiplicity : (exhaustive .plain (grownAxes [([a], [a])])).length = 2 ∧ (freshSolutions .plain [([a], [a])]).length = 1
- theorem multiset_delta_occupancy_is_checked : freshSolutions .multiset [([a], []), ([c], [colliding])] = [] ∧ freshSolutions .plain [([a], []), ([c], [colliding])] = [[a, colliding]]
- theorem removal_is_not_an_append_certificate : exhaustive .plain [[a]] ≠ exhaustive (V

## subsumption/proof/FirstOrderMatching.lean (38 declarations)

- theorem matches_append (σ : Nat → Term) (left right : List (Nat × Term)) : Matches σ (left ++ right) ↔ Matches σ left ∧ Matches σ right
- theorem collect_sound (pattern target : Term) (bindings : List (Nat × Term)) (collected : collect pattern target = some bindings) (σ : Nat → Term) (matched : Matches σ bindings) : substitute σ patt...
- theorem collect_complete (pattern target : Term) (σ : Nat → Term) (equal : substitute σ pattern = target) : ∃ bindings, collect pattern target = some bindings ∧ Matches σ bindings
- theorem matches_agree (σ : Nat → Term) (bindings : List (Nat × Term)) (matched : Matches σ bindings) : SingletonSubsumption.Agree bindings
- theorem assignment_matches (bindings : List (Nat × Term)) (consistent : SingletonSubsumption.Agree bindings) : Matches (assignment bindings) bindings
- theorem derive_some (pattern target : Term) (bindings : List (Nat × Term)) : derive pattern target = some bindings ↔ collect pattern target = some bindings ∧ SingletonSubsumption.Agree bindings
- theorem derive_sound (pattern target : Term) (bindings : List (Nat × Term)) (derived : derive pattern target = some bindings) : substitute (assignment bindings) pattern = target
- theorem derive_complete (pattern target : Term) (σ : Nat → Term) (equal : substitute σ pattern = target) : ∃ bindings, derive pattern target = some bindings ∧ Matches σ bindings
- theorem derive_accepts_exact (pattern target : Term) : (∃ bindings, derive pattern target = some bindings) ↔ ∃ σ, substitute σ pattern = target
- theorem derive_rejects_exact (pattern target : Term) : derive pattern target = none ↔ ¬ ∃ σ, substitute σ pattern = target
- theorem collect_variables (pattern target : Term) (bindings : List (Nat × Term)) (collected : collect pattern target = some bindings) : bindings.map Prod.fst = variables pattern
- theorem match_unique_on_source (pattern target : Term) (σ τ : Nat → Term) (first : substitute σ pattern = target) (second : substitute τ pattern = target) : ∀ x ∈ variables pattern, σ x = τ x
- theorem candidate_some (source : Literal) (target : Nat × Literal) (result : SingletonSubsumption.Candidate Term) : candidate source target = some result ↔ source.positive = target.2.positive ∧ sou...
- theorem catalogue_exact (source : Literal) (targets : List (Nat × Literal)) (result : SingletonSubsumption.Candidate Term) : result ∈ catalogue source targets ↔ ∃ target ∈ targets, source.positive ...
- theorem catalogue_append (source : Literal) (old delta : List (Nat × Literal)) : catalogue source (old ++ delta) = catalogue source old ++ catalogue source delta
- theorem catalogues_append (sources : List Literal) (old delta : List (Nat × Literal)) : catalogues sources (old ++ delta) = appendCatalogues (catalogues sources old) (catalogues sources delta)
- theorem extend_catalogue_certificate (sources : List Literal) (old delta : List (Nat × Literal)) (retained computedDelta : List (List (SingletonSubsumption.Candidate Term))) (prior : retained = cat...
- theorem catalogue_append_associative (source : Literal) (old first second : List (Nat × Literal)) : catalogue source ((old ++ first) ++ second) = catalogue source old ++ (catalogue source first ++ ...
- theorem catalogue_sound (source : Literal) (targets : List (Nat × Literal)) (result : SingletonSubsumption.Candidate Term) (present : result ∈ catalogue source targets) : ∃ target ∈ targets, result...
- theorem catalogue_complete (source : Literal) (targets : List (Nat × Literal)) (target : Nat × Literal) (present : target ∈ targets) (polarity : source.positive = target.2.positive) (head : source....
- theorem catalogue_binding_domain (source : Literal) (targets : List (Nat × Literal)) (result : SingletonSubsumption.Candidate Term) (present : result ∈ catalogue source targets) : result.bindings.m...
- theorem catalogue_matches (source : Literal) (targets : List (Nat × Literal)) (result : SingletonSubsumption.Candidate Term) (present : result ∈ catalogue source targets) (σ : Nat → Term) (extensio...
- theorem selected_matches_of_fits (sources : List Literal) (targets : List (Nat × Literal)) (selected : List (SingletonSubsumption.Candidate Term)) (fits : ProductSpace.Fits (catalogues sources targ...
- theorem exhaustive_sound (mode : SingletonSubsumption.Mode) (sources : List Literal) (targets : List (Nat × Literal)) (selected : List (SingletonSubsumption.Candidate Term)) (present : selected ∈ S...
- theorem selected_matches_complete (sources : List Literal) (targets : List (Nat × Literal)) (selected : List (SingletonSubsumption.Candidate Term)) (σ : Nat → Term) (matched : SelectedMatches σ tar...
- theorem exhaustive_complete (mode : SingletonSubsumption.Mode) (sources : List Literal) (targets : List (Nat × Literal)) (subsumes : Subsumes mode sources targets) : ∃ computed, computed ∈ Singleto...
- theorem exhaustive_accepts_exact (mode : SingletonSubsumption.Mode) (sources : List Literal) (targets : List (Nat × Literal)) : (∃ selected, selected ∈ SingletonSubsumption.exhaustive mode (catalog...
- theorem exhaustive_empty_exact (mode : SingletonSubsumption.Mode) (sources : List Literal) (targets : List (Nat × Literal)) : SingletonSubsumption.exhaustive mode (catalogues sources targets) = [] ...
- theorem selected_matches_permute (sources reordered : List Literal) (permutation : sources.Perm reordered) (targets : List (Nat × Literal)) (σ : Nat → Term) (selected : List (SingletonSubsumption.C...
- theorem subsumes_permute_forward (mode : SingletonSubsumption.Mode) (sources reordered : List Literal) (permutation : sources.Perm reordered) (targets : List (Nat × Literal)) (subsumes : Subsumes m...
- theorem subsumes_permute (mode : SingletonSubsumption.Mode) (sources reordered : List Literal) (permutation : sources.Perm reordered) (targets : List (Nat × Literal)) : Subsumes mode sources target...
- theorem selected_matches_target_mono (sources : List Literal) (old newer : List (Nat × Literal)) (included : ∀ target ∈ old, target ∈ newer) (σ : Nat → Term) (selected : List (SingletonSubsumption....
- theorem subsumes_target_append (mode : SingletonSubsumption.Mode) (sources : List Literal) (old delta : List (Nat × Literal)) (subsumes : Subsumes mode sources old) : Subsumes mode sources (old ++ ...
- theorem decision_exact (mode : SingletonSubsumption.Mode) (sources : List Literal) (targets : List (Nat × Literal)) : decision mode sources targets = true ↔ Subsumes mode sources targets
- theorem query_exact (mode : SingletonSubsumption.Mode) (candidates : List (List Literal)) (target : List (Nat × Literal)) : query mode candidates target = true ↔ ∃ source ∈ candidates, Subsumes mod...
- theorem query_append (mode : SingletonSubsumption.Mode) (old delta : List (List Literal)) (target : List (Nat × Literal)) : query mode (old ++ delta) target = (query mode old target || query mode d...
- theorem query_retain_positive (mode : SingletonSubsumption.Mode) (old delta : List (List Literal)) (target : List (Nat × Literal)) (positive : query mode old target = true) : query mode (old ++ del...
- theorem query_extend_negative (mode : SingletonSubsumption.Mode) (old delta : List (List Literal)) (target : List (Nat × Literal)) (prior : query mode old target = false) (fresh : query mode delta ...

## subsumption/proof/ProductSpace.lean (9 declarations)

- theorem configurations_exact (axes : List (List A)) (config : List A) : config ∈ configurations axes ↔ Fits axes config
- theorem fits_length (axes : List (List A)) (config : List A) (fits : Fits axes config) : config.length = axes.length
- theorem configurations_length (axes : List (List A)) : (configurations axes).length = volume (axes.map List.length)
- theorem configurations_nodup (axes : List (List A)) (unique : ∀ choices ∈ axes, choices.Nodup) : (configurations axes).Nodup
- theorem boundedSpace_exact (bounds config : List Nat) : config ∈ boundedSpace bounds ↔ Within bounds config
- theorem boundedSpace_length (bounds : List Nat) : (boundedSpace bounds).length = volume bounds
- theorem boundedSpace_nodup (bounds : List Nat) : (boundedSpace bounds).Nodup
- theorem boundedSpace_config_length (bounds config : List Nat) (present : config ∈ boundedSpace bounds) : config.length = bounds.length
- theorem zero_axes_exact : boundedSpace [] = [[]]

## subsumption/proof/SingletonSubsumption.lean (34 declarations)

- theorem agree_exact (bindings : List (Nat × V)) : agree bindings = true ↔ Agree bindings
- theorem lookup_of_agree (bindings : List (Nat × V)) (consistent : Agree bindings) (variableId : Nat) (value : V) (present : (variableId, value) ∈ bindings) : lookup variableId bindings = some value
- theorem agreement_constructs_substitution (bindings : List (Nat × V)) : agree bindings = true ↔ ∃ substitution, Extends substitution bindings
- theorem admissible_exact (mode : Mode) (selected : List (Candidate V)) : admissible mode selected = true ↔ (∃ substitution, Extends substitution (selected.flatMap Candidate.bindings)) ∧ Occupancy m...
- theorem exhaustive_exact (mode : Mode) (catalogues : List (List (Candidate V))) (selected : List (Candidate V)) : selected ∈ exhaustive mode catalogues ↔ ProductSpace.Fits catalogues selected ∧ (∃ ...
- theorem singleton_cartesian (selected : List (Candidate V)) : ProductSpace.configurations (selected.map (fun candidate => [candidate])) = [selected]
- theorem singleton_exhaustive (mode : Mode) (selected : List (Candidate V)) : exhaustive mode (selected.map (fun candidate => [candidate])) = if admissible mode selected then [selected] else []
- theorem empty_candidate_rejects (mode : Mode) (left right : List (List (Candidate V))) : exhaustive mode (left ++ [] :: right) = []
- theorem conflicting_bindings_reject (mode : Mode) (selected : List (Candidate V)) (a b : Nat × V) (ha : a ∈ selected.flatMap Candidate.bindings) (hb : b ∈ selected.flatMap Candidate.bindings) (same...
- theorem multiset_collision_rejects (selected : List (Candidate V)) (collision : ¬ (selected.map Candidate.target).Nodup) : exhaustive .multiset (selected.map (fun candidate => [candidate])) = []
- theorem occupied_forbids_extension (mode : Mode) (chosenPrefix : List (Candidate V)) (candidate : Candidate V) (suffix : List (Candidate V)) (collision : occupied mode chosenPrefix candidate = true...
- theorem completions_singleton (mode : Mode) (chosenPrefix : List (Candidate V)) (candidate : Candidate V) (rest : List (List (Candidate V))) : completions mode chosenPrefix ([candidate] :: rest) = ...
- theorem completions_collision (mode : Mode) (chosenPrefix : List (Candidate V)) (candidate : Candidate V) (rest : List (List (Candidate V))) (collision : occupied mode chosenPrefix candidate = true...
- theorem directAux_contract (mode : Mode) (chosenPrefix : List (Candidate V)) (catalogues : List (List (Candidate V))) : Contract (directAux mode chosenPrefix catalogues) (completions mode chosenPre...
- theorem direct_contract (mode : Mode) (catalogues : List (List (Candidate V))) : Contract (direct mode catalogues) (exhaustive mode catalogues)
- theorem direct_accept_exact (mode : Mode) (catalogues : List (List (Candidate V))) (selected : List (Candidate V)) (accepted : direct mode catalogues = .accept selected) : exhaustive mode catalogue...
- theorem direct_reject_exact (mode : Mode) (catalogues : List (List (Candidate V))) (rejected : direct mode catalogues = .reject) : exhaustive mode catalogues = []
- theorem singleton_never_falls_back (mode : Mode) (chosenPrefix selected : List (Candidate V)) : directAux mode chosenPrefix (selected.map (fun candidate => [candidate])) ≠ .fallback
- theorem direct_singleton_exact (mode : Mode) (selected : List (Candidate V)) : direct mode (selected.map (fun candidate => [candidate])) = if admissible mode selected then .accept selected else .re...
- theorem solve_exact (mode : Mode) (catalogues : List (List (Candidate V))) : solve mode catalogues = exhaustive mode catalogues
- theorem ambiguity_falls_back (mode : Mode) (chosenPrefix : List (Candidate V)) (first second : Candidate V) (more : List (Candidate V)) (rest : List (List (Candidate V))) : directAux mode chosenPre...
- theorem shared_bindings_accept_multiset : direct .multiset [[match0], [match1]] = .accept [match0, match1]
- theorem conflicting_shared_bindings_reject : direct .plain [[match0], [conflicting]] = .reject
- theorem reused_occurrence_accepts_plain : direct .plain [[match0], [match0]] = .accept [match0, match0]
- theorem reused_occurrence_rejects_multiset : direct .multiset [[match0], [match0]] = .reject
- theorem forced_collision_precedes_later_ambiguity : direct .multiset [[match0], [match0], [match0, match1]] = .reject
- theorem different_orientations_fall_back : direct .plain [[match0, reversed]] = .fallback
- theorem identical_binding_orientations_still_fall_back : direct .plain [[match0, sameReversed]] = .fallback
- theorem duplicate_catalogue_entries_still_fall_back : direct .plain [[match0, match0]] = .fallback
- theorem ambiguity_can_have_one_global_solution : direct .plain [[match0, reversed], [match1]] = .fallback ∧ exhaustive .plain [[match0, reversed], [match1]] = [[match0, match1]]
- theorem ambiguity_can_hide_later_empty_catalogue : direct .plain [[match0, reversed], []] = .fallback ∧ exhaustive .plain [[match0, reversed], []] = []
- theorem empty_catalogue_rejects_direct : direct .plain [[match0], []] = .reject
- theorem no_source_literals_accept : direct .multiset ([] : List (List (Candidate Nat))) = .accept []
- theorem internal_binding_conflict_rejects : direct .plain [[(⟨0, 0, [(0, 10), (0, 20)]⟩ : Candidate Nat)]] = .reject

## subsumption/proof/SubsumptionOrder.lean (12 declarations)

- theorem bindings_member_permute (left right : List (Candidate V)) (permutation : left.Perm right) (binding : Nat × V) : binding ∈ left.flatMap Candidate.bindings ↔ binding ∈ right.flatMap Candidate...
- theorem agree_permute (left right : List (Candidate V)) (permutation : left.Perm right) : Agree (left.flatMap Candidate.bindings) ↔ Agree (right.flatMap Candidate.bindings)
- theorem admissible_permute (mode : Mode) (left right : List (Candidate V)) (permutation : left.Perm right) : admissible mode left = admissible mode right
- theorem completions_prefix_count (mode : Mode) (left right : List (Candidate V)) (permutation : left.Perm right) (axes : List (List (Candidate V))) : (completions mode left axes).length = (completi...
- theorem completions_cons (mode : Mode) (prior : List (Candidate V)) (choices : List (Candidate V)) (rest : List (List (Candidate V))) : completions mode prior (choices :: rest) = choices.flatMap fu...
- theorem sum_map_zero {A : Type} (xs : List A) : (xs.map fun _ => (0 : Nat)).sum = 0
- theorem sum_map_add {A : Type} (xs : List A) (f g : A → Nat) : (xs.map fun x => f x + g x).sum = (xs.map f).sum + (xs.map g).sum
- theorem sum_swap {A B : Type} (xs : List A) (ys : List B) (f : A → B → Nat) : (xs.map fun x => (ys.map fun y => f x y).sum).sum = (ys.map fun y => (xs.map fun x => f x y).sum).sum
- theorem completions_count_permute (mode : Mode) (left right : List (List (Candidate V))) (permutation : left.Perm right) (prior : List (Candidate V)) : (completions mode prior left).length = (compl...
- theorem exhaustive_count_permute (mode : Mode) (left right : List (List (Candidate V))) (permutation : left.Perm right) : (exhaustive mode left).length = (exhaustive mode right).length
- theorem raw_source_count_permute (mode : Mode) (sources grouped : List FirstOrderMatching.Literal) (permutation : grouped.Perm sources) (targets : List (Nat × FirstOrderMatching.Literal)) : (exhaus...
- theorem original_order_count (mode : Mode) (sources grouped : List FirstOrderMatching.Literal) (permutation : grouped.Perm sources) (targets : List (Nat × FirstOrderMatching.Literal)) (blocks : Lis...

## subsumption/receipts/SPG_326c58a4c1129d0a_10dcfcc8606c9248c1a0de01df8028ad16b05ee7d45da5d790233180d17542c6.lean (5 declarations)

- theorem before_length : before.length = 300
- theorem history_length : history.length = 318
- theorem semantic_record_0_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_0) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_1_located : StableProvenance.lookup delta 14 = some semantic_record_1
- theorem semantic_record_1_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_1) = true ∧ Traceability.contributor StableProvenance.lift history...

## subsumption/receipts/SPG_326c58a4c1129d0a_1df4308eba2bfee189586075f585d8a43dcc574c88ea5920a6e56dbd60717e51.lean (11 declarations)

- theorem before_length : before.length = 546
- theorem history_length : history.length = 583
- theorem semantic_record_0_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_0) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_1_located : StableProvenance.lookup delta 10 = some semantic_record_1
- theorem semantic_record_1_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_1) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_2_located : StableProvenance.lookup delta 33 = some semantic_record_2
- theorem semantic_record_2_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_2) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_3_located : StableProvenance.lookup delta 32 = some semantic_record_3
- theorem semantic_record_3_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_3) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_4_located : StableProvenance.lookup delta 35 = some semantic_record_4
- theorem semantic_record_4_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_4) = true ∧ Traceability.contributor StableProvenance.lift history...

## subsumption/receipts/SPG_326c58a4c1129d0a_2912718616aaec779ba1c111b70b73e58d035a20c58fde943fc7ca7da78442ae.lean (5 declarations)

- theorem before_length : before.length = 282
- theorem history_length : history.length = 300
- theorem semantic_record_0_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_0) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_1_located : StableProvenance.lookup delta 14 = some semantic_record_1
- theorem semantic_record_1_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_1) = true ∧ Traceability.contributor StableProvenance.lift history...

## subsumption/receipts/SPG_326c58a4c1129d0a_47505a988b6329769d72f55070a43220364fe9253547fe84fc914f3064d63a13.lean (11 declarations)

- theorem before_length : before.length = 382
- theorem history_length : history.length = 414
- theorem semantic_record_0_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_0) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_1_located : StableProvenance.lookup delta 5 = some semantic_record_1
- theorem semantic_record_1_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_1) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_2_located : StableProvenance.lookup delta 28 = some semantic_record_2
- theorem semantic_record_2_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_2) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_3_located : StableProvenance.lookup delta 27 = some semantic_record_3
- theorem semantic_record_3_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_3) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_4_located : StableProvenance.lookup delta 30 = some semantic_record_4
- theorem semantic_record_4_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_4) = true ∧ Traceability.contributor StableProvenance.lift history...

## subsumption/receipts/SPG_326c58a4c1129d0a_4fd49092034c47a413ce313fd5bae202fecd58205e6273c25e387e08d2b5ab00.lean (5 declarations)

- theorem before_length : before.length = 336
- theorem history_length : history.length = 351
- theorem semantic_record_0_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_0) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_1_located : StableProvenance.lookup delta 11 = some semantic_record_1
- theorem semantic_record_1_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_1) = true ∧ Traceability.contributor StableProvenance.lift history...

## subsumption/receipts/SPG_326c58a4c1129d0a_566b418fa21d93e363acc4f86833fb0731bf07793ef25837693e71eedda9a49d.lean (7 declarations)

- theorem before_length : before.length = 414
- theorem history_length : history.length = 436
- theorem semantic_record_0_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_0) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_1_located : StableProvenance.lookup delta 17 = some semantic_record_1
- theorem semantic_record_1_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_1) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_2_located : StableProvenance.lookup delta 20 = some semantic_record_2
- theorem semantic_record_2_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_2) = true ∧ Traceability.contributor StableProvenance.lift history...

## subsumption/receipts/SPG_326c58a4c1129d0a_6e6f7bb16c43e9e27d778ad0dbb219d2ef37e9b04df4e8872dcf3336f9d7c0ea.lean (7 declarations)

- theorem before_length : before.length = 436
- theorem history_length : history.length = 458
- theorem semantic_record_0_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_0) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_1_located : StableProvenance.lookup delta 17 = some semantic_record_1
- theorem semantic_record_1_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_1) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_2_located : StableProvenance.lookup delta 20 = some semantic_record_2
- theorem semantic_record_2_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_2) = true ∧ Traceability.contributor StableProvenance.lift history...

## subsumption/receipts/SPG_326c58a4c1129d0a_73f919cf711c0550751273cec6e3d01529610d75d0e5d736c350fb5aafab84df.lean (7 declarations)

- theorem before_length : before.length = 458
- theorem history_length : history.length = 480
- theorem semantic_record_0_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_0) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_1_located : StableProvenance.lookup delta 17 = some semantic_record_1
- theorem semantic_record_1_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_1) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_2_located : StableProvenance.lookup delta 20 = some semantic_record_2
- theorem semantic_record_2_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_2) = true ∧ Traceability.contributor StableProvenance.lift history...

## subsumption/receipts/SPG_326c58a4c1129d0a_825ce459e457d9d598f13b045ba9a1fba8605b8e6952a5197895b5e17d7273ce.lean (5 declarations)

- theorem before_length : before.length = 0
- theorem history_length : history.length = 59
- theorem semantic_record_0_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_0) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_1_located : StableProvenance.lookup delta 55 = some semantic_record_1
- theorem semantic_record_1_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_1) = true ∧ Traceability.contributor StableProvenance.lift history...

## subsumption/receipts/SPG_326c58a4c1129d0a_845bf5db9bde55dc1bc850968abfeb9dc654309d47f17ee08561ca253671785e.lean (5 declarations)

- theorem before_length : before.length = 168
- theorem history_length : history.length = 220
- theorem semantic_record_0_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_0) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_1_located : StableProvenance.lookup delta 48 = some semantic_record_1
- theorem semantic_record_1_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_1) = true ∧ Traceability.contributor StableProvenance.lift history...

## subsumption/receipts/SPG_326c58a4c1129d0a_872d940ca864845040c2a415979122427706f988e5947a7078dc38062c906be9.lean (7 declarations)

- theorem before_length : before.length = 502
- theorem history_length : history.length = 524
- theorem semantic_record_0_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_0) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_1_located : StableProvenance.lookup delta 17 = some semantic_record_1
- theorem semantic_record_1_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_1) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_2_located : StableProvenance.lookup delta 20 = some semantic_record_2
- theorem semantic_record_2_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_2) = true ∧ Traceability.contributor StableProvenance.lift history...

## subsumption/receipts/SPG_326c58a4c1129d0a_8c59d1b572ef5d980cb29ba106f58ed13459486afa5e68dfe81420506efb7a44.lean (5 declarations)

- theorem before_length : before.length = 59
- theorem history_length : history.length = 168
- theorem semantic_record_0_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_0) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_1_located : StableProvenance.lookup delta 105 = some semantic_record_1
- theorem semantic_record_1_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_1) = true ∧ Traceability.contributor StableProvenance.lift history...

## subsumption/receipts/SPG_326c58a4c1129d0a_8da749454832d6b40980fd40a24614c570f0bb3cc5224d2695ae5d2ca6278398.lean (7 declarations)

- theorem before_length : before.length = 480
- theorem history_length : history.length = 502
- theorem semantic_record_0_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_0) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_1_located : StableProvenance.lookup delta 17 = some semantic_record_1
- theorem semantic_record_1_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_1) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_2_located : StableProvenance.lookup delta 20 = some semantic_record_2
- theorem semantic_record_2_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_2) = true ∧ Traceability.contributor StableProvenance.lift history...

## subsumption/receipts/SPG_326c58a4c1129d0a_ada9ebe854153f443b872d5e06de01330993e32b6b991e911293d6ee3de095b1.lean (7 declarations)

- theorem before_length : before.length = 524
- theorem history_length : history.length = 546
- theorem semantic_record_0_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_0) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_1_located : StableProvenance.lookup delta 17 = some semantic_record_1
- theorem semantic_record_1_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_1) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_2_located : StableProvenance.lookup delta 20 = some semantic_record_2
- theorem semantic_record_2_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_2) = true ∧ Traceability.contributor StableProvenance.lift history...

## subsumption/receipts/SPG_326c58a4c1129d0a_b9e8e482dd73d3ac60f4e06e115f768d36f6da68f39294a47c2700f00f620755.lean (5 declarations)

- theorem before_length : before.length = 318
- theorem history_length : history.length = 336
- theorem semantic_record_0_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_0) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_1_located : StableProvenance.lookup delta 14 = some semantic_record_1
- theorem semantic_record_1_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_1) = true ∧ Traceability.contributor StableProvenance.lift history...

## subsumption/receipts/SPG_326c58a4c1129d0a_bcd233191c10411b9859bd3d2f2187a78ed4a774e457802c302c6dd554a772f9.lean (11 declarations)

- theorem before_length : before.length = 351
- theorem history_length : history.length = 382
- theorem semantic_record_0_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_0) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_1_located : StableProvenance.lookup delta 7 = some semantic_record_1
- theorem semantic_record_1_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_1) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_2_located : StableProvenance.lookup delta 27 = some semantic_record_2
- theorem semantic_record_2_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_2) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_3_located : StableProvenance.lookup delta 26 = some semantic_record_3
- theorem semantic_record_3_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_3) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_4_located : StableProvenance.lookup delta 29 = some semantic_record_4
- theorem semantic_record_4_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_4) = true ∧ Traceability.contributor StableProvenance.lift history...

## subsumption/receipts/SPG_326c58a4c1129d0a_c01964601496bf91f1e5df1a052b52a8abc96f449e23c9ba740bb3cbf15bfa39.lean (5 declarations)

- theorem before_length : before.length = 220
- theorem history_length : history.length = 269
- theorem semantic_record_0_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_0) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_1_located : StableProvenance.lookup delta 45 = some semantic_record_1
- theorem semantic_record_1_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_1) = true ∧ Traceability.contributor StableProvenance.lift history...

## subsumption/receipts/SPG_326c58a4c1129d0a_d481e051c5d77818b54b2502018f60966c48654871d4793a300125b1b7546c9a.lean (5 declarations)

- theorem before_length : before.length = 269
- theorem history_length : history.length = 282
- theorem semantic_record_0_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_0) = true ∧ Traceability.contributor StableProvenance.lift history...
- theorem semantic_record_1_located : StableProvenance.lookup delta 9 = some semantic_record_1
- theorem semantic_record_1_bound : (Traceability.fold StableProvenance.lift history).edges (StableProvenance.encode semantic_record_1) = true ∧ Traceability.contributor StableProvenance.lift history...

## subsumption/receipts/SQ_326c58a4c1129d0a_26fe6a2e2888bac62a3976645b04502d3a1b6b0d075926b2d638a824fe0716ed.lean (10 declarations)

- theorem coverage_identity_checked : claimedCoverage = selected
- theorem selected_distinct : selected.Nodup
- theorem selector_suffix_checked : run SQ_326c58a4c1129d0a_a69d72da6bcd4713def086a6e3e6ee5371502314c0832d712e0f5c6f6294109a.selectionState selectorSuffix = some selectionState
- theorem history_checked : run initial actions = some selectionState
- theorem selection_checked : (active selectionState).Perm selected
- theorem retained_table_valid : TableValid mode targets registry oldRows
- theorem coverage_patch_checked : (patch oldSelected added removed).Perm selected
- theorem coverage_checked : covered rows selected = true
- theorem history_result_proven : runQuery rows actions = some claimedHolds ∧ (claimedHolds = true ↔ SemanticQuery mode targets registry (active selectionState))
- theorem witnesses_proven : ∀ id, id ∈ claimedWitnesses ↔ id ∈ selected ∧ ∃ sources, lookupClause registry id = some sources ∧ Subsumes mode sources targets

## subsumption/receipts/SQ_326c58a4c1129d0a_721fca5a8e0078b2e396acd4e1ba0eb3ea5d0446f6811ccc781ab080811d960b.lean (10 declarations)

- theorem coverage_identity_checked : claimedCoverage = selected
- theorem selected_distinct : selected.Nodup
- theorem selector_suffix_checked : run SQ_326c58a4c1129d0a_a8a7970610a7fee17df55cd860bdddaa40523d999ac513819d6bbaa3bc3fbf3d.selectionState selectorSuffix = some selectionState
- theorem history_checked : run initial actions = some selectionState
- theorem selection_checked : (active selectionState).Perm selected
- theorem retained_table_valid : TableValid mode targets registry oldRows
- theorem coverage_patch_checked : (patch oldSelected added removed).Perm selected
- theorem coverage_checked : covered rows selected = true
- theorem history_result_proven : runQuery rows actions = some claimedHolds ∧ (claimedHolds = true ↔ SemanticQuery mode targets registry (active selectionState))
- theorem witnesses_proven : ∀ id, id ∈ claimedWitnesses ↔ id ∈ selected ∧ ∃ sources, lookupClause registry id = some sources ∧ Subsumes mode sources targets

## subsumption/receipts/SQ_326c58a4c1129d0a_7af3edd66efdd1609e406b5d6d4d1577f11f57001bea92bff6ccc04d8831fbea.lean (12 declarations)

- theorem coverage_identity_checked : claimedCoverage = selected
- theorem selected_distinct : selected.Nodup
- theorem selector_suffix_checked : run SQ_326c58a4c1129d0a_e10550f1241ced0ad0aa13595ea7e455b033b2406a8d91de318a868dc823157a.selectionState selectorSuffix = some selectionState
- theorem history_checked : run initial actions = some selectionState
- theorem selection_checked : (active selectionState).Perm selected
- theorem row_0_valid : lookupClause registry row_0.id = some row_0.sources ∧ (Subsumes mode row_0.sources targets ↔ row_0.holds = true)
- theorem retained_table_valid : TableValid mode targets registry oldRows
- theorem table_valid : TableValid mode targets registry rows
- theorem coverage_patch_checked : (patch oldSelected added removed).Perm selected
- theorem coverage_checked : covered rows selected = true
- theorem history_result_proven : runQuery rows actions = some claimedHolds ∧ (claimedHolds = true ↔ SemanticQuery mode targets registry (active selectionState))
- theorem witnesses_proven : ∀ id, id ∈ claimedWitnesses ↔ id ∈ selected ∧ ∃ sources, lookupClause registry id = some sources ∧ Subsumes mode sources targets

## subsumption/receipts/SQ_326c58a4c1129d0a_7b1a860faac9f671f74cc059b4102d8f276447812dbc7bb2e9bbe013eb1cccef.lean (10 declarations)

- theorem coverage_identity_checked : claimedCoverage = selected
- theorem selected_distinct : selected.Nodup
- theorem selector_suffix_checked : run SQ_326c58a4c1129d0a_721fca5a8e0078b2e396acd4e1ba0eb3ea5d0446f6811ccc781ab080811d960b.selectionState selectorSuffix = some selectionState
- theorem history_checked : run initial actions = some selectionState
- theorem selection_checked : (active selectionState).Perm selected
- theorem retained_table_valid : TableValid mode targets registry oldRows
- theorem coverage_patch_checked : (patch oldSelected added removed).Perm selected
- theorem coverage_checked : covered rows selected = true
- theorem history_result_proven : runQuery rows actions = some claimedHolds ∧ (claimedHolds = true ↔ SemanticQuery mode targets registry (active selectionState))
- theorem witnesses_proven : ∀ id, id ∈ claimedWitnesses ↔ id ∈ selected ∧ ∃ sources, lookupClause registry id = some sources ∧ Subsumes mode sources targets

## subsumption/receipts/SQ_326c58a4c1129d0a_924a68f93ee9275789fd3d06e2c8fdaf8f063a2c8699f36f9fc47f132ce6f71c.lean (10 declarations)

- theorem coverage_identity_checked : claimedCoverage = selected
- theorem selected_distinct : selected.Nodup
- theorem selector_suffix_checked : run SQ_326c58a4c1129d0a_7af3edd66efdd1609e406b5d6d4d1577f11f57001bea92bff6ccc04d8831fbea.selectionState selectorSuffix = some selectionState
- theorem history_checked : run initial actions = some selectionState
- theorem selection_checked : (active selectionState).Perm selected
- theorem retained_table_valid : TableValid mode targets registry oldRows
- theorem coverage_patch_checked : (patch oldSelected added removed).Perm selected
- theorem coverage_checked : covered rows selected = true
- theorem history_result_proven : runQuery rows actions = some claimedHolds ∧ (claimedHolds = true ↔ SemanticQuery mode targets registry (active selectionState))
- theorem witnesses_proven : ∀ id, id ∈ claimedWitnesses ↔ id ∈ selected ∧ ∃ sources, lookupClause registry id = some sources ∧ Subsumes mode sources targets

## subsumption/receipts/SQ_326c58a4c1129d0a_a69d72da6bcd4713def086a6e3e6ee5371502314c0832d712e0f5c6f6294109a.lean (10 declarations)

- theorem coverage_identity_checked : claimedCoverage = selected
- theorem selected_distinct : selected.Nodup
- theorem selector_suffix_checked : run SQ_326c58a4c1129d0a_7b1a860faac9f671f74cc059b4102d8f276447812dbc7bb2e9bbe013eb1cccef.selectionState selectorSuffix = some selectionState
- theorem history_checked : run initial actions = some selectionState
- theorem selection_checked : (active selectionState).Perm selected
- theorem retained_table_valid : TableValid mode targets registry oldRows
- theorem coverage_patch_checked : (patch oldSelected added removed).Perm selected
- theorem coverage_checked : covered rows selected = true
- theorem history_result_proven : runQuery rows actions = some claimedHolds ∧ (claimedHolds = true ↔ SemanticQuery mode targets registry (active selectionState))
- theorem witnesses_proven : ∀ id, id ∈ claimedWitnesses ↔ id ∈ selected ∧ ∃ sources, lookupClause registry id = some sources ∧ Subsumes mode sources targets

## subsumption/receipts/SQ_326c58a4c1129d0a_a8a7970610a7fee17df55cd860bdddaa40523d999ac513819d6bbaa3bc3fbf3d.lean (10 declarations)

- theorem coverage_identity_checked : claimedCoverage = selected
- theorem selected_distinct : selected.Nodup
- theorem selector_suffix_checked : run SQ_326c58a4c1129d0a_924a68f93ee9275789fd3d06e2c8fdaf8f063a2c8699f36f9fc47f132ce6f71c.selectionState selectorSuffix = some selectionState
- theorem history_checked : run initial actions = some selectionState
- theorem selection_checked : (active selectionState).Perm selected
- theorem retained_table_valid : TableValid mode targets registry oldRows
- theorem coverage_patch_checked : (patch oldSelected added removed).Perm selected
- theorem coverage_checked : covered rows selected = true
- theorem history_result_proven : runQuery rows actions = some claimedHolds ∧ (claimedHolds = true ↔ SemanticQuery mode targets registry (active selectionState))
- theorem witnesses_proven : ∀ id, id ∈ claimedWitnesses ↔ id ∈ selected ∧ ∃ sources, lookupClause registry id = some sources ∧ Subsumes mode sources targets

## subsumption/receipts/SQ_326c58a4c1129d0a_acc6251a6c11ea2d71f8375fe7e906f2d9a4fb539b3f28767244db72e6dd9b16.lean (12 declarations)

- theorem coverage_identity_checked : claimedCoverage = selected
- theorem selected_distinct : selected.Nodup
- theorem selector_suffix_checked : run SQ_326c58a4c1129d0a_26fe6a2e2888bac62a3976645b04502d3a1b6b0d075926b2d638a824fe0716ed.selectionState selectorSuffix = some selectionState
- theorem history_checked : run initial actions = some selectionState
- theorem selection_checked : (active selectionState).Perm selected
- theorem row_0_valid : lookupClause registry row_0.id = some row_0.sources ∧ (Subsumes mode row_0.sources targets ↔ row_0.holds = true)
- theorem retained_table_valid : TableValid mode targets registry oldRows
- theorem table_valid : TableValid mode targets registry rows
- theorem coverage_patch_checked : (patch oldSelected added removed).Perm selected
- theorem coverage_checked : covered rows selected = true
- theorem history_result_proven : runQuery rows actions = some claimedHolds ∧ (claimedHolds = true ↔ SemanticQuery mode targets registry (active selectionState))
- theorem witnesses_proven : ∀ id, id ∈ claimedWitnesses ↔ id ∈ selected ∧ ∃ sources, lookupClause registry id = some sources ∧ Subsumes mode sources targets

## subsumption/receipts/SQ_326c58a4c1129d0a_e10550f1241ced0ad0aa13595ea7e455b033b2406a8d91de318a868dc823157a.lean (12 declarations)

- theorem coverage_identity_checked : claimedCoverage = selected
- theorem selected_distinct : selected.Nodup
- theorem history_checked : run initial actions = some selectionState
- theorem revision_checked : selectionState.current = claimedRevision
- theorem selection_checked : (active selectionState).Perm selected
- theorem row_0_valid : lookupClause registry row_0.id = some row_0.sources ∧ (Subsumes mode row_0.sources targets ↔ row_0.holds = true)
- theorem retained_table_valid : TableValid mode targets registry oldRows
- theorem table_valid : TableValid mode targets registry rows
- theorem coverage_patch_checked : (patch oldSelected added removed).Perm selected
- theorem coverage_checked : covered rows selected = true
- theorem history_result_proven : runQuery rows actions = some claimedHolds ∧ (claimedHolds = true ↔ SemanticQuery mode targets registry (active selectionState))
- theorem witnesses_proven : ∀ id, id ∈ claimedWitnesses ↔ id ∈ selected ∧ ∃ sources, lookupClause registry id = some sources ∧ Subsumes mode sources targets

## subsumption/receipts/SR_326c58a4c1129d0a_071aecea530d9bbad756c0a6cee42ed57d934e2bdcbf0aaba428ae64135c1c0a.lean (17 declarations)

- theorem source_permutation : grouped.Perm sources
- theorem target_occurrences_unique : (targets.map Prod.fst).Nodup
- theorem axis_0_checked : catalogue source_0 targets = axis_0
- theorem catalogues_checked : catalogues sources targets = [axis_0]
- theorem factor_0_checked : (exhaustive mode block_0).Perm factor_0
- theorem factors_checked : (factorSolutions mode blocks).map List.length = factors.map List.length
- theorem partition_checked : blocks.flatten = catalogues grouped targets
- theorem independence_checked : independentBlocks mode blocks = true
- theorem factorization_proven : represented mode blocks = exhaustive mode blocks.flatten
- theorem global_count_proven : (exhaustive mode blocks.flatten).length = claimedCount
- theorem original_count_proven : (exhaustive mode (catalogues sources targets)).length = claimedCount
- theorem decision_checked : factoredDecision mode blocks = claimedHolds
- theorem decision_semantics : factoredDecision mode blocks = true ↔ Subsumes mode sources targets
- theorem witness_0_member : choice_0_0 ∈ axis_0
- theorem witness_fits : ProductSpace.Fits (catalogues sources targets) selected
- theorem witness_admissible : admissible mode selected = true
- theorem witness_proven : ∃ σ, SelectedMatches σ targets sources selected ∧ Occupancy mode selected

## subsumption/receipts/SR_326c58a4c1129d0a_0d6f3c44c6c188f71bac60adee8ca3620c7e6251a3ea800ed72a3bf97ea1d358.lean (100 declarations)

- theorem source_permutation : grouped.Perm sources
- theorem delta_occurrences_unique : (deltaTargets.map Prod.fst).Nodup
- theorem delta_occurrences_fresh : (SR_326c58a4c1129d0a_e83e001fb5db9516dc18b3674f6a3df914cfccb3e263dda9a22e24133f163f40.targets.map Prod.fst).all (fun oldId => (deltaTargets.map Prod.fst).all (fun ...
- theorem target_occurrences_unique : (targets.map Prod.fst).Nodup
- theorem delta_0_checked : catalogue source_0 deltaTargets = delta_0
- theorem axis_0_checked : catalogue source_0 targets = axis_0
- theorem delta_1_checked : catalogue source_1 deltaTargets = delta_1
- theorem axis_1_checked : catalogue source_1 targets = axis_1
- theorem delta_2_checked : catalogue source_2 deltaTargets = delta_2
- theorem axis_2_checked : catalogue source_2 targets = axis_2
- theorem delta_3_checked : catalogue source_3 deltaTargets = delta_3
- theorem axis_3_checked : catalogue source_3 targets = axis_3
- theorem delta_4_checked : catalogue source_4 deltaTargets = delta_4
- theorem axis_4_checked : catalogue source_4 targets = axis_4
- theorem delta_5_checked : catalogue source_5 deltaTargets = delta_5
- theorem axis_5_checked : catalogue source_5 targets = axis_5
- theorem delta_6_checked : catalogue source_6 deltaTargets = delta_6
- theorem axis_6_checked : catalogue source_6 targets = axis_6
- theorem delta_7_checked : catalogue source_7 deltaTargets = delta_7
- theorem axis_7_checked : catalogue source_7 targets = axis_7
- theorem delta_8_checked : catalogue source_8 deltaTargets = delta_8
- theorem axis_8_checked : catalogue source_8 targets = axis_8
- theorem delta_9_checked : catalogue source_9 deltaTargets = delta_9
- theorem axis_9_checked : catalogue source_9 targets = axis_9
- theorem delta_10_checked : catalogue source_10 deltaTargets = delta_10
- theorem axis_10_checked : catalogue source_10 targets = axis_10
- theorem delta_11_checked : catalogue source_11 deltaTargets = delta_11
- theorem axis_11_checked : catalogue source_11 targets = axis_11
- theorem delta_12_checked : catalogue source_12 deltaTargets = delta_12
- theorem axis_12_checked : catalogue source_12 targets = axis_12
- theorem delta_13_checked : catalogue source_13 deltaTargets = delta_13
- theorem axis_13_checked : catalogue source_13 targets = axis_13
- theorem delta_14_checked : catalogue source_14 deltaTargets = delta_14
- theorem axis_14_checked : catalogue source_14 targets = axis_14
- theorem delta_15_checked : catalogue source_15 deltaTargets = delta_15
- theorem axis_15_checked : catalogue source_15 targets = axis_15
- theorem delta_16_checked : catalogue source_16 deltaTargets = delta_16
- theorem axis_16_checked : catalogue source_16 targets = axis_16
- theorem delta_17_checked : catalogue source_17 deltaTargets = delta_17
- theorem axis_17_checked : catalogue source_17 targets = axis_17
- theorem delta_18_checked : catalogue source_18 deltaTargets = delta_18
- theorem axis_18_checked : catalogue source_18 targets = axis_18
- theorem delta_19_checked : catalogue source_19 deltaTargets = delta_19
- theorem axis_19_checked : catalogue source_19 targets = axis_19
- theorem catalogues_checked : catalogues sources targets = [axis_0, axis_1, axis_2, axis_3, axis_4, axis_5, axis_6, axis_7, axis_8, axis_9, axis_10, axis_11, axis_12, axis_13, axis_14, axis_15, axis...
- theorem fresh_factor_0_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_0).Perm fresh_factor_0
- theorem factor_layout_0_checked : (SR_326c58a4c1129d0a_e83e001fb5db9516dc18b3674f6a3df914cfccb3e263dda9a22e24133f163f40.factor_0 ++ fresh_factor_0).Perm factor_0
- theorem factor_0_checked : (exhaustive mode block_0).Perm factor_0
- theorem factor_1_checked : (exhaustive mode block_1).Perm factor_1
- theorem factor_2_checked : (exhaustive mode block_2).Perm factor_2
- theorem factor_3_checked : (exhaustive mode block_3).Perm factor_3
- theorem factor_4_checked : (exhaustive mode block_4).Perm factor_4
- theorem factor_5_checked : (exhaustive mode block_5).Perm factor_5
- theorem factor_6_checked : (exhaustive mode block_6).Perm factor_6
- theorem factor_7_checked : (exhaustive mode block_7).Perm factor_7
- theorem factor_8_checked : (exhaustive mode block_8).Perm factor_8
- theorem factor_9_checked : (exhaustive mode block_9).Perm factor_9
- theorem factor_10_checked : (exhaustive mode block_10).Perm factor_10
- theorem factor_11_checked : (exhaustive mode block_11).Perm factor_11
- theorem factor_12_checked : (exhaustive mode block_12).Perm factor_12
- theorem factor_13_checked : (exhaustive mode block_13).Perm factor_13
- theorem factor_14_checked : (exhaustive mode block_14).Perm factor_14
- theorem factor_15_checked : (exhaustive mode block_15).Perm factor_15
- theorem factor_16_checked : (exhaustive mode block_16).Perm factor_16
- theorem factor_17_checked : (exhaustive mode block_17).Perm factor_17
- theorem factor_18_checked : (exhaustive mode block_18).Perm factor_18
- theorem factor_19_checked : (exhaustive mode block_19).Perm factor_19
- theorem factors_checked : (factorSolutions mode blocks).map List.length = factors.map List.length
- theorem partition_checked : blocks.flatten = catalogues grouped targets
- theorem growth_shape_checked : (SR_326c58a4c1129d0a_e83e001fb5db9516dc18b3674f6a3df914cfccb3e263dda9a22e24133f163f40.blocks.map List.length) = (deltaBlocks.map List.length)
- theorem blocks_grown : blocks = growBlocks SR_326c58a4c1129d0a_e83e001fb5db9516dc18b3674f6a3df914cfccb3e263dda9a22e24133f163f40.blocks deltaBlocks
- theorem independence_checked : independentBlocks mode blocks = true
- theorem factorization_proven : represented mode blocks = exhaustive mode blocks.flatten
- theorem global_count_proven : (exhaustive mode blocks.flatten).length = claimedCount
- theorem original_count_proven : (exhaustive mode (catalogues sources targets)).length = claimedCount
- theorem decision_checked : factoredDecision mode blocks = claimedHolds
- theorem decision_semantics : factoredDecision mode blocks = true ↔ Subsumes mode sources targets
- theorem witness_0_member : choice_0_0 ∈ axis_0
- theorem witness_1_member : choice_1_0 ∈ axis_1
- theorem witness_2_member : choice_2_0 ∈ axis_2
- theorem witness_3_member : choice_3_0 ∈ axis_3
- theorem witness_4_member : choice_4_0 ∈ axis_4
- theorem witness_5_member : choice_5_0 ∈ axis_5
- theorem witness_6_member : choice_6_0 ∈ axis_6
- theorem witness_7_member : choice_7_0 ∈ axis_7
- theorem witness_8_member : choice_8_0 ∈ axis_8
- theorem witness_9_member : choice_9_0 ∈ axis_9
- theorem witness_10_member : choice_10_0 ∈ axis_10
- theorem witness_11_member : choice_11_0 ∈ axis_11
- theorem witness_12_member : choice_12_0 ∈ axis_12
- theorem witness_13_member : choice_13_0 ∈ axis_13
- theorem witness_14_member : choice_14_0 ∈ axis_14
- theorem witness_15_member : choice_15_0 ∈ axis_15
- theorem witness_16_member : choice_16_0 ∈ axis_16
- theorem witness_17_member : choice_17_0 ∈ axis_17
- theorem witness_18_member : choice_18_0 ∈ axis_18
- theorem witness_19_member : choice_19_0 ∈ axis_19
- theorem witness_fits : ProductSpace.Fits (catalogues sources targets) selected
- theorem witness_admissible : admissible mode selected = true
- theorem witness_proven : ∃ σ, SelectedMatches σ targets sources selected ∧ Occupancy mode selected

## subsumption/receipts/SR_326c58a4c1129d0a_18bc7b74be9f64d96b094724a9074512c0ba554137ef5b24555ff0c9bb3737ad.lean (30 declarations)

- theorem source_permutation : grouped.Perm sources
- theorem delta_occurrences_unique : (deltaTargets.map Prod.fst).Nodup
- theorem delta_occurrences_fresh : (SR_326c58a4c1129d0a_249f6feb2c8c267e81871aa34e627284a3349ada272e4e4de54fb8c553735a51.targets.map Prod.fst).all (fun oldId => (deltaTargets.map Prod.fst).all (fun ...
- theorem target_occurrences_unique : (targets.map Prod.fst).Nodup
- theorem delta_0_checked : catalogue source_0 deltaTargets = delta_0
- theorem axis_0_checked : catalogue source_0 targets = axis_0
- theorem delta_1_checked : catalogue source_1 deltaTargets = delta_1
- theorem axis_1_checked : catalogue source_1 targets = axis_1
- theorem delta_2_checked : catalogue source_2 deltaTargets = delta_2
- theorem axis_2_checked : catalogue source_2 targets = axis_2
- theorem catalogues_checked : catalogues sources targets = [axis_0, axis_1, axis_2]
- theorem fresh_factor_0_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_0).Perm fresh_factor_0
- theorem factor_layout_0_checked : (SR_326c58a4c1129d0a_249f6feb2c8c267e81871aa34e627284a3349ada272e4e4de54fb8c553735a51.factor_0 ++ fresh_factor_0).Perm factor_0
- theorem factor_0_checked : (exhaustive mode block_0).Perm factor_0
- theorem factors_checked : (factorSolutions mode blocks).map List.length = factors.map List.length
- theorem partition_checked : blocks.flatten = catalogues grouped targets
- theorem growth_shape_checked : (SR_326c58a4c1129d0a_249f6feb2c8c267e81871aa34e627284a3349ada272e4e4de54fb8c553735a51.blocks.map List.length) = (deltaBlocks.map List.length)
- theorem blocks_grown : blocks = growBlocks SR_326c58a4c1129d0a_249f6feb2c8c267e81871aa34e627284a3349ada272e4e4de54fb8c553735a51.blocks deltaBlocks
- theorem independence_checked : independentBlocks mode blocks = true
- theorem factorization_proven : represented mode blocks = exhaustive mode blocks.flatten
- theorem global_count_proven : (exhaustive mode blocks.flatten).length = claimedCount
- theorem original_count_proven : (exhaustive mode (catalogues sources targets)).length = claimedCount
- theorem decision_checked : factoredDecision mode blocks = claimedHolds
- theorem decision_semantics : factoredDecision mode blocks = true ↔ Subsumes mode sources targets
- theorem witness_0_member : choice_0_0 ∈ axis_0
- theorem witness_1_member : choice_1_0 ∈ axis_1
- theorem witness_2_member : choice_2_0 ∈ axis_2
- theorem witness_fits : ProductSpace.Fits (catalogues sources targets) selected
- theorem witness_admissible : admissible mode selected = true
- theorem witness_proven : ∃ σ, SelectedMatches σ targets sources selected ∧ Occupancy mode selected

## subsumption/receipts/SR_326c58a4c1129d0a_249f6feb2c8c267e81871aa34e627284a3349ada272e4e4de54fb8c553735a51.lean (30 declarations)

- theorem source_permutation : grouped.Perm sources
- theorem delta_occurrences_unique : (deltaTargets.map Prod.fst).Nodup
- theorem delta_occurrences_fresh : (SR_326c58a4c1129d0a_d8bc9e34e72d83f13ab07e7d005782876336af46c62fce16ade7c453ae6af572.targets.map Prod.fst).all (fun oldId => (deltaTargets.map Prod.fst).all (fun ...
- theorem target_occurrences_unique : (targets.map Prod.fst).Nodup
- theorem delta_0_checked : catalogue source_0 deltaTargets = delta_0
- theorem axis_0_checked : catalogue source_0 targets = axis_0
- theorem delta_1_checked : catalogue source_1 deltaTargets = delta_1
- theorem axis_1_checked : catalogue source_1 targets = axis_1
- theorem delta_2_checked : catalogue source_2 deltaTargets = delta_2
- theorem axis_2_checked : catalogue source_2 targets = axis_2
- theorem catalogues_checked : catalogues sources targets = [axis_0, axis_1, axis_2]
- theorem fresh_factor_0_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_0).Perm fresh_factor_0
- theorem factor_layout_0_checked : (SR_326c58a4c1129d0a_d8bc9e34e72d83f13ab07e7d005782876336af46c62fce16ade7c453ae6af572.factor_0 ++ fresh_factor_0).Perm factor_0
- theorem factor_0_checked : (exhaustive mode block_0).Perm factor_0
- theorem factors_checked : (factorSolutions mode blocks).map List.length = factors.map List.length
- theorem partition_checked : blocks.flatten = catalogues grouped targets
- theorem growth_shape_checked : (SR_326c58a4c1129d0a_d8bc9e34e72d83f13ab07e7d005782876336af46c62fce16ade7c453ae6af572.blocks.map List.length) = (deltaBlocks.map List.length)
- theorem blocks_grown : blocks = growBlocks SR_326c58a4c1129d0a_d8bc9e34e72d83f13ab07e7d005782876336af46c62fce16ade7c453ae6af572.blocks deltaBlocks
- theorem independence_checked : independentBlocks mode blocks = true
- theorem factorization_proven : represented mode blocks = exhaustive mode blocks.flatten
- theorem global_count_proven : (exhaustive mode blocks.flatten).length = claimedCount
- theorem original_count_proven : (exhaustive mode (catalogues sources targets)).length = claimedCount
- theorem decision_checked : factoredDecision mode blocks = claimedHolds
- theorem decision_semantics : factoredDecision mode blocks = true ↔ Subsumes mode sources targets
- theorem witness_0_member : choice_0_0 ∈ axis_0
- theorem witness_1_member : choice_1_0 ∈ axis_1
- theorem witness_2_member : choice_2_0 ∈ axis_2
- theorem witness_fits : ProductSpace.Fits (catalogues sources targets) selected
- theorem witness_admissible : admissible mode selected = true
- theorem witness_proven : ∃ σ, SelectedMatches σ targets sources selected ∧ Occupancy mode selected

## subsumption/receipts/SR_326c58a4c1129d0a_2e2dfa91b3f944ea1d4e2b9e60d1177e6815fe2468ee96c8104166d7852a47b8.lean (28 declarations)

- theorem source_permutation : grouped.Perm sources
- theorem delta_occurrences_unique : (deltaTargets.map Prod.fst).Nodup
- theorem delta_occurrences_fresh : (SR_326c58a4c1129d0a_e7d45a68d3811d5051867618c214c703191c9f1708f4ecd617571cd499badd47.targets.map Prod.fst).all (fun oldId => (deltaTargets.map Prod.fst).all (fun ...
- theorem target_occurrences_unique : (targets.map Prod.fst).Nodup
- theorem delta_0_checked : catalogue source_0 deltaTargets = delta_0
- theorem axis_0_checked : catalogue source_0 targets = axis_0
- theorem delta_1_checked : catalogue source_1 deltaTargets = delta_1
- theorem axis_1_checked : catalogue source_1 targets = axis_1
- theorem delta_2_checked : catalogue source_2 deltaTargets = delta_2
- theorem axis_2_checked : catalogue source_2 targets = axis_2
- theorem catalogues_checked : catalogues sources targets = [axis_0, axis_1, axis_2]
- theorem factor_0_checked : (exhaustive mode block_0).Perm factor_0
- theorem factors_checked : (factorSolutions mode blocks).map List.length = factors.map List.length
- theorem partition_checked : blocks.flatten = catalogues grouped targets
- theorem growth_shape_checked : (SR_326c58a4c1129d0a_e7d45a68d3811d5051867618c214c703191c9f1708f4ecd617571cd499badd47.blocks.map List.length) = (deltaBlocks.map List.length)
- theorem blocks_grown : blocks = growBlocks SR_326c58a4c1129d0a_e7d45a68d3811d5051867618c214c703191c9f1708f4ecd617571cd499badd47.blocks deltaBlocks
- theorem independence_checked : independentBlocks mode blocks = true
- theorem factorization_proven : represented mode blocks = exhaustive mode blocks.flatten
- theorem global_count_proven : (exhaustive mode blocks.flatten).length = claimedCount
- theorem original_count_proven : (exhaustive mode (catalogues sources targets)).length = claimedCount
- theorem decision_checked : factoredDecision mode blocks = claimedHolds
- theorem decision_semantics : factoredDecision mode blocks = true ↔ Subsumes mode sources targets
- theorem witness_0_member : choice_0_0 ∈ axis_0
- theorem witness_1_member : choice_1_0 ∈ axis_1
- theorem witness_2_member : choice_2_0 ∈ axis_2
- theorem witness_fits : ProductSpace.Fits (catalogues sources targets) selected
- theorem witness_admissible : admissible mode selected = true
- theorem witness_proven : ∃ σ, SelectedMatches σ targets sources selected ∧ Occupancy mode selected

## subsumption/receipts/SR_326c58a4c1129d0a_92def5776bc572650586a1b0fb1c1525ee226c38a19517f42ec9ca242625d276.lean (98 declarations)

- theorem source_permutation : grouped.Perm sources
- theorem delta_occurrences_unique : (deltaTargets.map Prod.fst).Nodup
- theorem delta_occurrences_fresh : (SR_326c58a4c1129d0a_0d6f3c44c6c188f71bac60adee8ca3620c7e6251a3ea800ed72a3bf97ea1d358.targets.map Prod.fst).all (fun oldId => (deltaTargets.map Prod.fst).all (fun ...
- theorem target_occurrences_unique : (targets.map Prod.fst).Nodup
- theorem delta_0_checked : catalogue source_0 deltaTargets = delta_0
- theorem axis_0_checked : catalogue source_0 targets = axis_0
- theorem delta_1_checked : catalogue source_1 deltaTargets = delta_1
- theorem axis_1_checked : catalogue source_1 targets = axis_1
- theorem delta_2_checked : catalogue source_2 deltaTargets = delta_2
- theorem axis_2_checked : catalogue source_2 targets = axis_2
- theorem delta_3_checked : catalogue source_3 deltaTargets = delta_3
- theorem axis_3_checked : catalogue source_3 targets = axis_3
- theorem delta_4_checked : catalogue source_4 deltaTargets = delta_4
- theorem axis_4_checked : catalogue source_4 targets = axis_4
- theorem delta_5_checked : catalogue source_5 deltaTargets = delta_5
- theorem axis_5_checked : catalogue source_5 targets = axis_5
- theorem delta_6_checked : catalogue source_6 deltaTargets = delta_6
- theorem axis_6_checked : catalogue source_6 targets = axis_6
- theorem delta_7_checked : catalogue source_7 deltaTargets = delta_7
- theorem axis_7_checked : catalogue source_7 targets = axis_7
- theorem delta_8_checked : catalogue source_8 deltaTargets = delta_8
- theorem axis_8_checked : catalogue source_8 targets = axis_8
- theorem delta_9_checked : catalogue source_9 deltaTargets = delta_9
- theorem axis_9_checked : catalogue source_9 targets = axis_9
- theorem delta_10_checked : catalogue source_10 deltaTargets = delta_10
- theorem axis_10_checked : catalogue source_10 targets = axis_10
- theorem delta_11_checked : catalogue source_11 deltaTargets = delta_11
- theorem axis_11_checked : catalogue source_11 targets = axis_11
- theorem delta_12_checked : catalogue source_12 deltaTargets = delta_12
- theorem axis_12_checked : catalogue source_12 targets = axis_12
- theorem delta_13_checked : catalogue source_13 deltaTargets = delta_13
- theorem axis_13_checked : catalogue source_13 targets = axis_13
- theorem delta_14_checked : catalogue source_14 deltaTargets = delta_14
- theorem axis_14_checked : catalogue source_14 targets = axis_14
- theorem delta_15_checked : catalogue source_15 deltaTargets = delta_15
- theorem axis_15_checked : catalogue source_15 targets = axis_15
- theorem delta_16_checked : catalogue source_16 deltaTargets = delta_16
- theorem axis_16_checked : catalogue source_16 targets = axis_16
- theorem delta_17_checked : catalogue source_17 deltaTargets = delta_17
- theorem axis_17_checked : catalogue source_17 targets = axis_17
- theorem delta_18_checked : catalogue source_18 deltaTargets = delta_18
- theorem axis_18_checked : catalogue source_18 targets = axis_18
- theorem delta_19_checked : catalogue source_19 deltaTargets = delta_19
- theorem axis_19_checked : catalogue source_19 targets = axis_19
- theorem catalogues_checked : catalogues sources targets = [axis_0, axis_1, axis_2, axis_3, axis_4, axis_5, axis_6, axis_7, axis_8, axis_9, axis_10, axis_11, axis_12, axis_13, axis_14, axis_15, axis...
- theorem factor_0_checked : (exhaustive mode block_0).Perm factor_0
- theorem factor_1_checked : (exhaustive mode block_1).Perm factor_1
- theorem factor_2_checked : (exhaustive mode block_2).Perm factor_2
- theorem factor_3_checked : (exhaustive mode block_3).Perm factor_3
- theorem factor_4_checked : (exhaustive mode block_4).Perm factor_4
- theorem factor_5_checked : (exhaustive mode block_5).Perm factor_5
- theorem factor_6_checked : (exhaustive mode block_6).Perm factor_6
- theorem factor_7_checked : (exhaustive mode block_7).Perm factor_7
- theorem factor_8_checked : (exhaustive mode block_8).Perm factor_8
- theorem factor_9_checked : (exhaustive mode block_9).Perm factor_9
- theorem factor_10_checked : (exhaustive mode block_10).Perm factor_10
- theorem factor_11_checked : (exhaustive mode block_11).Perm factor_11
- theorem factor_12_checked : (exhaustive mode block_12).Perm factor_12
- theorem factor_13_checked : (exhaustive mode block_13).Perm factor_13
- theorem factor_14_checked : (exhaustive mode block_14).Perm factor_14
- theorem factor_15_checked : (exhaustive mode block_15).Perm factor_15
- theorem factor_16_checked : (exhaustive mode block_16).Perm factor_16
- theorem factor_17_checked : (exhaustive mode block_17).Perm factor_17
- theorem factor_18_checked : (exhaustive mode block_18).Perm factor_18
- theorem factor_19_checked : (exhaustive mode block_19).Perm factor_19
- theorem factors_checked : (factorSolutions mode blocks).map List.length = factors.map List.length
- theorem partition_checked : blocks.flatten = catalogues grouped targets
- theorem growth_shape_checked : (SR_326c58a4c1129d0a_0d6f3c44c6c188f71bac60adee8ca3620c7e6251a3ea800ed72a3bf97ea1d358.blocks.map List.length) = (deltaBlocks.map List.length)
- theorem blocks_grown : blocks = growBlocks SR_326c58a4c1129d0a_0d6f3c44c6c188f71bac60adee8ca3620c7e6251a3ea800ed72a3bf97ea1d358.blocks deltaBlocks
- theorem independence_checked : independentBlocks mode blocks = true
- theorem factorization_proven : represented mode blocks = exhaustive mode blocks.flatten
- theorem global_count_proven : (exhaustive mode blocks.flatten).length = claimedCount
- theorem original_count_proven : (exhaustive mode (catalogues sources targets)).length = claimedCount
- theorem decision_checked : factoredDecision mode blocks = claimedHolds
- theorem decision_semantics : factoredDecision mode blocks = true ↔ Subsumes mode sources targets
- theorem witness_0_member : choice_0_0 ∈ axis_0
- theorem witness_1_member : choice_1_0 ∈ axis_1
- theorem witness_2_member : choice_2_0 ∈ axis_2
- theorem witness_3_member : choice_3_0 ∈ axis_3
- theorem witness_4_member : choice_4_0 ∈ axis_4
- theorem witness_5_member : choice_5_0 ∈ axis_5
- theorem witness_6_member : choice_6_0 ∈ axis_6
- theorem witness_7_member : choice_7_0 ∈ axis_7
- theorem witness_8_member : choice_8_0 ∈ axis_8
- theorem witness_9_member : choice_9_0 ∈ axis_9
- theorem witness_10_member : choice_10_0 ∈ axis_10
- theorem witness_11_member : choice_11_0 ∈ axis_11
- theorem witness_12_member : choice_12_0 ∈ axis_12
- theorem witness_13_member : choice_13_0 ∈ axis_13
- theorem witness_14_member : choice_14_0 ∈ axis_14
- theorem witness_15_member : choice_15_0 ∈ axis_15
- theorem witness_16_member : choice_16_0 ∈ axis_16
- theorem witness_17_member : choice_17_0 ∈ axis_17
- theorem witness_18_member : choice_18_0 ∈ axis_18
- theorem witness_19_member : choice_19_0 ∈ axis_19
- theorem witness_fits : ProductSpace.Fits (catalogues sources targets) selected
- theorem witness_admissible : admissible mode selected = true
- theorem witness_proven : ∃ σ, SelectedMatches σ targets sources selected ∧ Occupancy mode selected

## subsumption/receipts/SR_326c58a4c1129d0a_af795ebd1dc37cce6dcff8575c41f2c5d38df4a4eaba83aad42703a315c32398.lean (13 declarations)

- theorem source_permutation : grouped.Perm sources
- theorem target_occurrences_unique : (targets.map Prod.fst).Nodup
- theorem axis_0_checked : catalogue source_0 targets = axis_0
- theorem catalogues_checked : catalogues sources targets = [axis_0]
- theorem factor_0_checked : (exhaustive mode block_0).Perm factor_0
- theorem factors_checked : (factorSolutions mode blocks).map List.length = factors.map List.length
- theorem partition_checked : blocks.flatten = catalogues grouped targets
- theorem independence_checked : independentBlocks mode blocks = true
- theorem factorization_proven : represented mode blocks = exhaustive mode blocks.flatten
- theorem global_count_proven : (exhaustive mode blocks.flatten).length = claimedCount
- theorem original_count_proven : (exhaustive mode (catalogues sources targets)).length = claimedCount
- theorem decision_checked : factoredDecision mode blocks = claimedHolds
- theorem decision_semantics : factoredDecision mode blocks = true ↔ Subsumes mode sources targets

## subsumption/receipts/SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.lean (74 declarations)

- theorem source_permutation : grouped.Perm sources
- theorem target_occurrences_unique : (targets.map Prod.fst).Nodup
- theorem axis_0_checked : catalogue source_0 targets = axis_0
- theorem axis_1_checked : catalogue source_1 targets = axis_1
- theorem axis_2_checked : catalogue source_2 targets = axis_2
- theorem axis_3_checked : catalogue source_3 targets = axis_3
- theorem axis_4_checked : catalogue source_4 targets = axis_4
- theorem axis_5_checked : catalogue source_5 targets = axis_5
- theorem axis_6_checked : catalogue source_6 targets = axis_6
- theorem axis_7_checked : catalogue source_7 targets = axis_7
- theorem axis_8_checked : catalogue source_8 targets = axis_8
- theorem axis_9_checked : catalogue source_9 targets = axis_9
- theorem axis_10_checked : catalogue source_10 targets = axis_10
- theorem axis_11_checked : catalogue source_11 targets = axis_11
- theorem axis_12_checked : catalogue source_12 targets = axis_12
- theorem axis_13_checked : catalogue source_13 targets = axis_13
- theorem axis_14_checked : catalogue source_14 targets = axis_14
- theorem axis_15_checked : catalogue source_15 targets = axis_15
- theorem axis_16_checked : catalogue source_16 targets = axis_16
- theorem axis_17_checked : catalogue source_17 targets = axis_17
- theorem axis_18_checked : catalogue source_18 targets = axis_18
- theorem axis_19_checked : catalogue source_19 targets = axis_19
- theorem catalogues_checked : catalogues sources targets = [axis_0, axis_1, axis_2, axis_3, axis_4, axis_5, axis_6, axis_7, axis_8, axis_9, axis_10, axis_11, axis_12, axis_13, axis_14, axis_15, axis...
- theorem factor_0_checked : (exhaustive mode block_0).Perm factor_0
- theorem factor_1_checked : (exhaustive mode block_1).Perm factor_1
- theorem factor_2_checked : (exhaustive mode block_2).Perm factor_2
- theorem factor_3_checked : (exhaustive mode block_3).Perm factor_3
- theorem factor_4_checked : (exhaustive mode block_4).Perm factor_4
- theorem factor_5_checked : (exhaustive mode block_5).Perm factor_5
- theorem factor_6_checked : (exhaustive mode block_6).Perm factor_6
- theorem factor_7_checked : (exhaustive mode block_7).Perm factor_7
- theorem factor_8_checked : (exhaustive mode block_8).Perm factor_8
- theorem factor_9_checked : (exhaustive mode block_9).Perm factor_9
- theorem factor_10_checked : (exhaustive mode block_10).Perm factor_10
- theorem factor_11_checked : (exhaustive mode block_11).Perm factor_11
- theorem factor_12_checked : (exhaustive mode block_12).Perm factor_12
- theorem factor_13_checked : (exhaustive mode block_13).Perm factor_13
- theorem factor_14_checked : (exhaustive mode block_14).Perm factor_14
- theorem factor_15_checked : (exhaustive mode block_15).Perm factor_15
- theorem factor_16_checked : (exhaustive mode block_16).Perm factor_16
- theorem factor_17_checked : (exhaustive mode block_17).Perm factor_17
- theorem factor_18_checked : (exhaustive mode block_18).Perm factor_18
- theorem factor_19_checked : (exhaustive mode block_19).Perm factor_19
- theorem factors_checked : (factorSolutions mode blocks).map List.length = factors.map List.length
- theorem partition_checked : blocks.flatten = catalogues grouped targets
- theorem independence_checked : independentBlocks mode blocks = true
- theorem factorization_proven : represented mode blocks = exhaustive mode blocks.flatten
- theorem global_count_proven : (exhaustive mode blocks.flatten).length = claimedCount
- theorem original_count_proven : (exhaustive mode (catalogues sources targets)).length = claimedCount
- theorem decision_checked : factoredDecision mode blocks = claimedHolds
- theorem decision_semantics : factoredDecision mode blocks = true ↔ Subsumes mode sources targets
- theorem witness_0_member : choice_0_0 ∈ axis_0
- theorem witness_1_member : choice_1_0 ∈ axis_1
- theorem witness_2_member : choice_2_0 ∈ axis_2
- theorem witness_3_member : choice_3_0 ∈ axis_3
- theorem witness_4_member : choice_4_0 ∈ axis_4
- theorem witness_5_member : choice_5_0 ∈ axis_5
- theorem witness_6_member : choice_6_0 ∈ axis_6
- theorem witness_7_member : choice_7_0 ∈ axis_7
- theorem witness_8_member : choice_8_0 ∈ axis_8
- theorem witness_9_member : choice_9_0 ∈ axis_9
- theorem witness_10_member : choice_10_0 ∈ axis_10
- theorem witness_11_member : choice_11_0 ∈ axis_11
- theorem witness_12_member : choice_12_0 ∈ axis_12
- theorem witness_13_member : choice_13_0 ∈ axis_13
- theorem witness_14_member : choice_14_0 ∈ axis_14
- theorem witness_15_member : choice_15_0 ∈ axis_15
- theorem witness_16_member : choice_16_0 ∈ axis_16
- theorem witness_17_member : choice_17_0 ∈ axis_17
- theorem witness_18_member : choice_18_0 ∈ axis_18
- theorem witness_19_member : choice_19_0 ∈ axis_19
- theorem witness_fits : ProductSpace.Fits (catalogues sources targets) selected
- theorem witness_admissible : admissible mode selected = true
- theorem witness_proven : ∃ σ, SelectedMatches σ targets sources selected ∧ Occupancy mode selected

## subsumption/receipts/SR_326c58a4c1129d0a_d8bc9e34e72d83f13ab07e7d005782876336af46c62fce16ade7c453ae6af572.lean (21 declarations)

- theorem source_permutation : grouped.Perm sources
- theorem target_occurrences_unique : (targets.map Prod.fst).Nodup
- theorem axis_0_checked : catalogue source_0 targets = axis_0
- theorem axis_1_checked : catalogue source_1 targets = axis_1
- theorem axis_2_checked : catalogue source_2 targets = axis_2
- theorem catalogues_checked : catalogues sources targets = [axis_0, axis_1, axis_2]
- theorem factor_0_checked : (exhaustive mode block_0).Perm factor_0
- theorem factors_checked : (factorSolutions mode blocks).map List.length = factors.map List.length
- theorem partition_checked : blocks.flatten = catalogues grouped targets
- theorem independence_checked : independentBlocks mode blocks = true
- theorem factorization_proven : represented mode blocks = exhaustive mode blocks.flatten
- theorem global_count_proven : (exhaustive mode blocks.flatten).length = claimedCount
- theorem original_count_proven : (exhaustive mode (catalogues sources targets)).length = claimedCount
- theorem decision_checked : factoredDecision mode blocks = claimedHolds
- theorem decision_semantics : factoredDecision mode blocks = true ↔ Subsumes mode sources targets
- theorem witness_0_member : choice_0_0 ∈ axis_0
- theorem witness_1_member : choice_1_0 ∈ axis_1
- theorem witness_2_member : choice_2_0 ∈ axis_2
- theorem witness_fits : ProductSpace.Fits (catalogues sources targets) selected
- theorem witness_admissible : admissible mode selected = true
- theorem witness_proven : ∃ σ, SelectedMatches σ targets sources selected ∧ Occupancy mode selected

## subsumption/receipts/SR_326c58a4c1129d0a_e7d45a68d3811d5051867618c214c703191c9f1708f4ecd617571cd499badd47.lean (30 declarations)

- theorem source_permutation : grouped.Perm sources
- theorem delta_occurrences_unique : (deltaTargets.map Prod.fst).Nodup
- theorem delta_occurrences_fresh : (SR_326c58a4c1129d0a_18bc7b74be9f64d96b094724a9074512c0ba554137ef5b24555ff0c9bb3737ad.targets.map Prod.fst).all (fun oldId => (deltaTargets.map Prod.fst).all (fun ...
- theorem target_occurrences_unique : (targets.map Prod.fst).Nodup
- theorem delta_0_checked : catalogue source_0 deltaTargets = delta_0
- theorem axis_0_checked : catalogue source_0 targets = axis_0
- theorem delta_1_checked : catalogue source_1 deltaTargets = delta_1
- theorem axis_1_checked : catalogue source_1 targets = axis_1
- theorem delta_2_checked : catalogue source_2 deltaTargets = delta_2
- theorem axis_2_checked : catalogue source_2 targets = axis_2
- theorem catalogues_checked : catalogues sources targets = [axis_0, axis_1, axis_2]
- theorem fresh_factor_0_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_0).Perm fresh_factor_0
- theorem factor_layout_0_checked : (SR_326c58a4c1129d0a_18bc7b74be9f64d96b094724a9074512c0ba554137ef5b24555ff0c9bb3737ad.factor_0 ++ fresh_factor_0).Perm factor_0
- theorem factor_0_checked : (exhaustive mode block_0).Perm factor_0
- theorem factors_checked : (factorSolutions mode blocks).map List.length = factors.map List.length
- theorem partition_checked : blocks.flatten = catalogues grouped targets
- theorem growth_shape_checked : (SR_326c58a4c1129d0a_18bc7b74be9f64d96b094724a9074512c0ba554137ef5b24555ff0c9bb3737ad.blocks.map List.length) = (deltaBlocks.map List.length)
- theorem blocks_grown : blocks = growBlocks SR_326c58a4c1129d0a_18bc7b74be9f64d96b094724a9074512c0ba554137ef5b24555ff0c9bb3737ad.blocks deltaBlocks
- theorem independence_checked : independentBlocks mode blocks = true
- theorem factorization_proven : represented mode blocks = exhaustive mode blocks.flatten
- theorem global_count_proven : (exhaustive mode blocks.flatten).length = claimedCount
- theorem original_count_proven : (exhaustive mode (catalogues sources targets)).length = claimedCount
- theorem decision_checked : factoredDecision mode blocks = claimedHolds
- theorem decision_semantics : factoredDecision mode blocks = true ↔ Subsumes mode sources targets
- theorem witness_0_member : choice_0_0 ∈ axis_0
- theorem witness_1_member : choice_1_0 ∈ axis_1
- theorem witness_2_member : choice_2_0 ∈ axis_2
- theorem witness_fits : ProductSpace.Fits (catalogues sources targets) selected
- theorem witness_admissible : admissible mode selected = true
- theorem witness_proven : ∃ σ, SelectedMatches σ targets sources selected ∧ Occupancy mode selected

## subsumption/receipts/SR_326c58a4c1129d0a_e83e001fb5db9516dc18b3674f6a3df914cfccb3e263dda9a22e24133f163f40.lean (138 declarations)

- theorem source_permutation : grouped.Perm sources
- theorem delta_occurrences_unique : (deltaTargets.map Prod.fst).Nodup
- theorem delta_occurrences_fresh : (SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.targets.map Prod.fst).all (fun oldId => (deltaTargets.map Prod.fst).all (fun ...
- theorem target_occurrences_unique : (targets.map Prod.fst).Nodup
- theorem delta_0_checked : catalogue source_0 deltaTargets = delta_0
- theorem axis_0_checked : catalogue source_0 targets = axis_0
- theorem delta_1_checked : catalogue source_1 deltaTargets = delta_1
- theorem axis_1_checked : catalogue source_1 targets = axis_1
- theorem delta_2_checked : catalogue source_2 deltaTargets = delta_2
- theorem axis_2_checked : catalogue source_2 targets = axis_2
- theorem delta_3_checked : catalogue source_3 deltaTargets = delta_3
- theorem axis_3_checked : catalogue source_3 targets = axis_3
- theorem delta_4_checked : catalogue source_4 deltaTargets = delta_4
- theorem axis_4_checked : catalogue source_4 targets = axis_4
- theorem delta_5_checked : catalogue source_5 deltaTargets = delta_5
- theorem axis_5_checked : catalogue source_5 targets = axis_5
- theorem delta_6_checked : catalogue source_6 deltaTargets = delta_6
- theorem axis_6_checked : catalogue source_6 targets = axis_6
- theorem delta_7_checked : catalogue source_7 deltaTargets = delta_7
- theorem axis_7_checked : catalogue source_7 targets = axis_7
- theorem delta_8_checked : catalogue source_8 deltaTargets = delta_8
- theorem axis_8_checked : catalogue source_8 targets = axis_8
- theorem delta_9_checked : catalogue source_9 deltaTargets = delta_9
- theorem axis_9_checked : catalogue source_9 targets = axis_9
- theorem delta_10_checked : catalogue source_10 deltaTargets = delta_10
- theorem axis_10_checked : catalogue source_10 targets = axis_10
- theorem delta_11_checked : catalogue source_11 deltaTargets = delta_11
- theorem axis_11_checked : catalogue source_11 targets = axis_11
- theorem delta_12_checked : catalogue source_12 deltaTargets = delta_12
- theorem axis_12_checked : catalogue source_12 targets = axis_12
- theorem delta_13_checked : catalogue source_13 deltaTargets = delta_13
- theorem axis_13_checked : catalogue source_13 targets = axis_13
- theorem delta_14_checked : catalogue source_14 deltaTargets = delta_14
- theorem axis_14_checked : catalogue source_14 targets = axis_14
- theorem delta_15_checked : catalogue source_15 deltaTargets = delta_15
- theorem axis_15_checked : catalogue source_15 targets = axis_15
- theorem delta_16_checked : catalogue source_16 deltaTargets = delta_16
- theorem axis_16_checked : catalogue source_16 targets = axis_16
- theorem delta_17_checked : catalogue source_17 deltaTargets = delta_17
- theorem axis_17_checked : catalogue source_17 targets = axis_17
- theorem delta_18_checked : catalogue source_18 deltaTargets = delta_18
- theorem axis_18_checked : catalogue source_18 targets = axis_18
- theorem delta_19_checked : catalogue source_19 deltaTargets = delta_19
- theorem axis_19_checked : catalogue source_19 targets = axis_19
- theorem catalogues_checked : catalogues sources targets = [axis_0, axis_1, axis_2, axis_3, axis_4, axis_5, axis_6, axis_7, axis_8, axis_9, axis_10, axis_11, axis_12, axis_13, axis_14, axis_15, axis...
- theorem fresh_factor_0_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_0).Perm fresh_factor_0
- theorem factor_layout_0_checked : (SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.factor_0 ++ fresh_factor_0).Perm factor_0
- theorem factor_0_checked : (exhaustive mode block_0).Perm factor_0
- theorem fresh_factor_1_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_1).Perm fresh_factor_1
- theorem factor_layout_1_checked : (SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.factor_1 ++ fresh_factor_1).Perm factor_1
- theorem factor_1_checked : (exhaustive mode block_1).Perm factor_1
- theorem fresh_factor_2_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_2).Perm fresh_factor_2
- theorem factor_layout_2_checked : (SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.factor_2 ++ fresh_factor_2).Perm factor_2
- theorem factor_2_checked : (exhaustive mode block_2).Perm factor_2
- theorem fresh_factor_3_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_3).Perm fresh_factor_3
- theorem factor_layout_3_checked : (SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.factor_3 ++ fresh_factor_3).Perm factor_3
- theorem factor_3_checked : (exhaustive mode block_3).Perm factor_3
- theorem fresh_factor_4_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_4).Perm fresh_factor_4
- theorem factor_layout_4_checked : (SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.factor_4 ++ fresh_factor_4).Perm factor_4
- theorem factor_4_checked : (exhaustive mode block_4).Perm factor_4
- theorem fresh_factor_5_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_5).Perm fresh_factor_5
- theorem factor_layout_5_checked : (SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.factor_5 ++ fresh_factor_5).Perm factor_5
- theorem factor_5_checked : (exhaustive mode block_5).Perm factor_5
- theorem fresh_factor_6_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_6).Perm fresh_factor_6
- theorem factor_layout_6_checked : (SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.factor_6 ++ fresh_factor_6).Perm factor_6
- theorem factor_6_checked : (exhaustive mode block_6).Perm factor_6
- theorem fresh_factor_7_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_7).Perm fresh_factor_7
- theorem factor_layout_7_checked : (SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.factor_7 ++ fresh_factor_7).Perm factor_7
- theorem factor_7_checked : (exhaustive mode block_7).Perm factor_7
- theorem fresh_factor_8_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_8).Perm fresh_factor_8
- theorem factor_layout_8_checked : (SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.factor_8 ++ fresh_factor_8).Perm factor_8
- theorem factor_8_checked : (exhaustive mode block_8).Perm factor_8
- theorem fresh_factor_9_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_9).Perm fresh_factor_9
- theorem factor_layout_9_checked : (SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.factor_9 ++ fresh_factor_9).Perm factor_9
- theorem factor_9_checked : (exhaustive mode block_9).Perm factor_9
- theorem fresh_factor_10_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_10).Perm fresh_factor_10
- theorem factor_layout_10_checked : (SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.factor_10 ++ fresh_factor_10).Perm factor_10
- theorem factor_10_checked : (exhaustive mode block_10).Perm factor_10
- theorem fresh_factor_11_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_11).Perm fresh_factor_11
- theorem factor_layout_11_checked : (SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.factor_11 ++ fresh_factor_11).Perm factor_11
- theorem factor_11_checked : (exhaustive mode block_11).Perm factor_11
- theorem fresh_factor_12_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_12).Perm fresh_factor_12
- theorem factor_layout_12_checked : (SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.factor_12 ++ fresh_factor_12).Perm factor_12
- theorem factor_12_checked : (exhaustive mode block_12).Perm factor_12
- theorem fresh_factor_13_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_13).Perm fresh_factor_13
- theorem factor_layout_13_checked : (SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.factor_13 ++ fresh_factor_13).Perm factor_13
- theorem factor_13_checked : (exhaustive mode block_13).Perm factor_13
- theorem fresh_factor_14_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_14).Perm fresh_factor_14
- theorem factor_layout_14_checked : (SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.factor_14 ++ fresh_factor_14).Perm factor_14
- theorem factor_14_checked : (exhaustive mode block_14).Perm factor_14
- theorem fresh_factor_15_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_15).Perm fresh_factor_15
- theorem factor_layout_15_checked : (SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.factor_15 ++ fresh_factor_15).Perm factor_15
- theorem factor_15_checked : (exhaustive mode block_15).Perm factor_15
- theorem fresh_factor_16_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_16).Perm fresh_factor_16
- theorem factor_layout_16_checked : (SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.factor_16 ++ fresh_factor_16).Perm factor_16
- theorem factor_16_checked : (exhaustive mode block_16).Perm factor_16
- theorem fresh_factor_17_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_17).Perm fresh_factor_17
- theorem factor_layout_17_checked : (SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.factor_17 ++ fresh_factor_17).Perm factor_17
- theorem factor_17_checked : (exhaustive mode block_17).Perm factor_17
- theorem fresh_factor_18_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_18).Perm fresh_factor_18
- theorem factor_layout_18_checked : (SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.factor_18 ++ fresh_factor_18).Perm factor_18
- theorem factor_18_checked : (exhaustive mode block_18).Perm factor_18
- theorem fresh_factor_19_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_19).Perm fresh_factor_19
- theorem factor_layout_19_checked : (SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.factor_19 ++ fresh_factor_19).Perm factor_19
- theorem factor_19_checked : (exhaustive mode block_19).Perm factor_19
- theorem factors_checked : (factorSolutions mode blocks).map List.length = factors.map List.length
- theorem partition_checked : blocks.flatten = catalogues grouped targets
- theorem growth_shape_checked : (SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.blocks.map List.length) = (deltaBlocks.map List.length)
- theorem blocks_grown : blocks = growBlocks SR_326c58a4c1129d0a_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.blocks deltaBlocks
- theorem independence_checked : independentBlocks mode blocks = true
- theorem factorization_proven : represented mode blocks = exhaustive mode blocks.flatten
- theorem global_count_proven : (exhaustive mode blocks.flatten).length = claimedCount
- theorem original_count_proven : (exhaustive mode (catalogues sources targets)).length = claimedCount
- theorem decision_checked : factoredDecision mode blocks = claimedHolds
- theorem decision_semantics : factoredDecision mode blocks = true ↔ Subsumes mode sources targets
- theorem witness_0_member : choice_0_0 ∈ axis_0
- theorem witness_1_member : choice_1_0 ∈ axis_1
- theorem witness_2_member : choice_2_0 ∈ axis_2
- theorem witness_3_member : choice_3_0 ∈ axis_3
- theorem witness_4_member : choice_4_0 ∈ axis_4
- theorem witness_5_member : choice_5_0 ∈ axis_5
- theorem witness_6_member : choice_6_0 ∈ axis_6
- theorem witness_7_member : choice_7_0 ∈ axis_7
- theorem witness_8_member : choice_8_0 ∈ axis_8
- theorem witness_9_member : choice_9_0 ∈ axis_9
- theorem witness_10_member : choice_10_0 ∈ axis_10
- theorem witness_11_member : choice_11_0 ∈ axis_11
- theorem witness_12_member : choice_12_0 ∈ axis_12
- theorem witness_13_member : choice_13_0 ∈ axis_13
- theorem witness_14_member : choice_14_0 ∈ axis_14
- theorem witness_15_member : choice_15_0 ∈ axis_15
- theorem witness_16_member : choice_16_0 ∈ axis_16
- theorem witness_17_member : choice_17_0 ∈ axis_17
- theorem witness_18_member : choice_18_0 ∈ axis_18
- theorem witness_19_member : choice_19_0 ∈ axis_19
- theorem witness_fits : ProductSpace.Fits (catalogues sources targets) selected
- theorem witness_admissible : admissible mode selected = true
- theorem witness_proven : ∃ σ, SelectedMatches σ targets sources selected ∧ Occupancy mode selected

## subsumption/receipts/SR_326c58a4c1129d0a_ff941e85b6d5e38f159b4a438cc9bc605768d8ac088d1cc09889d1e0aeade100.lean (24 declarations)

- theorem source_permutation : grouped.Perm sources
- theorem delta_occurrences_unique : (deltaTargets.map Prod.fst).Nodup
- theorem delta_occurrences_fresh : (SR_326c58a4c1129d0a_af795ebd1dc37cce6dcff8575c41f2c5d38df4a4eaba83aad42703a315c32398.targets.map Prod.fst).all (fun oldId => (deltaTargets.map Prod.fst).all (fun ...
- theorem target_occurrences_unique : (targets.map Prod.fst).Nodup
- theorem delta_0_checked : catalogue source_0 deltaTargets = delta_0
- theorem axis_0_checked : catalogue source_0 targets = axis_0
- theorem catalogues_checked : catalogues sources targets = [axis_0]
- theorem fresh_factor_0_checked : (DeltaJoin.freshSolutions mode factor_delta_axes_0).Perm fresh_factor_0
- theorem factor_layout_0_checked : (SR_326c58a4c1129d0a_af795ebd1dc37cce6dcff8575c41f2c5d38df4a4eaba83aad42703a315c32398.factor_0 ++ fresh_factor_0).Perm factor_0
- theorem factor_0_checked : (exhaustive mode block_0).Perm factor_0
- theorem factors_checked : (factorSolutions mode blocks).map List.length = factors.map List.length
- theorem partition_checked : blocks.flatten = catalogues grouped targets
- theorem growth_shape_checked : (SR_326c58a4c1129d0a_af795ebd1dc37cce6dcff8575c41f2c5d38df4a4eaba83aad42703a315c32398.blocks.map List.length) = (deltaBlocks.map List.length)
- theorem blocks_grown : blocks = growBlocks SR_326c58a4c1129d0a_af795ebd1dc37cce6dcff8575c41f2c5d38df4a4eaba83aad42703a315c32398.blocks deltaBlocks
- theorem independence_checked : independentBlocks mode blocks = true
- theorem factorization_proven : represented mode blocks = exhaustive mode blocks.flatten
- theorem global_count_proven : (exhaustive mode blocks.flatten).length = claimedCount
- theorem original_count_proven : (exhaustive mode (catalogues sources targets)).length = claimedCount
- theorem decision_checked : factoredDecision mode blocks = claimedHolds
- theorem decision_semantics : factoredDecision mode blocks = true ↔ Subsumes mode sources targets
- theorem witness_0_member : choice_0_0 ∈ axis_0
- theorem witness_fits : ProductSpace.Fits (catalogues sources targets) selected
- theorem witness_admissible : admissible mode selected = true
- theorem witness_proven : ∃ σ, SelectedMatches σ targets sources selected ∧ Occupancy mode selected

## subsumption/receipts/SR_488bc5389876a49f_0d6f3c44c6c188f71bac60adee8ca3620c7e6251a3ea800ed72a3bf97ea1d358.lean (98 declarations)

- theorem source_permutation : grouped.Perm sources
- theorem delta_occurrences_unique : (deltaTargets.map Prod.fst).Nodup
- theorem delta_occurrences_fresh : (SR_488bc5389876a49f_e83e001fb5db9516dc18b3674f6a3df914cfccb3e263dda9a22e24133f163f40.targets.map Prod.fst).all (fun oldId => (deltaTargets.map Prod.fst).all (fun ...
- theorem target_occurrences_unique : (targets.map Prod.fst).Nodup
- theorem delta_0_checked : catalogue source_0 deltaTargets = delta_0
- theorem axis_0_checked : catalogue source_0 targets = axis_0
- theorem delta_1_checked : catalogue source_1 deltaTargets = delta_1
- theorem axis_1_checked : catalogue source_1 targets = axis_1
- theorem delta_2_checked : catalogue source_2 deltaTargets = delta_2
- theorem axis_2_checked : catalogue source_2 targets = axis_2
- theorem delta_3_checked : catalogue source_3 deltaTargets = delta_3
- theorem axis_3_checked : catalogue source_3 targets = axis_3
- theorem delta_4_checked : catalogue source_4 deltaTargets = delta_4
- theorem axis_4_checked : catalogue source_4 targets = axis_4
- theorem delta_5_checked : catalogue source_5 deltaTargets = delta_5
- theorem axis_5_checked : catalogue source_5 targets = axis_5
- theorem delta_6_checked : catalogue source_6 deltaTargets = delta_6
- theorem axis_6_checked : catalogue source_6 targets = axis_6
- theorem delta_7_checked : catalogue source_7 deltaTargets = delta_7
- theorem axis_7_checked : catalogue source_7 targets = axis_7
- theorem delta_8_checked : catalogue source_8 deltaTargets = delta_8
- theorem axis_8_checked : catalogue source_8 targets = axis_8
- theorem delta_9_checked : catalogue source_9 deltaTargets = delta_9
- theorem axis_9_checked : catalogue source_9 targets = axis_9
- theorem delta_10_checked : catalogue source_10 deltaTargets = delta_10
- theorem axis_10_checked : catalogue source_10 targets = axis_10
- theorem delta_11_checked : catalogue source_11 deltaTargets = delta_11
- theorem axis_11_checked : catalogue source_11 targets = axis_11
- theorem delta_12_checked : catalogue source_12 deltaTargets = delta_12
- theorem axis_12_checked : catalogue source_12 targets = axis_12
- theorem delta_13_checked : catalogue source_13 deltaTargets = delta_13
- theorem axis_13_checked : catalogue source_13 targets = axis_13
- theorem delta_14_checked : catalogue source_14 deltaTargets = delta_14
- theorem axis_14_checked : catalogue source_14 targets = axis_14
- theorem delta_15_checked : catalogue source_15 deltaTargets = delta_15
- theorem axis_15_checked : catalogue source_15 targets = axis_15
- theorem delta_16_checked : catalogue source_16 deltaTargets = delta_16
- theorem axis_16_checked : catalogue source_16 targets = axis_16
- theorem delta_17_checked : catalogue source_17 deltaTargets = delta_17
- theorem axis_17_checked : catalogue source_17 targets = axis_17
- theorem delta_18_checked : catalogue source_18 deltaTargets = delta_18
- theorem axis_18_checked : catalogue source_18 targets = axis_18
- theorem delta_19_checked : catalogue source_19 deltaTargets = delta_19
- theorem axis_19_checked : catalogue source_19 targets = axis_19
- theorem catalogues_checked : catalogues sources targets = [axis_0, axis_1, axis_2, axis_3, axis_4, axis_5, axis_6, axis_7, axis_8, axis_9, axis_10, axis_11, axis_12, axis_13, axis_14, axis_15, axis...
- theorem factor_0_checked : exhaustive mode block_0 = factor_0
- theorem factor_1_checked : exhaustive mode block_1 = factor_1
- theorem factor_2_checked : exhaustive mode block_2 = factor_2
- theorem factor_3_checked : exhaustive mode block_3 = factor_3
- theorem factor_4_checked : exhaustive mode block_4 = factor_4
- theorem factor_5_checked : exhaustive mode block_5 = factor_5
- theorem factor_6_checked : exhaustive mode block_6 = factor_6
- theorem factor_7_checked : exhaustive mode block_7 = factor_7
- theorem factor_8_checked : exhaustive mode block_8 = factor_8
- theorem factor_9_checked : exhaustive mode block_9 = factor_9
- theorem factor_10_checked : exhaustive mode block_10 = factor_10
- theorem factor_11_checked : exhaustive mode block_11 = factor_11
- theorem factor_12_checked : exhaustive mode block_12 = factor_12
- theorem factor_13_checked : exhaustive mode block_13 = factor_13
- theorem factor_14_checked : exhaustive mode block_14 = factor_14
- theorem factor_15_checked : exhaustive mode block_15 = factor_15
- theorem factor_16_checked : exhaustive mode block_16 = factor_16
- theorem factor_17_checked : exhaustive mode block_17 = factor_17
- theorem factor_18_checked : exhaustive mode block_18 = factor_18
- theorem factor_19_checked : exhaustive mode block_19 = factor_19
- theorem factors_checked : factorSolutions mode blocks = factors
- theorem partition_checked : blocks.flatten = catalogues grouped targets
- theorem growth_shape_checked : (SR_488bc5389876a49f_e83e001fb5db9516dc18b3674f6a3df914cfccb3e263dda9a22e24133f163f40.blocks.map List.length) = (deltaBlocks.map List.length)
- theorem blocks_grown : blocks = growBlocks SR_488bc5389876a49f_e83e001fb5db9516dc18b3674f6a3df914cfccb3e263dda9a22e24133f163f40.blocks deltaBlocks
- theorem independence_checked : independentBlocks mode blocks = true
- theorem factorization_proven : represented mode blocks = exhaustive mode blocks.flatten
- theorem global_count_proven : (exhaustive mode blocks.flatten).length = claimedCount
- theorem original_count_proven : (exhaustive mode (catalogues sources targets)).length = claimedCount
- theorem decision_checked : factoredDecision mode blocks = claimedHolds
- theorem decision_semantics : factoredDecision mode blocks = true ↔ Subsumes mode sources targets
- theorem witness_0_member : choice_0_0 ∈ axis_0
- theorem witness_1_member : choice_1_0 ∈ axis_1
- theorem witness_2_member : choice_2_0 ∈ axis_2
- theorem witness_3_member : choice_3_0 ∈ axis_3
- theorem witness_4_member : choice_4_0 ∈ axis_4
- theorem witness_5_member : choice_5_0 ∈ axis_5
- theorem witness_6_member : choice_6_0 ∈ axis_6
- theorem witness_7_member : choice_7_0 ∈ axis_7
- theorem witness_8_member : choice_8_0 ∈ axis_8
- theorem witness_9_member : choice_9_0 ∈ axis_9
- theorem witness_10_member : choice_10_0 ∈ axis_10
- theorem witness_11_member : choice_11_0 ∈ axis_11
- theorem witness_12_member : choice_12_0 ∈ axis_12
- theorem witness_13_member : choice_13_0 ∈ axis_13
- theorem witness_14_member : choice_14_0 ∈ axis_14
- theorem witness_15_member : choice_15_0 ∈ axis_15
- theorem witness_16_member : choice_16_0 ∈ axis_16
- theorem witness_17_member : choice_17_0 ∈ axis_17
- theorem witness_18_member : choice_18_0 ∈ axis_18
- theorem witness_19_member : choice_19_0 ∈ axis_19
- theorem witness_fits : ProductSpace.Fits (catalogues sources targets) selected
- theorem witness_admissible : admissible mode selected = true
- theorem witness_proven : ∃ σ, SelectedMatches σ targets sources selected ∧ Occupancy mode selected

## subsumption/receipts/SR_488bc5389876a49f_92def5776bc572650586a1b0fb1c1525ee226c38a19517f42ec9ca242625d276.lean (98 declarations)

- theorem source_permutation : grouped.Perm sources
- theorem delta_occurrences_unique : (deltaTargets.map Prod.fst).Nodup
- theorem delta_occurrences_fresh : (SR_488bc5389876a49f_0d6f3c44c6c188f71bac60adee8ca3620c7e6251a3ea800ed72a3bf97ea1d358.targets.map Prod.fst).all (fun oldId => (deltaTargets.map Prod.fst).all (fun ...
- theorem target_occurrences_unique : (targets.map Prod.fst).Nodup
- theorem delta_0_checked : catalogue source_0 deltaTargets = delta_0
- theorem axis_0_checked : catalogue source_0 targets = axis_0
- theorem delta_1_checked : catalogue source_1 deltaTargets = delta_1
- theorem axis_1_checked : catalogue source_1 targets = axis_1
- theorem delta_2_checked : catalogue source_2 deltaTargets = delta_2
- theorem axis_2_checked : catalogue source_2 targets = axis_2
- theorem delta_3_checked : catalogue source_3 deltaTargets = delta_3
- theorem axis_3_checked : catalogue source_3 targets = axis_3
- theorem delta_4_checked : catalogue source_4 deltaTargets = delta_4
- theorem axis_4_checked : catalogue source_4 targets = axis_4
- theorem delta_5_checked : catalogue source_5 deltaTargets = delta_5
- theorem axis_5_checked : catalogue source_5 targets = axis_5
- theorem delta_6_checked : catalogue source_6 deltaTargets = delta_6
- theorem axis_6_checked : catalogue source_6 targets = axis_6
- theorem delta_7_checked : catalogue source_7 deltaTargets = delta_7
- theorem axis_7_checked : catalogue source_7 targets = axis_7
- theorem delta_8_checked : catalogue source_8 deltaTargets = delta_8
- theorem axis_8_checked : catalogue source_8 targets = axis_8
- theorem delta_9_checked : catalogue source_9 deltaTargets = delta_9
- theorem axis_9_checked : catalogue source_9 targets = axis_9
- theorem delta_10_checked : catalogue source_10 deltaTargets = delta_10
- theorem axis_10_checked : catalogue source_10 targets = axis_10
- theorem delta_11_checked : catalogue source_11 deltaTargets = delta_11
- theorem axis_11_checked : catalogue source_11 targets = axis_11
- theorem delta_12_checked : catalogue source_12 deltaTargets = delta_12
- theorem axis_12_checked : catalogue source_12 targets = axis_12
- theorem delta_13_checked : catalogue source_13 deltaTargets = delta_13
- theorem axis_13_checked : catalogue source_13 targets = axis_13
- theorem delta_14_checked : catalogue source_14 deltaTargets = delta_14
- theorem axis_14_checked : catalogue source_14 targets = axis_14
- theorem delta_15_checked : catalogue source_15 deltaTargets = delta_15
- theorem axis_15_checked : catalogue source_15 targets = axis_15
- theorem delta_16_checked : catalogue source_16 deltaTargets = delta_16
- theorem axis_16_checked : catalogue source_16 targets = axis_16
- theorem delta_17_checked : catalogue source_17 deltaTargets = delta_17
- theorem axis_17_checked : catalogue source_17 targets = axis_17
- theorem delta_18_checked : catalogue source_18 deltaTargets = delta_18
- theorem axis_18_checked : catalogue source_18 targets = axis_18
- theorem delta_19_checked : catalogue source_19 deltaTargets = delta_19
- theorem axis_19_checked : catalogue source_19 targets = axis_19
- theorem catalogues_checked : catalogues sources targets = [axis_0, axis_1, axis_2, axis_3, axis_4, axis_5, axis_6, axis_7, axis_8, axis_9, axis_10, axis_11, axis_12, axis_13, axis_14, axis_15, axis...
- theorem factor_0_checked : exhaustive mode block_0 = factor_0
- theorem factor_1_checked : exhaustive mode block_1 = factor_1
- theorem factor_2_checked : exhaustive mode block_2 = factor_2
- theorem factor_3_checked : exhaustive mode block_3 = factor_3
- theorem factor_4_checked : exhaustive mode block_4 = factor_4
- theorem factor_5_checked : exhaustive mode block_5 = factor_5
- theorem factor_6_checked : exhaustive mode block_6 = factor_6
- theorem factor_7_checked : exhaustive mode block_7 = factor_7
- theorem factor_8_checked : exhaustive mode block_8 = factor_8
- theorem factor_9_checked : exhaustive mode block_9 = factor_9
- theorem factor_10_checked : exhaustive mode block_10 = factor_10
- theorem factor_11_checked : exhaustive mode block_11 = factor_11
- theorem factor_12_checked : exhaustive mode block_12 = factor_12
- theorem factor_13_checked : exhaustive mode block_13 = factor_13
- theorem factor_14_checked : exhaustive mode block_14 = factor_14
- theorem factor_15_checked : exhaustive mode block_15 = factor_15
- theorem factor_16_checked : exhaustive mode block_16 = factor_16
- theorem factor_17_checked : exhaustive mode block_17 = factor_17
- theorem factor_18_checked : exhaustive mode block_18 = factor_18
- theorem factor_19_checked : exhaustive mode block_19 = factor_19
- theorem factors_checked : factorSolutions mode blocks = factors
- theorem partition_checked : blocks.flatten = catalogues grouped targets
- theorem growth_shape_checked : (SR_488bc5389876a49f_0d6f3c44c6c188f71bac60adee8ca3620c7e6251a3ea800ed72a3bf97ea1d358.blocks.map List.length) = (deltaBlocks.map List.length)
- theorem blocks_grown : blocks = growBlocks SR_488bc5389876a49f_0d6f3c44c6c188f71bac60adee8ca3620c7e6251a3ea800ed72a3bf97ea1d358.blocks deltaBlocks
- theorem independence_checked : independentBlocks mode blocks = true
- theorem factorization_proven : represented mode blocks = exhaustive mode blocks.flatten
- theorem global_count_proven : (exhaustive mode blocks.flatten).length = claimedCount
- theorem original_count_proven : (exhaustive mode (catalogues sources targets)).length = claimedCount
- theorem decision_checked : factoredDecision mode blocks = claimedHolds
- theorem decision_semantics : factoredDecision mode blocks = true ↔ Subsumes mode sources targets
- theorem witness_0_member : choice_0_0 ∈ axis_0
- theorem witness_1_member : choice_1_0 ∈ axis_1
- theorem witness_2_member : choice_2_0 ∈ axis_2
- theorem witness_3_member : choice_3_0 ∈ axis_3
- theorem witness_4_member : choice_4_0 ∈ axis_4
- theorem witness_5_member : choice_5_0 ∈ axis_5
- theorem witness_6_member : choice_6_0 ∈ axis_6
- theorem witness_7_member : choice_7_0 ∈ axis_7
- theorem witness_8_member : choice_8_0 ∈ axis_8
- theorem witness_9_member : choice_9_0 ∈ axis_9
- theorem witness_10_member : choice_10_0 ∈ axis_10
- theorem witness_11_member : choice_11_0 ∈ axis_11
- theorem witness_12_member : choice_12_0 ∈ axis_12
- theorem witness_13_member : choice_13_0 ∈ axis_13
- theorem witness_14_member : choice_14_0 ∈ axis_14
- theorem witness_15_member : choice_15_0 ∈ axis_15
- theorem witness_16_member : choice_16_0 ∈ axis_16
- theorem witness_17_member : choice_17_0 ∈ axis_17
- theorem witness_18_member : choice_18_0 ∈ axis_18
- theorem witness_19_member : choice_19_0 ∈ axis_19
- theorem witness_fits : ProductSpace.Fits (catalogues sources targets) selected
- theorem witness_admissible : admissible mode selected = true
- theorem witness_proven : ∃ σ, SelectedMatches σ targets sources selected ∧ Occupancy mode selected

## subsumption/receipts/SR_488bc5389876a49f_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.lean (74 declarations)

- theorem source_permutation : grouped.Perm sources
- theorem target_occurrences_unique : (targets.map Prod.fst).Nodup
- theorem axis_0_checked : catalogue source_0 targets = axis_0
- theorem axis_1_checked : catalogue source_1 targets = axis_1
- theorem axis_2_checked : catalogue source_2 targets = axis_2
- theorem axis_3_checked : catalogue source_3 targets = axis_3
- theorem axis_4_checked : catalogue source_4 targets = axis_4
- theorem axis_5_checked : catalogue source_5 targets = axis_5
- theorem axis_6_checked : catalogue source_6 targets = axis_6
- theorem axis_7_checked : catalogue source_7 targets = axis_7
- theorem axis_8_checked : catalogue source_8 targets = axis_8
- theorem axis_9_checked : catalogue source_9 targets = axis_9
- theorem axis_10_checked : catalogue source_10 targets = axis_10
- theorem axis_11_checked : catalogue source_11 targets = axis_11
- theorem axis_12_checked : catalogue source_12 targets = axis_12
- theorem axis_13_checked : catalogue source_13 targets = axis_13
- theorem axis_14_checked : catalogue source_14 targets = axis_14
- theorem axis_15_checked : catalogue source_15 targets = axis_15
- theorem axis_16_checked : catalogue source_16 targets = axis_16
- theorem axis_17_checked : catalogue source_17 targets = axis_17
- theorem axis_18_checked : catalogue source_18 targets = axis_18
- theorem axis_19_checked : catalogue source_19 targets = axis_19
- theorem catalogues_checked : catalogues sources targets = [axis_0, axis_1, axis_2, axis_3, axis_4, axis_5, axis_6, axis_7, axis_8, axis_9, axis_10, axis_11, axis_12, axis_13, axis_14, axis_15, axis...
- theorem factor_0_checked : exhaustive mode block_0 = factor_0
- theorem factor_1_checked : exhaustive mode block_1 = factor_1
- theorem factor_2_checked : exhaustive mode block_2 = factor_2
- theorem factor_3_checked : exhaustive mode block_3 = factor_3
- theorem factor_4_checked : exhaustive mode block_4 = factor_4
- theorem factor_5_checked : exhaustive mode block_5 = factor_5
- theorem factor_6_checked : exhaustive mode block_6 = factor_6
- theorem factor_7_checked : exhaustive mode block_7 = factor_7
- theorem factor_8_checked : exhaustive mode block_8 = factor_8
- theorem factor_9_checked : exhaustive mode block_9 = factor_9
- theorem factor_10_checked : exhaustive mode block_10 = factor_10
- theorem factor_11_checked : exhaustive mode block_11 = factor_11
- theorem factor_12_checked : exhaustive mode block_12 = factor_12
- theorem factor_13_checked : exhaustive mode block_13 = factor_13
- theorem factor_14_checked : exhaustive mode block_14 = factor_14
- theorem factor_15_checked : exhaustive mode block_15 = factor_15
- theorem factor_16_checked : exhaustive mode block_16 = factor_16
- theorem factor_17_checked : exhaustive mode block_17 = factor_17
- theorem factor_18_checked : exhaustive mode block_18 = factor_18
- theorem factor_19_checked : exhaustive mode block_19 = factor_19
- theorem factors_checked : factorSolutions mode blocks = factors
- theorem partition_checked : blocks.flatten = catalogues grouped targets
- theorem independence_checked : independentBlocks mode blocks = true
- theorem factorization_proven : represented mode blocks = exhaustive mode blocks.flatten
- theorem global_count_proven : (exhaustive mode blocks.flatten).length = claimedCount
- theorem original_count_proven : (exhaustive mode (catalogues sources targets)).length = claimedCount
- theorem decision_checked : factoredDecision mode blocks = claimedHolds
- theorem decision_semantics : factoredDecision mode blocks = true ↔ Subsumes mode sources targets
- theorem witness_0_member : choice_0_0 ∈ axis_0
- theorem witness_1_member : choice_1_0 ∈ axis_1
- theorem witness_2_member : choice_2_0 ∈ axis_2
- theorem witness_3_member : choice_3_0 ∈ axis_3
- theorem witness_4_member : choice_4_0 ∈ axis_4
- theorem witness_5_member : choice_5_0 ∈ axis_5
- theorem witness_6_member : choice_6_0 ∈ axis_6
- theorem witness_7_member : choice_7_0 ∈ axis_7
- theorem witness_8_member : choice_8_0 ∈ axis_8
- theorem witness_9_member : choice_9_0 ∈ axis_9
- theorem witness_10_member : choice_10_0 ∈ axis_10
- theorem witness_11_member : choice_11_0 ∈ axis_11
- theorem witness_12_member : choice_12_0 ∈ axis_12
- theorem witness_13_member : choice_13_0 ∈ axis_13
- theorem witness_14_member : choice_14_0 ∈ axis_14
- theorem witness_15_member : choice_15_0 ∈ axis_15
- theorem witness_16_member : choice_16_0 ∈ axis_16
- theorem witness_17_member : choice_17_0 ∈ axis_17
- theorem witness_18_member : choice_18_0 ∈ axis_18
- theorem witness_19_member : choice_19_0 ∈ axis_19
- theorem witness_fits : ProductSpace.Fits (catalogues sources targets) selected
- theorem witness_admissible : admissible mode selected = true
- theorem witness_proven : ∃ σ, SelectedMatches σ targets sources selected ∧ Occupancy mode selected

## subsumption/receipts/SR_488bc5389876a49f_e83e001fb5db9516dc18b3674f6a3df914cfccb3e263dda9a22e24133f163f40.lean (98 declarations)

- theorem source_permutation : grouped.Perm sources
- theorem delta_occurrences_unique : (deltaTargets.map Prod.fst).Nodup
- theorem delta_occurrences_fresh : (SR_488bc5389876a49f_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.targets.map Prod.fst).all (fun oldId => (deltaTargets.map Prod.fst).all (fun ...
- theorem target_occurrences_unique : (targets.map Prod.fst).Nodup
- theorem delta_0_checked : catalogue source_0 deltaTargets = delta_0
- theorem axis_0_checked : catalogue source_0 targets = axis_0
- theorem delta_1_checked : catalogue source_1 deltaTargets = delta_1
- theorem axis_1_checked : catalogue source_1 targets = axis_1
- theorem delta_2_checked : catalogue source_2 deltaTargets = delta_2
- theorem axis_2_checked : catalogue source_2 targets = axis_2
- theorem delta_3_checked : catalogue source_3 deltaTargets = delta_3
- theorem axis_3_checked : catalogue source_3 targets = axis_3
- theorem delta_4_checked : catalogue source_4 deltaTargets = delta_4
- theorem axis_4_checked : catalogue source_4 targets = axis_4
- theorem delta_5_checked : catalogue source_5 deltaTargets = delta_5
- theorem axis_5_checked : catalogue source_5 targets = axis_5
- theorem delta_6_checked : catalogue source_6 deltaTargets = delta_6
- theorem axis_6_checked : catalogue source_6 targets = axis_6
- theorem delta_7_checked : catalogue source_7 deltaTargets = delta_7
- theorem axis_7_checked : catalogue source_7 targets = axis_7
- theorem delta_8_checked : catalogue source_8 deltaTargets = delta_8
- theorem axis_8_checked : catalogue source_8 targets = axis_8
- theorem delta_9_checked : catalogue source_9 deltaTargets = delta_9
- theorem axis_9_checked : catalogue source_9 targets = axis_9
- theorem delta_10_checked : catalogue source_10 deltaTargets = delta_10
- theorem axis_10_checked : catalogue source_10 targets = axis_10
- theorem delta_11_checked : catalogue source_11 deltaTargets = delta_11
- theorem axis_11_checked : catalogue source_11 targets = axis_11
- theorem delta_12_checked : catalogue source_12 deltaTargets = delta_12
- theorem axis_12_checked : catalogue source_12 targets = axis_12
- theorem delta_13_checked : catalogue source_13 deltaTargets = delta_13
- theorem axis_13_checked : catalogue source_13 targets = axis_13
- theorem delta_14_checked : catalogue source_14 deltaTargets = delta_14
- theorem axis_14_checked : catalogue source_14 targets = axis_14
- theorem delta_15_checked : catalogue source_15 deltaTargets = delta_15
- theorem axis_15_checked : catalogue source_15 targets = axis_15
- theorem delta_16_checked : catalogue source_16 deltaTargets = delta_16
- theorem axis_16_checked : catalogue source_16 targets = axis_16
- theorem delta_17_checked : catalogue source_17 deltaTargets = delta_17
- theorem axis_17_checked : catalogue source_17 targets = axis_17
- theorem delta_18_checked : catalogue source_18 deltaTargets = delta_18
- theorem axis_18_checked : catalogue source_18 targets = axis_18
- theorem delta_19_checked : catalogue source_19 deltaTargets = delta_19
- theorem axis_19_checked : catalogue source_19 targets = axis_19
- theorem catalogues_checked : catalogues sources targets = [axis_0, axis_1, axis_2, axis_3, axis_4, axis_5, axis_6, axis_7, axis_8, axis_9, axis_10, axis_11, axis_12, axis_13, axis_14, axis_15, axis...
- theorem factor_0_checked : exhaustive mode block_0 = factor_0
- theorem factor_1_checked : exhaustive mode block_1 = factor_1
- theorem factor_2_checked : exhaustive mode block_2 = factor_2
- theorem factor_3_checked : exhaustive mode block_3 = factor_3
- theorem factor_4_checked : exhaustive mode block_4 = factor_4
- theorem factor_5_checked : exhaustive mode block_5 = factor_5
- theorem factor_6_checked : exhaustive mode block_6 = factor_6
- theorem factor_7_checked : exhaustive mode block_7 = factor_7
- theorem factor_8_checked : exhaustive mode block_8 = factor_8
- theorem factor_9_checked : exhaustive mode block_9 = factor_9
- theorem factor_10_checked : exhaustive mode block_10 = factor_10
- theorem factor_11_checked : exhaustive mode block_11 = factor_11
- theorem factor_12_checked : exhaustive mode block_12 = factor_12
- theorem factor_13_checked : exhaustive mode block_13 = factor_13
- theorem factor_14_checked : exhaustive mode block_14 = factor_14
- theorem factor_15_checked : exhaustive mode block_15 = factor_15
- theorem factor_16_checked : exhaustive mode block_16 = factor_16
- theorem factor_17_checked : exhaustive mode block_17 = factor_17
- theorem factor_18_checked : exhaustive mode block_18 = factor_18
- theorem factor_19_checked : exhaustive mode block_19 = factor_19
- theorem factors_checked : factorSolutions mode blocks = factors
- theorem partition_checked : blocks.flatten = catalogues grouped targets
- theorem growth_shape_checked : (SR_488bc5389876a49f_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.blocks.map List.length) = (deltaBlocks.map List.length)
- theorem blocks_grown : blocks = growBlocks SR_488bc5389876a49f_d4a06c8b9aa0733dba1583c1dbdd941b335e5cccd86131a3f0911cd47b5331ca.blocks deltaBlocks
- theorem independence_checked : independentBlocks mode blocks = true
- theorem factorization_proven : represented mode blocks = exhaustive mode blocks.flatten
- theorem global_count_proven : (exhaustive mode blocks.flatten).length = claimedCount
- theorem original_count_proven : (exhaustive mode (catalogues sources targets)).length = claimedCount
- theorem decision_checked : factoredDecision mode blocks = claimedHolds
- theorem decision_semantics : factoredDecision mode blocks = true ↔ Subsumes mode sources targets
- theorem witness_0_member : choice_0_0 ∈ axis_0
- theorem witness_1_member : choice_1_0 ∈ axis_1
- theorem witness_2_member : choice_2_0 ∈ axis_2
- theorem witness_3_member : choice_3_0 ∈ axis_3
- theorem witness_4_member : choice_4_0 ∈ axis_4
- theorem witness_5_member : choice_5_0 ∈ axis_5
- theorem witness_6_member : choice_6_0 ∈ axis_6
- theorem witness_7_member : choice_7_0 ∈ axis_7
- theorem witness_8_member : choice_8_0 ∈ axis_8
- theorem witness_9_member : choice_9_0 ∈ axis_9
- theorem witness_10_member : choice_10_0 ∈ axis_10
- theorem witness_11_member : choice_11_0 ∈ axis_11
- theorem witness_12_member : choice_12_0 ∈ axis_12
- theorem witness_13_member : choice_13_0 ∈ axis_13
- theorem witness_14_member : choice_14_0 ∈ axis_14
- theorem witness_15_member : choice_15_0 ∈ axis_15
- theorem witness_16_member : choice_16_0 ∈ axis_16
- theorem witness_17_member : choice_17_0 ∈ axis_17
- theorem witness_18_member : choice_18_0 ∈ axis_18
- theorem witness_19_member : choice_19_0 ∈ axis_19
- theorem witness_fits : ProductSpace.Fits (catalogues sources targets) selected
- theorem witness_admissible : admissible mode selected = true
- theorem witness_proven : ∃ σ, SelectedMatches σ targets sources selected ∧ Occupancy mode selected
