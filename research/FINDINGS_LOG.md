# Findings and verification log

## Scope and status

This is a record of package-level verification performed on 2026-12-08. It is not a claim of independent scientific replication or peer review. Results below are from the included synthetic examples.

## Software verification

- Unit tests: **11 passed, 0 failed** (`python -m unittest discover -s tests -v`).
- GSA-01 anomaly demonstration: **completed successfully**.
  - 500 normal training observations; 900 normal test observations; 100 synthetic anomalies.
  - Standardized Euclidean top-10%-precision/recall: 0.700 / 0.700.
  - Mahalanobis top-10%-precision/recall: 0.990 / 0.990.
  - Interpretation: one seeded synthetic setup only; does not establish general superiority or novelty.
- GSA-02 sensor-fusion demonstration: **completed successfully**.
  - Independent unbiased scenario: mean RMSE 0.7702; weighted RMSE 0.4461.
  - First sensor biased by +2: mean RMSE 1.0065; weighted RMSE 1.5841.
  - Nominal fused variance under the stated independent/unbiased assumptions: 0.19048.
  - Interpretation: illustrates sensitivity to violated assumptions; not a general performance claim.
- GSA-03 spatial-estimation demonstration: **completed successfully**.
  - 100 synthetic training stations; 300 held-out query locations.
  - Nearest-neighbor MAE/RMSE: 0.1602 / 0.2110.
  - Inverse-distance MAE/RMSE: 0.1970 / 0.2624.
  - Gaussian-kernel (bandwidth 0.5) MAE/RMSE: 0.2042 / 0.2573.
  - Interpretation: the fixed-bandwidth Gaussian kernel did not outperform nearest-neighbor in this run; bandwidth was not selected by independent validation.

## Mathematical scope verified from documentation

- The repository distinguishes the normalized trivariate Gaussian density from the unnormalized Gaussian kernel.
- Mahalanobis distance is defined for symmetric positive-definite covariance.
- Inverse-variance fusion is stated under independent, unbiased scalar errors with known positive variances.
- The spatial estimator is described as a Gaussian-kernel smoother, not Gaussian process regression or kriging.

## Unresolved research work

- No field-data validation is included.
- No systematic multi-seed or multi-condition benchmark is included.
- No independent literature review or peer review is evidenced by this archive.
- No verified student contribution statement is present.
- No claim of mathematical novelty, practical superiority, or publication readiness is supported.
- The live GitHub repository and branch were not available for comparison during this package build.

## Evidence integrity

The numerical values above are the outputs from the scripts as executed in this package build. Preserve the seeds, parameters, source scripts, and limitations when re-running or citing them. Do not generalize these results beyond their stated synthetic setup.

## Legacy geometry restoration — release v2026-12-08.3

The prior GSA v4 handover contains `gsa/geometry.py` and `tests/test_geometry.py`; both were absent from v2026-12-08.2. The reason for their omission was not documented, so the deletion cannot be classified as intentional. The implementation and its seven regression tests have been restored, together with `docs/TECHNICAL_REFERENCE.md` and `examples/finite_plane_sample.py`.

The prior GSA v4 archive also contains a separate five-item teaching-toy script. It was not restored because those examples cover several unrelated domains and are not needed by the focused Gaussian mathematics release. This is a documented scope exclusion, not a claim that the historical files were intentionally deleted from the original project.

**Verification after restoration:** 18 tests passed, 0 failed (`python -m unittest discover -s tests -v`), including all seven geometry regression tests. A Python startup warmup warning from an unrelated spreadsheet runtime appeared on stderr; the test process exited successfully.

## Historical GitHub checkpoint — superseded

An earlier read-only check observed commit `519de9ed164337e13fd9ebf7911a001ca17f1ea9` and reported only a partial archival-export README. At that checkpoint, `gsa/geometry.py` and `tests/test_geometry.py` were not found in the historical standalone baseline commit `6fd95ddd2931e1ca5238dd6bc2806ca192317229`.

That earlier observation is retained for audit history only. It must not be used as a description of the latest remote `main` tree. The later review below supersedes its current-state conclusions.

## License-material packaging — v2026-12-08.4

Candidate license materials were added for rights-holder review. The canonical
Apache-2.0 text is included in `LICENSES/Apache-2.0.txt`; the official CC BY 4.0
legal code is linked in `LICENSES/README.md`. Neither license has been applied.
There is no root-level `LICENSE` file. Copyright ownership, contributor
permissions, and textbook redistribution/adaptation rights remain unresolved.
This packaging step does not clear the repository for public release.


## Latest live GSA repository re-verification — 2026-12-08

Repository: `rehanakbarali/Gaussian-Spatial-Analytics`

- Latest observed `main` HEAD: `da26e337c6c36a09faadaa5ca013f64ee949a266` (commit timestamp `2026-12-07T19:36:42Z`).
- `PACKAGE_VERSION.txt` on remote `main`: `2026-12-08.4`.
- Branch search returned `main` only; a subsequent cursor page returned no additional branches.
- Repository-scoped pull-request search returned no PRs.
- The following paths were fetched successfully from remote `main`: `gsa/geometry.py`, `tests/test_geometry.py`, `docs/TECHNICAL_REFERENCE.md`, `examples/finite_plane_sample.py`, `LICENSES/README.md`, `docs/LICENSE_SELECTION.md`, `SHA256_MANIFEST.json`, `docs/MATHEMATICS.md`, and `research/CONTRIBUTIONS_TEMPLATE.md`.
- Therefore, the geometry implementation, its seven regression tests, technical reference, and finite-plane example are now confirmed present on remote `main`. The earlier statement that these files were absent from current remote `main` is superseded. The historical-baseline observation remains valid only for the exact older commit previously checked.
- `LICENSE` at repository root returned 404. Candidate licensing notes are present, but no operative license has been applied.
- `docs/PROVENANCE.md` continues to state that the mathematical implementation, experiment scripts, documentation, and packaging were prepared with AI assistance; individual student work remains “Not yet verified.”
- The combined commit status endpoint returned an empty status list. This is not evidence that tests passed; no remote test workflow was run in this review.
- The repository's `SHA256_MANIFEST.json` is present, but this review did not recompute every listed hash against a complete remote-tree export.

### Verification boundary

This was a read-only review of repository metadata, branch/PR search results, the latest commit, and selected files. No branch, commit, PR, or push was created. The previously recorded 18 passing tests remain a local-package verification result and must not be represented as a fresh test run against remote `main`.

### Synchronization action

The accompanying Git synchronization patch updates only `research/ACTIVITY_LOG.md`, `research/FINDINGS_LOG.md`, and the corresponding two SHA-256 entries in `SHA256_MANIFEST.json`. It preserves the earlier repository observation as historical context and adds the latest verified state. Apply it on a review branch based on `da26e337c6c36a09faadaa5ca013f64ee949a266`; do not overwrite `main` directly. Recheck the base HEAD, inspect the resulting diff, and run the complete test suite before merging.


### Historical append fragments (retained verbatim)

The following two records are historical preparation/audit records. Their original dates, branch scope and statements are preserved. The 12 December-labelled fragment describes the earlier README draft, not the later outreach-aligned README now on main. It is not new verification or a claim that the earlier draft was applied to main. The current audit follows.

## SHA-256 manifest reconciliation — documentation branch — 2026-12-11

At documentation branch HEAD `7150eec3acaaf0d25428abba1165663f8a13fbc9`, the recursive Git tree contained 40 blobs including the manifest. The replacement manifest covers the remaining 39 files.

- 38 existing manifest entries were independently recomputed and matched.
- `APPLY_PATCH_README.md` was present in the tree but absent from the manifest; its SHA-256 was added.
- Four manifest entries were stale because their paths were absent from the tree: `.gitignore`, both `docs/questionnaires/GSA_Consolidated_Questionnaire_Bank` files (DOCX and PDF), and `research/PRE_PUSH_REVIEW.md`.
- No hash mismatch was found among the 38 existing paths.
- The manifest itself is excluded from its own inventory.

This is file-integrity verification only. It does not establish test success, mathematical validity, scientific reproducibility, Task 2 completion, or Revision 3 adoption. Task 2 remains OPEN. Revision 3 remains a separate candidate. No source code, derivations, negative findings, or contribution records were changed.




## 2026-12-12 — README draft scope and verification boundary

- The README at the exact PR #2 head `ff73162154ca2599fa33b9278248e8e97e545181` contains only the project heading; this draft is intended as a separate documentation update.
- The draft's three research questions follow `docs/RESEARCH_CHARTER.md`. Its formula descriptions follow `docs/MATHEMATICS.md` and `docs/TECHNICAL_REFERENCE.md`; its provenance statements follow `docs/PROVENANCE.md`.
- The experiment descriptions and module invocation commands were checked against the three current experiment scripts. The installation command follows `requirements.txt`; the test command follows the existing unittest layout.
- The draft retains the recorded negative spatial-estimation result and limits it to the previously recorded synthetic run. It does not claim general superiority, scientific novelty, independent replication, ADAS validation, or cryptographic security.
- The repository's current documentation states that no operative project license has been applied and that Rehan's individual contributions are not yet verified. The draft preserves both qualifications.
- This is a content-to-source review, not a fresh test or experiment execution. The README has not yet been committed. The manifest must be regenerated from the final branch index after README and log updates are staged; no manifest hash is asserted by this finding.


## 2026-12-11 — Current-main outreach integrity findings (documents labelled 2026-12-12)

- Pinned baseline: `cf0a1fbfb03c25627c396514905e9147c7b42302`. README and charter lead with finite-plane observations, distinguish forward evaluation from identifiability and inverse recovery, and preserve the supplementary synthetic experiments. Five supporting research documents are present. Reported private 5,000-case diagnostic is not independently reproduced, and reconstruction/industrial/cryptographic performance is not established.
- Manifest audit: 50 tracked blobs including the manifest; 49 payloads. Previous manifest had 39 entries, 12 missing, 2 stale and 2 mismatched digests. Missing paths: `APPLY_INSTRUCTIONS.md`, `PREPARATION_REPORT.md`, `docs/CLAIM_EVIDENCE_MATRIX.md`, `docs/EXPERIMENT_PLAN.md`, `docs/GEOMETRIC_MODEL.md`, `docs/IDENTIFIABILITY_AND_LIMITATIONS.md`, `docs/MANIFEST_RECONCILIATION_2026-12-11.md`, `docs/RESEARCH_OVERVIEW.md`, `research/ACTIVITY_LOG_APPEND_2026-12-11.md`, `research/ACTIVITY_LOG_APPEND_2026-12-12.md`, `research/FINDINGS_LOG_APPEND_2026-12-11.md`, `research/FINDINGS_LOG_APPEND_2026-12-12.md`. Stale paths: `docs/PUBLIC_REPOSITORY_REVIEW_2026-12-10.md`, `research/UPLOAD_NOTE_2026-12-10.md`. Mismatches: README.md and docs/RESEARCH_CHARTER.md. Actual README SHA-256: `37816e3cb2678051c6533d8dcebb07666b8998828338558115f3b1e0be31b1b3`. The old README digest was `d17812eb083f9939e51935de4c3e50a421adff3d752a0309cbdfd3f545d71285`. The replacement manifest is constructed from the exact complete tree and the final appended log bytes.
- Fresh existing suite: `python -m unittest discover -s tests -v`, Python 3.13.5, NumPy 2.3.5, Matplotlib 3.10.8, 18/18 passed in 0.011 s. Four source modules, both test files, and requirements matched pinned Git blob IDs before execution; DNS blocked direct clone. No full checkout, fresh dependency install, CI run or independent human validation claimed.
- New documentation issue GSA-DOC-01: in `docs/GEOMETRIC_MODEL.md` section 2, the displayed cross-product normal has its first two coordinates interchanged. From the stated basis, the cross product is (sin(theta) cos(phi), sin(theta) sin(phi), -cos(theta)). For theta=pi/2 and phi=0 the code/stated basis gives (1,0,0), while the printed formula gives (0,1,0), parallel to e_u rather than perpendicular. The current source computes the cross product correctly; the documentation expression is erroneous. Do not treat the printed formula as verified. A narrow erratum is recommended, pending approval; this correction does not modify the model document.
- New documentation issue GSA-DOC-02: exact observational equality defines an equivalence relation, but a fixed positive pairwise distance tolerance need not be transitive. The tolerance wording in `docs/IDENTIFIABILITY_AND_LIMITATIONS.md` should distinguish approximate indistinguishability from an exact equivalence relation. For scalar outputs 0, 0.75 epsilon, 1.5 epsilon, adjacent pairs are within epsilon but the endpoints are not. No new parameter convention adopted.
- Existing public implementation still has the earlier angle domain, not the amended approved D-02 contract. Task 2 OPEN; D-01–D-08 remain approved, Revision 3 unadopted. No private documents recovered, no outreach clearance or independent human sign-off. Research scope, code, tests and all existing supporting documents remain unchanged. No merge authorized.


## 2026-12-11 — GSA-DOC-01 and GSA-DOC-02 correction candidate

- GSA-DOC-01: corrected the displayed normal to (sin(theta) cos(phi), sin(theta) sin(phi), -cos(theta)), as follows from the stated e_u cross e_v. The source already uses the cross product. At theta=pi/2, phi=0, the correct normal is (1,0,0); the erroneous printed normal is (0,1,0). The regression tests cover the current public inclination interval, orthogonality, unit magnitude, determinant +1 and explicit boundary orientations. The amended D-02 full domain/canonicalization remains approved but unimplemented in this public baseline; no source change proposed here.
- GSA-DOC-02: exact equality of observations under fixed deterministic F and D remains the equivalence relation; a positive metric tolerance defines compatibility, not necessarily a transitive relation. The tests use scalar values 0, 0.75, 1.5 with tolerance 1, and the actual forward sampler with amplitudes 1, 1.75, 2.5 and tolerance equal to the unit-amplitude observation. Both adjacent comparisons satisfy the threshold and the endpoint comparison violates it. These are counterexamples, not a prescribed metric/tolerance policy, proof of identifiability or inverse-reconstruction benchmark.
- Fresh execution of the existing and added unit tests: 22/22 passed (18 existing, four added), 0 failed, 0 skipped, 0.019 s. Verified source/test inputs against PR #4 Git blob IDs; new test SHA-256 61c77a6f48cb12d089392d2af443c978cfc8f83e3766f0901396e0eb8f1d04ba. Local snapshot only; no fresh dependency installation, full remote checkout, CI, document-rendering verification or independent human approval. Tests verify mathematical witnesses and source behavior, not arbitrary future Markdown edits.
- Both findings are correction candidates pending independent review, not closed. The existing mathematical model, all approved decisions and historical findings remain intact. Task 2 OPEN; Revision 3 unadopted; outreach on hold pending mathematical and recipient-specific reviews. No merge authorized.


The following supplied preparation record is retained verbatim as historical evidence. Its permission and verification limitations describe the preparation session, not the subsequent application checkpoint.


## 2026-12-12 — Public repository remediation findings

- **Baseline:** latest observed `main` commit is `d1f4ca5ef392df0f8214c84ec1acd66e605af2a1`. Repository search returned six branches and no open pull requests.
- **Permissions:** connected GitHub repository metadata reports `pull=true` and `push=false`. No remote write was possible through this integration.
- **Scientific scope:** the public README and research charter describe finite-planar-observation Gaussian-geometric research. The forward sampler is implemented; inverse reconstruction and identifiability are not established.
- **Documentation issue:** the README repeatedly refers to cryptographic key generation, cryptographic security, private USGF/GGC and a private diagnostic. These references are unnecessary to explain the public scientific package and should be removed from the public-facing README. No private research details should be copied into public documentation.
- **Provenance issue:** `docs/PROVENANCE.md` contains third-person instructions directed at the repository owner. Replace these with neutral factual disclosure; do not invent or certify individual contributions.
- **Limitations issue:** no `docs/LIMITATIONS.md` exists at the inspected main revision. A proposed page was prepared to consolidate scientific and application evidence boundaries.
- **Licensing:** no operative root licence was found. Candidate Apache-2.0 and CC BY 4.0 materials remain unapproved. Do not apply a licence until ownership and contributor permissions are confirmed.
- **Root artefacts:** `APPLY_INSTRUCTIONS.md`, `APPLY_PATCH_README.md` and `PREPARATION_REPORT.md` are tracked at the inspected revision. Their archival/removal disposition requires complete tree review and human approval; no deletion is proposed in this patch.
- **Verification limitation:** the connector did not provide push permission or a complete tracked-tree export. No tests were rerun. The manifest was not regenerated because its complete input tree was unavailable.
- **Disposition:** documentation patch prepared locally only; not committed, pushed, merged or deployed.


## 2026-12-12 — Remediation application verification record

- Pinned baseline: d1f4ca5ef392df0f8214c84ec1acd66e605af2a1. Current authenticated connector permits writes; earlier permission denial was a preparation-session limitation. The previous PR #4 and #5 merges were observed, not performed or approved by this application.
- The supplied README, limitations and provenance payloads are byte-identical to the patch. Scientific evidence boundaries, the negative GSA-03 result, unresolved contribution attribution and licensing restrictions are retained. Existing research equations, approved decisions and all software/experiment files remain unchanged.
- All 50 baseline payload digests were recomputed from exact Git bytes during preflight and matched the baseline manifest. Updated inventory: 51 payloads (one new document, four modified payloads); manifest itself excluded. Both canonical log prefixes and supplied historical fragments preserved. Fresh preflight suite: 22/22 passed in 0.029 s; no complete remote checkout, actual git diff --check or CI execution. No new scientific experiment or independent human validation claimed.
- The public scope is standalone Gaussian mathematics and scientific computing. Task 2 remains OPEN; Revision 3 remains unadopted; outreach on hold. This review branch does not constitute merge or publication approval.


## 2026-12-12 — Covariance symmetry candidate verification (GSA-SRC-01 / N-01)

- Source candidate explicitly sets rtol=0.0 and retains atol=1e-12 in the existing np.allclose symmetry check. This is the exact supplied change, not a new covariance policy. Existing mathematical model is unchanged. Fresh local tests of all 22 existing cases passed in 0.029 s on a blob-verified source/test snapshot; not a remote checkout or CI run.
- Direct targeted behavior: matrix [[10,1,0],[1.000001,10,0],[0,0,10]] is accepted by the original validator and rejected by the candidate. Matrix [[10,1,0],[1+5e-13,10,0],[0,0,10]] is still accepted and stored with nonzero asymmetry. Both accept identity. Therefore the candidate addresses the supplied relative-tolerance witness but does not establish a symmetric covariance invariant. Consistent accepted-input canonicalization and reconciliation of the approved tolerance contract remain required. Do not infer robustness, correctness of every covariance input, identifiability or reconstruction from these tests.
- Disposition: review candidate only, not an accepted fix. No licence change, no broad framework extension, no change to approved design decisions, no human approval or finding closure. No merge authorized. Task 2 OPEN, Revision 3 unadopted, outreach HOLD.


## 2026-12-12 — Covariance candidate main-integration disposition

- User explicitly requested integration of the already-pushed exact candidate `3151badc2bfe3cf7b5b65a1f1ecbfbba4e649438` into main after its limitations were disclosed. Historical no-merge instruction superseded for this specific integration only. No new covariance policy adopted, no additional source changes or experiments, and no independent acceptance inferred. The near-symmetric input counterexample and incomplete D-01 canonicalization remain open. Existing test result 22/22 applies to unchanged candidate source/test bytes. Task 2 OPEN; Revision 3 unadopted; outreach HOLD; no licence change. The research log preserves earlier dispositions as historical records.


## 2026-12-12 — GSA-ID-03 and GSA-ID-04 research-only review candidate

- GSA-ID-03: under fixed zero mean, common positive amplitude and unrestricted SPD covariance, a Schur-complement family produces the same entire plane density while changing the 3D covariance. Exact single-plane non-identifiability, not a multi-plane theorem.
- GSA-ID-04: exact consistent positive noiseless planar log samples identify the six unrestricted log-quadratic coefficients iff rank(X)=6. Strict SPD is an open condition; small nullspace perturbations retain admissibility with free effective mean and positive amplitude. Extra parameter constraints require separate analysis. A Cartesian grid with at least three distinct levels along each plane axis has full rank; two levels on either axis fail. Full rank does not guarantee stable estimation or full 3D recovery.
- Reproducibility correction: unchanged diagnostic defaults produce four rows; documentation now contains the explicit command for all seven reported configurations. All seven previously reproduced to reported precision. Fresh integrated unit suite 30/30 passed (22 existing, 8 added); local blob-verified snapshot, not CI or independent human approval. Exact five overlay files retained, including intentional Markdown hard breaks. Findings remain review candidates, not independently accepted. No new multi-plane contract, inverse solver, comparison advantage or source correction established; licensing and D-01 unchanged. Task 2 OPEN; outreach HOLD.
