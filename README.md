# Gaussian Spatial Analytics (GSA)

A small research and software project exploring selected mathematical properties and computational demonstrations involving three-dimensional Gaussian distributions, covariance, distance measures, sensor fusion, and spatial smoothing.

## What is included

- A three-dimensional Gaussian model and associated numerical routines.
- Definitions and implementation notes for Mahalanobis distance, Gaussian density, and the unnormalized Gaussian kernel.
- Conditional inverse-variance fusion for independent, unbiased scalar measurements with known positive variances.
- A Gaussian-kernel spatial smoother.
- Three seeded synthetic demonstrations and associated tests.

## Demonstrations

1. **Anomaly scoring:** compares standardized Euclidean scoring with Mahalanobis distance on one synthetic dataset.
2. **Sensor fusion:** illustrates inverse-variance weighting under the stated assumptions and shows how bias can undermine it.
3. **Spatial estimation:** compares nearest-neighbor, inverse-distance, and Gaussian-kernel smoothing on a seeded synthetic setup.

The recorded spatial experiment did not show the fixed-bandwidth Gaussian kernel outperforming nearest-neighbor. This negative result is retained.

## Scientific status and limitations

The formulas implemented here are established statistical and numerical techniques. The included experiments are synthetic demonstrations, not field validation. They do not establish a novel mathematical theory, a general performance advantage, independent scientific replication, or publication readiness.

The Gaussian-kernel spatial estimator is a Nadaraya–Watson-style smoother. It is not Gaussian process regression or kriging, and it does not provide calibrated predictive uncertainty.

The demonstrations' outputs apply only to their stated seeds, parameters, and data-generating assumptions. Results should not be generalized beyond those conditions.

## Task 2 status

Task 2 remains open. Design decisions D-01 through D-08 have been approved, including the amended full inclination range and periodic azimuth canonicalization. Corrective Revision 3 remains an implementation candidate, not an adopted implementation. Numerical improvements, complete manifest reconciliation, clean-checkout testing and independent human verification remain pending.

## Documentation

- `docs/MATHEMATICS.md` — formulas, assumptions, and scientific boundaries.
- `docs/TECHNICAL_REFERENCE.md` — implementation behavior and input contracts.
- `docs/RESEARCH_CHARTER.md` — research questions and evidence standards.
- `docs/PROVENANCE.md` — assistance and attribution status.
- `research/FINDINGS_LOG.md` — recorded test and synthetic experiment results.
- `research/ACTIVITY_LOG.md` — package activity history.
- `research/CONTRIBUTIONS_TEMPLATE.md` — student-authored contribution statement template.
- `experiments/README.md` — experiment overview.

## Reproduce

From the repository root, using a compatible Python environment:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m experiments.gsa_01_anomaly_detection.run
python -m experiments.gsa_02_sensor_fusion.run
python -m experiments.gsa_03_spatial_estimation.run
```

Check `requirements.txt` and experiment READMEs for the actual dependencies and execution details.

## Contributions and AI assistance

The provenance record states that AI assistance was used in preparing the base mathematics implementation, experiment scripts, documentation, and packaging. Rehan's individual contributions have not yet been independently verified. The repository owner should complete `research/CONTRIBUTIONS_TEMPLATE.md` truthfully, in the student's own words, and be able to explain and demonstrate every claimed contribution.

Do not claim authorship of work the student did not personally perform or understand.

## Licensing

No operative licence is currently applied. Candidate licence materials or guidance do not themselves grant permission. Confirm copyright ownership, contributor permissions, and rights to any third-party or textbook-derived material before selecting and adding a licence.

## Scope separation

This public repository is a Gaussian mathematics and synthetic-experiment project. It does not contain or claim a completed cryptographic construction, secure key-generation method, or cryptographic security result.
