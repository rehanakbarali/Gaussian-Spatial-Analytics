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
