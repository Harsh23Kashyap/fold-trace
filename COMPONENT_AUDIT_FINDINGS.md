# Released-component observations verified on authored fixtures

The first prospectively specified check at upstream commit `7459f29476f45de5277465096eb63d265bd46efe` confirms a narrow control-flow issue: when given five authored folds, the extracted cross_validation function invokes the instrumented estimator once, returns one fold record and returns four held-out predictions out of the specified twenty. Its return occurs during the first fold. This is an actual execution of the reviewed function with instrumentation; it is not real classifier training or an ABIDE result.

The extracted DeLong wrapper returns approximately 0.135335 when its instrumented helper returns log10(p) = -2. The helper's declared base-ten convention instead implies p = 0.01. This confirms the wrapper transformation mismatch in isolation, not the calibration of DeLong inference on cross-validation predictions. Passing the CLI string '100' directly to range raises TypeError, as expected from the observed CLI parsing.

These findings concern the pinned released code, not an established execution trace behind the journal's figures. No original input files, saved models or original experiment logs were supplied. No claim that the paper's results are invalid follows from these fixtures. The original clone is unchanged and no participant data entered the checks. First outputs and source/function/fixture hashes are preserved in COMPONENT_AUDIT_FIRST.json.

A useful extension must go beyond these components: a complete public-data cohort, explicit leakage boundaries, every held-out prediction accounted for, a strong complete-fold reference, and uncertainty whose unit matches the estimand. That study and the practical fold-review application remain unfinished.
