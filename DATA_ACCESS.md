# Public derivative acquisition

This project uses the ABIDE Preprocessed Connectomes Project route documented at its canonical GitHub Pages site, not the authenticated NITRC raw-image downloads. The published PCP page explicitly supplies public S3 derivative and phenotype URLs. Nilearn's maintained ABIDE description states non-commercial research use. The original ABIDE I page specifies Attribution-NonCommercial-ShareAlike 3.0, dataset and funding attribution, and registration for its NITRC download route. No account, waiver, agreement submission or security-warning bypass is performed here.

Acquisition is for this non-commercial methodological study. Participant-level phenotype files, identifiers, imaging derivatives, extracted features and any linkage remain private and outside Git. Public deliverables will use aggregate results and study-contract evidence, with source acquisition instructions and hashes. No participant-level clinical conclusion is an application output. This decision does not turn the input licence into a permissive software licence; released-source code remains GPL-3.0 and data terms are separate.

## Prospective acquisition scope

Before fetching any ROI body, retain this plan and the acquisition script in Git. Download the exact published phenotype CSV and construct the complete list of distinct usable FILE_ID values in source order. Use only the C-PAC, nofilt_noglobal, rois_cc200 derivative template given by PCP and the paper. Do not substitute another pipeline or atlas to avoid missing files.

Visit every listed derivative. Record byte hashes, HTTP status, size and transport failures. Use four concurrent requests, at most three attempts per file, and no certificate override. A genuine404 is retained as unavailable, not silently replaced. Other unresolved failures leave acquisition incomplete. Existing bodies are never overwritten; verify their recorded checksums on reuse. No model, similarity label, classifier outcome, p-value or favourable subset is scored during acquisition.

After complete acquisition, structural validation may identify nonfinite or constant coordinates and missing required source metadata. Freeze those eligibility rules and the complete input manifest before any classifier evaluation. A cohort mismatch with the paper's849 subjects must be reported, not corrected by selecting a favourable subset. Study design and inference remain prospective until a separate protocol is committed.
