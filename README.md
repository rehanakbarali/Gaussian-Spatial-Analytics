# Gaussian Spatial Analytics (GSA)

**Research status:** exploratory Gaussian-geometric mathematics and forward-model implementation, with supplementary synthetic demonstrations. Reconstruction advantage, independent validation and application performance have not been established.

## Research direction

Gaussian Spatial Analytics investigates how a three-dimensional Gaussian model can be represented and sampled under finite planar geometric observations, and what can or cannot be inferred about model parameters from those observations.

The current public code includes:
- a trivariate Gaussian model with positive-definite covariance;
- an orthonormal frame for an oriented plane;
- Rodrigues rotation about the plane normal;
- finite planar grid-cell construction;
- a candidate forward sampler that evaluates an amplitude-scaled 3D Gaussian density at finite plane-cell centres.

The central research questions are:

1. What is the exact forward map from a global Gaussian profile and finite plane geometry to observed plane samples?
2. Which model parameters are identifiable from a finite collection of planar observations, and which parameter configurations are observationally equivalent?
3. How do plane orientation, sampling density, noise, parameter symmetries and numerical conditioning affect parameter estimation and reconstruction?
4. Can a geometry-aware estimator retain valid solutions while reducing the candidate set or improving accuracy against conventional baselines? This remains a proposed research question, not a demonstrated advantage.

## What is implemented

| Component | Public implementation | Evidence boundary |
|---|---|---|
| Trivariate Gaussian density and Mahalanobis quadratic form | `gsa/gaussian.py` | Conventional established Gaussian mathematics |
| Plane frame | `gsa/geometry.py:plane_frame` | Implements the documented inclination/azimuth convention |
| Rodrigues rotation | `gsa/geometry.py:rodrigues` | Standard active rotation about a finite nonzero axis |
| Finite plane grid | `gsa/geometry.py:plane_cell_centers` | Constructs cell centres on an oriented plane |
| Gaussian density sampled on a finite plane | `gsa/geometry.py:global_gaussian_plane_sample` | Candidate forward model; not an inverse solver and not asserted to be source-equivalent to private USGF/GGC |
| Offline visualization | `examples/finite_plane_sample.py` | Illustrative synthetic visualization |

The exact public forward mapping and coordinate conventions are documented in [`docs/GEOMETRIC_MODEL.md`](docs/GEOMETRIC_MODEL.md).

## Research status: what is and is not established

**Implemented:** the public forward-sampling components listed above.

**Unit-tested:** selected frame orthonormality, rotation orthogonality, grid shape, finite positive sample values, amplitude scaling, covariance rejection and an isotropic rotation case. These tests do not test parameter recovery or identifiability.

**Open research:** parameter symmetries, observational equivalence, identifiability from finite observations, reconstruction error, conditioning, sensitivity to noise and comparison with conventional inverse methods.

**Reported but not independently reproduced:** a separate private project record describes a seeded float64 sanity diagnostic over 5,000 synthetic cases for a proposed, non-ratified global-profile candidate. Its diagnostic script and raw outputs are not included in this public repository. It is not a reconstruction-accuracy benchmark, a proof, a performance advantage or cryptographic evidence. See [`docs/CLAIM_EVIDENCE_MATRIX.md`](docs/CLAIM_EVIDENCE_MATRIX.md).

**Not claimed:** a general identifiability theorem, sample-complexity bound, superior reconstruction method, real-world application improvement, ADAS capability, secure entropy source, cryptographic key-generation method or cryptographic security.

## Supporting synthetic demonstrations

The repository also retains three seeded demonstrations using established methods:

- **GSA-01 — anomaly scoring:** standardized Euclidean versus Mahalanobis scoring.
- **GSA-02 — sensor fusion:** inverse-variance fusion under independent, unbiased scalar-error assumptions, including a biased-sensor scenario.
- **GSA-03 — spatial estimation:** nearest-neighbour, inverse-distance and Gaussian-kernel smoothing.

These are supplementary demonstrations, not validation of the finite-plane reconstruction research. The recorded GSA-03 result found that the fixed-bandwidth Gaussian smoother did not outperform nearest-neighbour in that particular synthetic run. Preserve this negative result and do not generalize it.

## Installation

From the repository root:

```bash
python -m pip install -r requirements.txt
```

## Run the finite-plane example

```bash
python examples/finite_plane_sample.py
```

The example opens a visualization of synthetic 3D Gaussian density values sampled at finite plane-cell centres. It is a forward-model illustration, not a reconstruction experiment.

## Run the supplementary demonstrations

```bash
python -m experiments.gsa_01_anomaly_detection.run
python -m experiments.gsa_02_sensor_fusion.run
python -m experiments.gsa_03_spatial_estimation.run
```

## Run the tests

```bash
python -m unittest discover -s tests -v
```

Tests cover selected implementation properties only. A passing test suite does not establish mathematical novelty, parameter identifiability, reconstruction performance, field suitability or security.

## Research plan and evidence standards

The next research phase should define the observation model and parameter domain, derive the forward map, characterize symmetries and observational equivalence, and design matched comparisons against conventional estimation methods. The planned experiments and required metrics are recorded in [`docs/EXPERIMENT_PLAN.md`](docs/EXPERIMENT_PLAN.md).

Every public research claim should be traceable through [`docs/CLAIM_EVIDENCE_MATRIX.md`](docs/CLAIM_EVIDENCE_MATRIX.md) to a derivation, implementation, test, experiment protocol, raw output and verification status. Proposed work must remain labelled proposed until executed.

## Repository map

- `gsa/` — Gaussian, geometry and estimation code.
- `examples/` — illustrative Gaussian and finite-plane examples.
- `experiments/` — supplementary synthetic demonstrations.
- `tests/` — selected software tests.
- `docs/` — research overview, mathematical model, limitations, experiment plan, evidence matrix, provenance and technical reference.
- `research/` — append-only activity and findings logs and research templates.
- `SHA256_MANIFEST.json` — SHA-256 integrity inventory for tracked files other than itself.

## Provenance, contributions and licensing

The provenance record identifies AI assistance in preparation of the mathematical implementation, experiment scripts, documentation and packaging. Rehan's individual contributions remain **not independently verified**. The repository owner should ensure the contribution statement is completed truthfully by Rehan, in his own words, with supporting source history and demonstrated understanding.

No operative project licence is currently declared. Candidate licence texts do not themselves grant permission. Confirm ownership and rights before reuse or redistribution.

## Scope separation and disclaimer

This public repository is a mathematical and computational research package. It is not a completed cryptographic construction, secure key-generation system, validated ADAS component, certified safety-critical system, medical decision system or production security library. Private USGF/GGC specifications and cryptographic material are maintained separately and are not reproduced or validated by this public package.
