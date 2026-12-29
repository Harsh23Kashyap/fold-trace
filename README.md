# Fold Trace

**Does a cross-validation comparison include every intended held-out prediction?**

[Open the application](https://harsh23kashyap.github.io/fold-trace/) · [Frozen protocol](PROTOCOL.md) · [Complete findings](FINDINGS.md) · [Source reading](SOURCE_READING.md)

A full-cohort methodological study related to Jafrasteh, Adeli and colleagues’ [2025 paper on cross-validation variability](https://doi.org/10.1038/s41598-025-12026-2), with a practical local split-manifest reviewer.

At ten folds and four repeats, first-fold-only accounting retains 396 of 3,956 held-out instances. Across eight frozen coefficient directions, its paired accuracy contrast differs from complete accounting by −8.534 to +2.425 percentage points. This comparison reuses the same fitted predictions; it isolates discarded fold records. The result is a finite-cohort accounting finding, not a new clinical classifier or a calibrated population-null test.

## What was actually run

- Every one of 1,035 public C-PAC/no-filter/no-global-regression/CC200 derivatives was acquired. Frozen structural rules retain 989 subjects and exclude 46 for constant ROI columns. The paper reports 849; no cohort was chosen to match that number.
- Each subject has 19,900 ROI correlations plus age and sex. A separate formula checks all 19,681,100 correlations and every metadata feature/label.
- Four repeats at K = 2, 5 and 10 give 68 partitions. Two complete preprocessing arms and a five-fold exact-full-SVD reference require 141 fits. Eight opposite coefficient directions are evaluated per model. Every model converged under the frozen settings.
- Separate direct reconstruction checks 420,325 held-out classifications, all integer aggregates and 25 complete arm/K/repeat coverage groups. It shares NumPy and fitted numerical parameters; it is not independently trained clinical validation.
- A complete fresh run matches all three scientific reports and 283 private numeric files byte for byte. This exact repeat is established on the recorded Mac CPU runtime; cross-platform equality has not been established.

The full-SVD reference changes 35 base predictions out of989 compared with randomized PCA, and 832 positive-direction plus 759 negative-direction predictions across the corresponding 7,912 predictions of each sign. The coordinates belong to each fitted PCA basis. Numerical/procedure sensitivity is visible, not tuned away. Training-only versus global PCA is not a pure causal leakage estimate because the fitted bases also change.

## The application

The study explorer exposes all 216 arm/setting/direction summaries and the full numerical-reference comparison. It shows both denominators and contrasts on a common axis, with textual tables and explicit inference limits.

The separate manifest reviewer checks complete K-fold exports for duplicated or missing subjects, missing/duplicated folds, train/test intersections, incomplete partitions, unknown identifiers and preprocessing provenance. Its public examples are authored fixtures, not ABIDE exports. JSON is processed locally; the app does not upload or persist the original manifest. A downloadable review memo contains aggregate checks, an input hash and the optional personal note, without automatically copying the original identifier lists.

Local notes, font/theme controls, finite coverage motion, keyboard skip navigation, presentation editing, static snapshots and print styles are included. These are review aids, not clinical software. Local-file automation could not be verified because the browser extension lacks file-URL permission; JSON paste and authored-example paths were verified. Other manual QA limits are recorded separately.

## Inspect the saved evidence

- `PROTOCOL.json` binds executable settings, input hashes and code versions before participant fitting.
- `STUDY_INPUT_FREEZE.json` records all 68 partitions and eight directions by hash; participant index arrays remain private.
- `COHORT_ACQUISITION.json`, `FEATURE_INPUT_MANIFEST.json` and `FEATURE_VALIDATION.json` describe complete acquisition and feature checks without publishing participant records.
- `results/first-run/` and `results/fresh-repeat/` contain complete aggregate results, analysis and independent reconstruction receipts.
- `REPRODUCTION.json` records the complete repeat comparison.
- `COMPONENT_AUDIT_FIRST.json` and its protocol/findings describe separate instrumented released-code checks. They do not establish that the journal figures used the same code path or that the paper is invalid.
- `SOURCE_READING.md` records final-paper/supplement/code reading coverage and its limits.

The source PDFs, participant metadata/identifiers/features, fitted numerical parameters, per-person predictions, private QA and execution Git history are excluded from the public snapshot.

## Website files

- `site/app.js`: study controls and local review workflow.
- `site/audit.js`: structural manifest checks, with authored contract tests.
- `site/study.json`: complete public aggregate projection; participant records are excluded.
- `web-src/`: preserved presentation parts and maintained stylesheet.
- `WEBSITE_RELEASE.json`: runtime hashes used by the publication allowlist.

## Local application and public checks

```sh
python3 -m http.server 8000 --directory site
```

Then open `http://127.0.0.1:8000/`. The application uses local font files and no third-party script service.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.lock
.venv/bin/python check_public_results.py
.venv/bin/python verify_site_data.py
.venv/bin/python verify_page_structure.py
node test_manifest_contracts.mjs
```

These public checks reconstruct every aggregate contrast/descriptive test, verify the complete website projection and run 15 authored manifest-contract checks. They do not train models or reconstruct participant predictions. CI runs these public checks and publication checks; a green CI run must not be described as a new cloud reproduction of the data-dependent study.

To rebuild the presentation from its checked-in parts:

```sh
.venv/bin/python build_site_data.py
.venv/bin/python build_page.py
```

## Complete data-dependent reproduction

Use a separate experiment checkout and retain the committed frozen files for comparison. Review the dataset’s non-commercial research conditions and `DATA_ACCESS.md` first. The scripts use the explicitly published public PCP derivative route, not authenticated raw-image downloads. They do not submit an agreement or request account access.

```sh
.venv/bin/python acquire_metadata.py
.venv/bin/python acquire_derivatives.py
.venv/bin/python validate_structure.py
.venv/bin/python build_features.py
.venv/bin/python check_features.py
.venv/bin/python prepare_study_inputs.py
```

Compare regenerated manifests with the committed versions before fitting. Keep every acquisition failure and exclusion. A feature or code hash mismatch is a stop condition, not permission to replace the protocol. Platform numerical differences may prevent exact equality; record them rather than claiming a repeat. These preparation scripts write regenerated manifests in the experiment checkout, so do not run them over the maintained publication checkout.

With the recorded inputs and frozen code verified, move the saved public reports aside **in the experiment checkout only** so the runner can create its new reports without overwriting them:

```sh
mkdir -p published-evidence
mv results published-evidence/results
```

Then run the complete experiment and independent checks:

```sh
.venv/bin/python run_study.py first-run
.venv/bin/python independent_check.py first-run
.venv/bin/python analyze_study.py first-run
.venv/bin/python run_study.py fresh-repeat
.venv/bin/python independent_check.py fresh-repeat
.venv/bin/python analyze_study.py fresh-repeat
```

Runs refuse to overwrite existing output directories. All participant-level outputs remain under ignored `private-data/`. Allow several gigabytes for numerical provenance. No GPU is required; the runner fixes numerical thread limits to one. The original first outputs and failures must remain intact. This is a focused extension, not a complete reproduction of all source datasets, classifiers, 100 repetitions or 25 settings.

## Sources and conditions

Original article: Jafrasteh, Adeli, Pohl, Kuceyeski, Sabuncu and Zhao, Scientific Reports 15, 28745 (2025), DOI10.1038/s41598-025-12026-2. The final paper is CC BY-NC-ND 4.0; its PDFs and adapted figures are not bundled. Our diagrams describe this study’s own accounting comparison.

The reviewed implementation is `BahramJafrasteh/classifier_test` at `7459f29476f45de5277465096eb63d265bd46efe`, GPL-3.0. It is not bundled or silently patched. The component audit extracts reviewed functions only from that separately acquired source; its instrumented fixtures do not run the full legacy program or external pickles.

ABIDE and PCP data are subject to their source conditions, including non-commercial research and attribution; see `DATA_ACCESS.md` and the linked primary policies. Public aggregate research evidence retains those non-commercial source conditions. Authored software is MIT; locally served Bricolage Grotesque and Public Sans fonts retain their SIL OFL 1.1 notices. Software licensing does not waive data or third-party terms.
