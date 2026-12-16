# Gaussian Spatial Analytics (GSA)

**Research status:** exploratory mathematical and computational research, with a public forward-sampling implementation and supplementary synthetic demonstrations. Inverse reconstruction, parameter identifiability, reconstruction advantage, independent validation and application performance have not been established.

## Research direction

Gaussian Spatial Analytics investigates three-dimensional Gaussian models, geometric transformations, finite planar observations, and the information that can or cannot be recovered from those observations.

The current public implementation includes:
- a trivariate Gaussian model with positive-definite covariance;
- an orthonormal frame for an oriented plane;
- Rodrigues rotation about the plane normal;
- finite planar grid-cell construction; and
- a candidate forward sampler that evaluates an amplitude-scaled 3D Gaussian density at finite plane-cell centres.

The primary research questions are:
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
| Gaussian density sampled on a finite plane | `gsa/geometry.py:global_gaussian_plane_sample` | Candidate forward model; not an inverse solver |
| Offline visualization | `examples/finite_plane_sample.py` | Illustrative synthetic visualization |

The exact public forward mapping and coordinate conventions are documented in [`docs/GEOMETRIC_MODEL.md`](docs/GEOMETRIC_MODEL.md).

## Research status

**Implemented:** the public forward-sampling components listed above.

**Unit-tested:** selected frame orthonormality, rotation orthogonality, grid shape, finite positive sample values, amplitude scaling, covariance rejection and an isotropic rotation case. These tests do not test parameter recovery or identifiability.

**Open research:** parameter symmetries, observational equivalence, identifiability from finite observations, reconstruction error, conditioning, sensitivity to noise and comparison with conventional inverse methods.

**Reported but not independently reproduced:** a separate project record describes a seeded float64 sanity diagnostic over 5,000 synthetic cases for a proposed candidate. Its diagnostic script and raw outputs are not included in this public repository. It is not a reconstruction-accuracy benchmark, proof or performance result. See [`docs/CLAIM_EVIDENCE_MATRIX.md`](docs/CLAIM_EVIDENCE_MATRIX.md).

**Not established:** a general identifiability theorem, sample-complexity bound, superior reconstruction method, real-world application improvement or suitability for safety-critical applications.

## Supporting synthetic demonstrations

The repository also retains three seeded demonstrations using established methods:
- **GSA-01 — anomaly scoring:** standardized Euclidean versus Mahalanobis scoring.
- **GSA-02 — sensor fusion:** inverse-variance fusion under independent, unbiased scalar-error assumptions, including a biased-sensor scenario.
- **GSA-03 — spatial estimation:** nearest-neighbour, inverse-distance and Gaussian-kernel smoothing.

These are supplementary demonstrations, not validation of the finite-plane reconstruction research. The recorded GSA-03 result found that the fixed-bandwidth Gaussian smoother did not outperform nearest-neighbour in that particular synthetic run. Preserve this negative result and do not generalize it.

## Installation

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

Tests cover selected implementation properties only. A passing test suite does not establish mathematical novelty, parameter identifiability, reconstruction performance or field suitability.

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

## Provenance and licensing

AI assistance was used in preparing parts of the mathematical implementation, experiment scripts, documentation and packaging. The available repository records do not independently establish the exact individual contribution of each person. Contribution statements should be based on verifiable work history and confirmed by the people named.

**Licensing:** Rehan Akbarali's eligible original software contributions are offered under Apache License 2.0, and eligible original public documentation contributions under CC BY 4.0, only to the extent he holds or is authorized to grant the relevant rights. See the [scope of grant](LICENSE.md), [Apache-2.0 text](LICENSES/Apache-2.0.txt), and [CC BY 4.0 legal code reference](LICENSES/CC-BY-4.0.md). This is not a blanket license for all repository materials; the contribution and third-party clearance audit remains incomplete.

## Scope

This is a mathematical and computational research package focused on three-dimensional Gaussian modelling, computational geometry, finite planar observations, numerical methods and statistical estimation. Its current implementation is exploratory and is not presented as a validated production or safety-critical system. Detailed research limitations are recorded in [`docs/LIMITATIONS.md`](docs/LIMITATIONS.md).
