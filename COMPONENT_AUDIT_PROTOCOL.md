# Prospective released-component checks

These small authored fixtures test the pinned released code's control flow and numerical convention. They are separate from participant data and do not reproduce paper results or establish that a published analysis used this exact commit.

1. Extract only the reviewed cross_validation function from the pinned main_classifier.py AST. Supply five authored disjoint test folds over 20 synthetic row identifiers, no perturbation, a deterministic instrumented estimator and identity scaler. Record fit calls, returned fold accuracy lengths and held-out prediction count. The specified complete-fold contract requires five fits, five fold records and 20 held-out predictions. Do not add a patch during the first check. No real classifier training is claimed by this instrumentation.
2. Extract only the reviewed DeLong wrapper. Supply a deterministic helper returning log10(0.01). Record its returned value versus the helper contract's base-ten inverse, 0.01. The helper is instrumented; this tests the caller transformation, not the statistical quality of DeLong's test.
3. Reproduce the direct CLI type boundary: sys.argv yields a string; passing that string to range must fail. This is a Python boundary check, not a full execution of the legacy CLI.

Hash source files, AST-extracted function text, fixture code and first result. Keep failures as findings; do not fix the original clone, substitute cached models or infer invalidity of the paper. A separate modern-runtime implementation and an independent complete-fold reference require their own checks before any ABIDE outcomes. No participant records enter these fixtures.
