# Fold Trace: finite-cohort findings

Status: the first141fit run, complete fresh repeat and both independent reconstructions have passed. All three public scientific reports and 283 private numeric files are byte-identical across the complete runs. This is a focused modern-runtime extension on the complete eligible public ABIDE cohort, not a reproduction of every dataset, classifier or setup in the source paper.

## Actual inputs and checks

All1,035 published derivative identifiers were downloaded, with no missing or unresolved files. The prospectively frozen structural rules retain989 subjects and exclude46 for constant ROI columns. The source reports 849 subjects; we did not select a subset to match it. Each retained record contains 19,900 ROI correlations plus age and sex. A separate centered-normalized dot-product formula checked all 19,681,100 correlations and every metadata feature/label; largest correlation difference2.6645352591003757e-15. Participant records, linkage, model parameters and predictions stay private.

The frozen study has68 partitions: four repeats each at K = 2, 5 and 10. The two complete preprocessing arms require136 fitted arm-folds, plus five exact-full-SVD reference fits, totaling141. All models converged under the fixed settings. Eight fixed opposite coefficient directions are evaluated from each model. The independent checker reconstructs420,325 held-out classifications from saved numerical parameters, matches all integer aggregates and prediction arrays, and verifies25 complete arm/K/repeat groups with train/test disjointness. It shares NumPy and fitted parameters; it is not independent training or a population-validity proof.

## Primary accounting comparison

First-fold accounting reuses the very same predictions as the complete global-preprocessing arm. This isolates missing fold records; it does not compare separately trained models. At four repeats, complete accounting includes3,956 held-out instances for every K. Repeated appearances of the same989 subjects are dependent instances, not3,956 independent people.

| Folds | First-fold instances | Complete instances | Retained fraction | First-minus-complete accuracy-contrast range across8directions |
|---|---:|---:|---:|---:|
|2|1,980|3,956|50.05%|−1.566 to+1.489pp|
|5|792|3,956|20.02%|−2.852 to+3.482pp|
|10|396|3,956|10.01%|−8.534 to+2.425pp|

These are the complete ranges over the eight frozen directions for this finite cohort and partition set, not confidence intervals. The mean absolute accounting difference is0.678pp at K2,1.476pp at K5 and2.810pp at K10. They demonstrate sensitivity to discarded held-out evidence here, not a general false-positive rate or a universal improvement in statistical inference.

## Stronger controls and qualifications

Complete training-only preprocessing and complete global preprocessing produce different base and perturbed predictions. That comparison changes the learned PCA basis as well as the fitting scope, so it cannot be described as a pure causal leakage effect. No new clinical performance claim follows from the empirical base accuracies.

The exact full-SVD control covers the complete first five-fold repeat. Compared with randomized training-only PCA it changes35 base predictions out of989 and832 positive-direction plus759 negative-direction predictions across the corresponding7,912 predictions of each sign. The perturbation coordinates are expressed in each fitted PCA basis, so this is numerical/procedure sensitivity rather than an approximation-guarantee test. The disagreement is retained; no solver tuning or replacement occurred after outcomes.

All216 arm/setting/direction summaries and24 primary max-repeat contrasts are saved in results/first-run/analysis.json. Descriptive t-test sensitivity summaries carry the fold-dependence caveat, and one-record cases remain undefined. No population-null calibration, confidence interval, diagnostic claim, original-paper invalidity or universal better-method claim is made. The earlier instrumented source-component findings remain separate from these participant-data computations.

## Practical application

The fold-review desk exposes all216 arm/setting/direction summaries, actual coverage and numerical-reference sensitivity. Its separate local manifest reviewer checks duplicated coverage, train/test overlap, missing subjects and preprocessing provenance on authored public examples or user-provided JSON. Participant identifiers are not bundled into the website. Structural checks do not certify a model or statistical procedure. Native QA and its remaining manual gaps are documented separately from these scientific findings.
