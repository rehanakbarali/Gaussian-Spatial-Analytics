# Public claim-to-evidence matrix

| Claim | Current status | Public evidence | Permitted wording |
|---|---|---|---|
| Trivariate Gaussian model | IMPLEMENTED | `gsa/gaussian.py`; `docs/MATHEMATICS.md` | “Implements conventional trivariate Gaussian density and Mahalanobis calculations under positive-definite covariance.” |
| Plane frame | IMPLEMENTED / SELECTIVELY TESTED | `gsa/geometry.py`; `tests/test_geometry.py` | “Constructs an orthonormal plane frame under the documented angle convention.” |
| Finite plane sampling | IMPLEMENTED / SELECTIVELY TESTED | `plane_cell_centers`; `global_gaussian_plane_sample`; `examples/finite_plane_sample.py` | “Evaluates a candidate transformed 3D Gaussian density at finite plane-cell centres.” |
| Global-profile representation | CANDIDATE IMPLEMENTATION; SOURCE EQUIVALENCE NOT ESTABLISHED | Public candidate sampler; source docstring explicitly disclaims source equivalence | “A candidate global-profile forward sampler is implemented; it is not asserted to reproduce private USGF/GGC semantics.” |
| Inverse reconstruction | NOT IMPLEMENTED | No inverse solver in the inspected public source | Do not claim parameter recovery is implemented. |
| Identifiability theorem | NOT ESTABLISHED | No theorem or validated identifiability analysis in public repository | Describe as an open research question. |
| Earlier co-moving parameterization defect | REPORTED PROJECT HISTORY; PUBLIC DERIVATION NOT PRESENT | Outreach briefs report the structural weakness | Attribute as reported project history until derivation and counterexample are published. |
| 5,000-case numerical diagnostic | REPORTED IN PRIVATE PROJECT RECORD; NOT IN PUBLIC REPOSITORY; NOT INDEPENDENTLY REPRODUCED | Private R-141 record summarized in outreach audit; diagnostic script/raw outputs absent from private main | “A private project record reports a narrow seeded float64 sanity diagnostic over 5,000 synthetic cases for a proposed candidate; it is not a reconstruction benchmark or proof.” |
| Reconstruction accuracy / sample efficiency | NOT ESTABLISHED | No matched reconstruction benchmark | Describe only as proposed evaluation. |
| Bayesian calibration | PROPOSED | Marzouk-style brief proposes likelihood/prior and coverage tests; no public implementation | Describe as future research. |
| Industrial/ADAS/AI application improvement | NOT ESTABLISHED | Company briefs state potential relevance; no application validation | Describe as exploratory research direction only. |
| Cryptographic security or key generation | NOT ESTABLISHED / OUT OF PUBLIC GSA SCOPE | Public package has no cryptographic implementation; private crypto track remains separate | Do not claim or imply cryptographic security, entropy or key generation. |
| GSA-01/02/03 synthetic demonstrations | SYNTHETICALLY DEMONSTRATED IN HISTORICAL PACKAGE RECORD | Experiment scripts and findings log | Describe each only within its stated synthetic setup; preserve the negative GSA-03 result. |

## Status definitions

- **IMPLEMENTED:** code exists at a pinned public commit.
- **SELECTIVELY TESTED:** named software tests cover selected properties.
- **SYNTHETICALLY DEMONSTRATED:** a recorded experiment ran on stated synthetic inputs.
- **REPORTED, NOT INDEPENDENTLY REPRODUCED:** a project record exists but replayable source/output or independent rerun is absent.
- **PROPOSED:** not yet executed or ratified.
- **NOT ESTABLISHED:** current evidence does not support the claim.
