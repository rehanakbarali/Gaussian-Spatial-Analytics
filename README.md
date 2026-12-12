# Gaussian Spatial Analytics (GSA)

**Status:** Research and teaching codebase; synthetic demonstrations; not a validated scientific release.

Gaussian Spatial Analytics (GSA) is a small Python research codebase for exploring selected mathematical and computational methods involving multivariate Gaussian distributions, covariance, spatial kernels, anomaly scoring, and statistical estimation.

The repository currently contains a three-dimensional Gaussian mathematics module, geometry utilities, three seeded synthetic experiment demonstrations, and a small unit-test suite. The methods implemented are established statistical techniques. The repository does **not** claim a novel Gaussian theory, general performance improvement, real-world deployment validation, or cryptographic security.

## Research questions

The current research charter identifies three questions:

1. How do correlation and covariance estimation affect anomaly scores?
2. Under what assumptions does inverse-variance weighting improve a measurement estimate?
3. How do sampling layouts and bandwidth change Gaussian-kernel spatial interpolation error?

These are research questions, not conclusions. Results must be evaluated against explicit baselines, assumptions, repeated trials, and held-out data before broader claims are made.

## What is in the repository?

| Area | Contents |
|---|---|
| `gsa/` | Gaussian distribution, Mahalanobis distance, geometry, and estimation utilities |
| `experiments/gsa_01_anomaly_detection/` | Standardized Euclidean and Mahalanobis anomaly-score comparison |
| `experiments/gsa_02_sensor_fusion/` | Inverse-variance fusion under independent-error and sensor-bias scenarios |
| `experiments/gsa_03_spatial_estimation/` | Nearest-neighbour, inverse-distance, and Gaussian-kernel spatial estimation |
| `examples/` | Small geometry and Gaussian visualization examples |
| `tests/` | Unit tests for selected Gaussian and geometry behavior |
| `docs/` | Research charter, mathematical definitions, technical reference, provenance, and licensing notes |
| `research/` | Append-only activity and findings records, plus research templates |
| `results/` | Reserved for reproducible experiment outputs and their metadata |

## Mathematical foundation

The three-dimensional Gaussian implementation uses a mean vector \(\mu \in \mathbb{R}^3\) and a symmetric positive-definite covariance matrix \(\Sigma \in \mathbb{R}^{3\times3}\).

The squared Mahalanobis distance is

\[
d^2(x,\mu)=(x-\mu)^T\Sigma^{-1}(x-\mu).
\]

The corresponding unnormalized Gaussian kernel is

\[
K(x)=\exp\left(-\frac{1}{2}d^2(x,\mu)\right).
\]

The normalized trivariate Gaussian density is

\[
p(x)=\frac{1}{(2\pi)^{3/2}\sqrt{\det\Sigma}}
\exp\left(-\frac{1}{2}d^2(x,\mu)\right).
\]

The normalized density and unnormalized kernel are different quantities and must not be interchanged. The implementation and assumptions are described in [`docs/MATHEMATICS.md`](docs/MATHEMATICS.md) and [`docs/TECHNICAL_REFERENCE.md`](docs/TECHNICAL_REFERENCE.md).

Other implemented methods include:

- **Inverse-variance fusion:** assumes independent, unbiased scalar measurements with known, strictly positive variances. Bias or correlated errors require a different model.
- **Gaussian-kernel spatial estimation:** a Nadaraya–Watson-style kernel smoother. It is not Gaussian-process regression or kriging and does not provide calibrated predictive uncertainty.

These are established methods, not claims of original mathematical discovery.

## Experiments

All three experiment scripts generate synthetic data at runtime and use fixed random seeds for repeatability.

### GSA-01 — Anomaly scoring

Compares standardized Euclidean scores with covariance-aware Mahalanobis scores on a seeded synthetic three-dimensional dataset. It reports precision and recall for the highest-scoring fraction.

### GSA-02 — Sensor fusion

Compares unweighted averaging and inverse-variance weighting for synthetic sensors with different error variances. It includes an intentionally biased-sensor scenario to demonstrate why the assumptions behind inverse-variance fusion matter.

### GSA-03 — Spatial estimation

Compares nearest-neighbour, inverse-distance weighting, and a Gaussian-kernel smoother on a synthetic two-dimensional field. The current script uses a fixed bandwidth; it does not independently optimize that bandwidth.

**Interpretation:** these scripts are demonstrations of experimental infrastructure. A single seeded synthetic run does not establish general superiority. The research charter calls for multiple conditions and seeds, explicit evaluation rules, held-out data, uncertainty analysis, and independent review.

A previously recorded synthetic run found that the fixed-bandwidth Gaussian smoother did not outperform nearest-neighbour estimation in that run. This negative result must remain visible; it should not be generalized beyond the tested setup.

## Installation

Use Python 3 and install the dependencies from the repository root:

```bash
python -m pip install -r requirements.txt
```

The requirements file specifies NumPy and Matplotlib. The experiment scripts use NumPy; Matplotlib is used by visualization examples.

## Run the experiments

Run commands from the repository root:

```bash
python -m experiments.gsa_01_anomaly_detection.run
python -m experiments.gsa_02_sensor_fusion.run
python -m experiments.gsa_03_spatial_estimation.run
```

Each script prints its synthetic setup and numerical comparison. The fixed seeds make the demonstrations repeatable under compatible software environments; they are not a source of cryptographic entropy.

## Run the tests

From the repository root:

```bash
python -m unittest discover -s tests -v
```

The tests cover selected implementation properties. A passing test suite does not establish scientific novelty, broad numerical superiority, real-world suitability, or security. Record the Python and dependency versions alongside any reported result.

## Reproducibility and reporting

When adding an experiment or reporting a result:

1. State the research question and hypothesis before evaluating outcomes.
2. Record the data-generating process or dataset source, parameters, units, random seed, and software versions.
3. Define baselines and evaluation metrics before selecting a result.
4. Use multiple independent trials and held-out evaluation where appropriate.
5. Report uncertainty, sensitivity, failure cases, and negative results.
6. Preserve raw outputs and link them to the exact code revision.
7. Distinguish exploratory synthetic demonstrations from independently replicated findings.

Do not describe a plot or a single numerical comparison as proof of a general claim.

## Limitations and current research status

- The initial experiments use synthetic data; no real-world dataset validation is established by these demonstrations.
- The Gaussian and estimation formulas are established statistical methods.
- The fixed-bandwidth spatial smoother has not been shown to outperform the baselines generally.
- The implementation tests cover selected cases, not every numerical edge case or application domain.
- The current `Gaussian3D` dataclass uses NumPy arrays; although the dataclass is frozen, its contained arrays are mutable. Callers should not mutate its stored mean or covariance arrays.
- Individual student contributions have **not yet been independently verified**.
- Candidate license texts and licensing guidance are present, but the repository documentation states that no operative project license has been applied. Do not assume that the code is available under a particular open-source license until the repository owner resolves this.

See [`docs/RESEARCH_CHARTER.md`](docs/RESEARCH_CHARTER.md), [`docs/PROVENANCE.md`](docs/PROVENANCE.md), and [`docs/LICENSE_SELECTION.md`](docs/LICENSE_SELECTION.md) for the detailed scope, provenance, and licensing status.

## Provenance and contributions

The repository records that AI assistance was used in preparing the mathematical implementation, experiment scripts, documentation, and packaging. Rehan's individual contributions remain **not yet verified**. The repository owner should document which work Rehan personally designed, wrote, tested, understood, or revised, along with collaborators, mentor input, source material, and AI assistance.

The presence of code in this repository must not be treated by itself as evidence of an independent research discovery.

## Research records and integrity

The `research/ACTIVITY_LOG.md` and `research/FINDINGS_LOG.md` files preserve project activity and findings, including limitations and superseded observations. New records should be appended without silently rewriting historical entries.

`SHA256_MANIFEST.json` records SHA-256 digests for tracked files other than the manifest itself. After changing a tracked file, regenerate and verify the manifest against the exact repository tree.

## Licensing

**No operative project license is currently declared in the repository documentation.** Candidate license texts are not, by themselves, a grant of permission. Check [`docs/LICENSE_SELECTION.md`](docs/LICENSE_SELECTION.md) and obtain the repository owner's licensing decision before reusing or redistributing the project.

## Disclaimer

This repository is a research and educational working package. It is not a certified safety-critical system, medical or engineering decision system, validated ADAS component, cryptographic key-generation system, or production security library. No such application suitability or security property is established by the code or experiments currently included.
