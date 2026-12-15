# Source reading: cross-validation variability

Bahram Jafrasteh, Ehsan Adeli, Kilian M. Pohl, Amy Kuceyeski, Mert R. Sabuncu and Qingyu Zhao, *Statistical variability in comparing accuracy of neuroimaging based classification models via cross validation*, Scientific Reports 15, 28745 (6 August 2025), DOI 10.1038/s41598-025-12026-2.

## Completed reading and exact coverage

The final publisher PDF was acquired through ordinary HTTPS with certificate verification: 2,175,952 bytes, SHA256 `dfb2daa6c87cfda28138369f8dd44a8187c389f889335d6d9c37443d35243110`. All 12 pages of extracted text were read to EOF, including 64 references and end matter: 864 physical LF lines, or 876 Python splitlines including form feeds. All six main figures and Table 1 were visually inspected in native Chrome at 100% on PDF pages 3–8. This does not mean every rendered page was visually inspected.

The complete supplement was read to EOF: nine pages, 317 physical LF lines, including its reference and full ADNI feature table. All seven supplementary figures and both pages of Table S1.1 were visually inspected at 100%. Its SHA256 is `ed5f94b9b67b396a35bdbbb9fbed02eb7da689a506b267f388c9c4dce2edd25b`. The earlier lab-hosted fourteen-page manuscript was also read through references and end matter, with its six figures and table visually inspected. Its text has 751 physical LF lines / 765 Python splitlines. The final journal version is the primary paper authority.

Publisher extraction initially failed and PMC displayed a browser-check challenge; neither was bypassed. Ordinary direct publisher downloads subsequently succeeded. Detailed receipts are in the private source coverage files. Source PDFs remain private: the final paper is CC BY-NC-ND 4.0. No adapted article figures will be redistributed; application diagrams must depict this project's own method.

## What the paper reports

The framework adds and subtracts Gaussian coefficient perturbations to trained logistic classifiers and the final MLP layer. It varies repeated stratified cross-validation over five fold counts and five repetition counts. It examines uncorrected and corrected paired t-tests, McNemar and DeLong procedures, and separately compares five classifier families on neuroimaging features from ABCD, ABIDE and ADNI.

The figures report sensitivity to fold/repetition choices, changing relative test sensitivity and inconsistent model-pair conclusions across settings. These are source findings, not independently reproduced outcomes here. The discussion recommends consistent testing, effect-size thresholds, preregistration and independent evaluation, while declining a comprehensive solution and acknowledging optimization and scope limits.

The supplement adds unperturbed models, larger simulations, MLP perturbations, independent directions, permutation tests, fold-invariance comparisons and an exploratory bootstrap procedure. Its explicit warning that the bootstrap comparison is nonstandard limits any interpretation; this project must not present it as a generally validated best test.

## Released-code reading and interpretation boundaries

The pinned repository is `BahramJafrasteh/classifier_test` at `7459f29476f45de5277465096eb63d265bd46efe`. README (53 LF lines), main_classifier.py (614), MLP_model.py (140) and compare_auc_delong_xu.py (124) were read to EOF. The GPL-3.0 licence header/version was inspected, not the complete legal text. At source intake no upstream code had been executed. Subsequently, two isolated extracted functions were executed with authored instrumentation; see COMPONENT_AUDIT_FINDINGS.md. No full legacy CLI or untrusted external pickle has been executed. The source inventory records hashes and code observations separately from executable findings.

Observed code paths warrant prospective tests: CLI repetition parsing, a return inside the first-fold loop, the DeLong helper's log10-p convention versus its caller's transformation, binary predictions versus ranking scores, PCA scope, sampling replacement, and the MLP loss/output pairing. These are reading observations, not proof that the published results are invalid. Any component audit must specify compatibility changes and distinguish its modern runtime from the paper's older environment.

Opposite perturbations are symmetric over random directions; a fixed realized classifier pair can still have unequal conditional population risks. A small p-value is not automatically a false positive for that conditional null. Likewise, flip_y=0.05 does not by itself establish a known 5% Bayes error. Both issues require an explicit estimand and source-semantic checks before criticism.

## Data feasibility and privacy

ABCD and ADNI require authenticated access and agreements. Those routes are outside this acquisition. ABIDE's PCP documentation explicitly publishes an unauthenticated S3 derivative route. The canonical GitHub Pages documentation and Nilearn description were read; the custom .org hostname failed certificate-name verification and was not bypassed. The primary ABIDE I usage sections specify non-commercial research, attribution and separate registration for raw NITRC downloads. Not every clinical-site profile on that page was read.

The public phenotype metadata has 1,112 rows and 1,035 distinct usable derivative identifiers, with 77 rows lacking one. The prospectively committed acquisition visits every identifier using only C-PAC/no filtering/no global regression/CC200. All1,035 derivatives were acquired successfully; the frozen structural rules retain 989 subjects and exclude 46 for constant ROI columns. Participant identifiers, phenotype records, derivatives and extracted features stay private and outside Git. See DATA_ACCESS.md for the complete acquisition rules and licence boundaries.

## Completed study and application scope

Structural eligibility, complete inputs and a substantive study protocol were frozen before evaluation. The full989-subject study and its fresh repeat have now completed, with separate prediction reconstruction; see FINDINGS.md and REPRODUCTION.json. A difference from the paper's reported cohort of 849 subjects must be explained rather than repaired by selecting subjects to match it.

The intended application is a fold-review workbench: inspect coverage and overlap, distinguish paired estimands, compare practical effect thresholds and save a source-bound review memo. Its scope and result claims follow the actual frozen experiment. A focused logistic-regression component audit is not a reproduction of every neuroimaging model in the paper, and a synthetic demonstration cannot substitute for the promised public-data study.
