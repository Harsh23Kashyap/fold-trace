# Fold Trace: frozen full-cohort study

Status: frozen before the first participant classifier fit. Complete acquisition visited all1,035 public derivatives;989 subjects pass the previously fixed structural rules and46 have at least one constant ROI. Every one of19,681,100 correlations was checked with a separate formula. Final executable settings, exact runtime versions, input and code hashes are in PROTOCOL.json and STUDY_INPUT_FREEZE.json. This is an actual prospective experiment, not a completed result.

## Question and estimand

How much held-out evidence is lost by the released first-fold return, and how do complete out-of-fold comparisons change when preprocessing is fitted within training folds? The primary estimand is the difference in empirical held-out paired accuracy contrast between first-fold-only and complete-fold accounting on the same frozen partitions and model predictions. This is a finite-cohort accounting comparison, not an estimate of clinical usefulness or a Type-I-error benchmark with a known population null.

## Inputs

Use every structurally eligible subject from the complete prospective PCP acquisition. Correlate the 200 ROI time series, take all 19,900 strict upper-triangle Pearson correlations, append age and sex encoded as source SEX minus one, and map source diagnosis to DX_GROUP minus one. No participant subsampling or balancing with replacement. Reject duplicate subjects and unresolved acquisition failures. Never choose the cohort to obtain the paper's count. Save participant inputs and predictions privately; publish aggregate evidence and reproducible acquisition/processing code only.

## Design and strong controls

Freeze four seeded stratified repeats at each K in {2,5,10}. Prefixes of one, two and four repeats define nine descriptive settings; their dependence is explicit. Every eligible subject must appear in exactly one held-out fold per repeat, with no train/test intersection. The application must expose those coverage contracts and failures, rather than treating repeated rows as independent participants.

Fit one logistic regression base model per partition, L2/C=1/lbfgs/max_iter=1000, and retain intercepts when evaluating eight frozen opposite Gaussian coefficient directions at scale 1/5. Perturbations are algorithmic comparisons, not two fixed classifiers with known identical population risks. Record unperturbed accuracy as context, all convergence warnings and incomplete fits. Do not tune based on outcomes.

Compare (A) global standardization and 256-component PCA with first-fold-only accounting, (B) the same global transformation and all folds, and (C) standardization/PCA fitted only on each training fold with complete coverage. A and B use identical cached predictions; their difference isolates accounting. B and C represent different preprocessing procedures, including changed PCA bases, so their accuracy-contrast difference must not be described as a pure causal leakage estimate. Each classifier also applies a training-fitted post-PCA StandardScaler, matching the source sequence.

The modern randomized PCA configuration must be fixed in final code, with an exact full-SVD, training-only first five-fold repeat as a stronger numerical reference. Compare projection reconstruction, base and perturbed predictions and contrasts against that reference; do not silently suppress disagreement. If any eligible training fold has fewer than 256 usable rank dimensions, stop rather than reduce component count after outcomes.

## Inference and reporting

Publish full denominators, coverage, per-direction and per-setting aggregate accuracy differences, agreement and disagreement counts. Opposite perturbation symmetry does not prove a conditional null. Uncorrected and corrected paired t summaries may be shown only as descriptive sensitivity checks with their fold-dependence assumptions. Do not label significant results false positives. Report practical effect magnitudes before any p-values. Do not use source mean p-values over repeats as a calibrated pooled inference procedure.

A first-fold-versus-complete comparison is paired because B includes A's held-out rows; no independent-samples interval is valid. A bootstrap over the eight frozen directions would describe only those directions and must not be promoted to participant-population inference. Prefer complete tabulation and ranges unless a separate defensible inferential target is frozen before outcomes.

## Reproducibility and application

Persist immutable input, partition, perturbation and run hashes. Preserve the first attempt and failures, independently reconstruct aggregate denominators and coverage, and repeat the complete deterministic computation before publication. Existing source fixtures are separate and cannot stand in for this study.

Build a practical local fold-manifest review application: check fold coverage, train/test overlap, repeated identifiers, preprocessing provenance and explicit unit of inference. Include the study's aggregate comparison and an authored public example with known injected coverage faults; clearly label authored examples. Never publish linked participant identifiers or clinical predictions. Export a review memo with source hashes and user notes. The app is a methodological review aid, not diagnostic software.

This is a focused logistic-regression extension of the source's cross-validation mechanism on the complete accessible ABIDE cohort. It is not a full reproduction of the source's 25 settings, 100 repetitions, all classifiers, all datasets or original missing inclusion decisions. A negative or mixed result still qualifies as a completed experiment when the frozen work, strong controls and actual evidence are complete.

## Frozen executable details

The randomized PCA uses32oversamples,7power iterations and QR normalization; it and the full-SVD reference are specified in PROTOCOL.json. Four repeats across K2/5/10 give68 partitions,136 main fitted arm-folds and5 additional exact-reference fits. Eight directions are evaluated from each fitted model. A coverage arm reuses the first fold of the global-complete predictions rather than fitting a different model. All numerical work is CPU-only with one thread. Outcomes, model parameters, row linkage and predictions remain private; only complete aggregate findings may be public. The analysis and independent direct prediction/coverage checker are frozen before fitting.
