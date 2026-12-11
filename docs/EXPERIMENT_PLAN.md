# Proposed finite-plane reconstruction experiment plan

**Status: PROPOSED — NOT YET EXECUTED**

## Objective

Evaluate whether finite planar Gaussian observations permit accurate and stable estimation of parameters under a fully specified forward model, and compare any geometry-aware estimator with conventional baselines.

## Prerequisites

Before execution:
1. Freeze the forward observation operator and parameter domain.
2. State coordinate, angle, amplitude, scale and covariance conventions.
3. Define parameter symmetries and decide whether evaluation targets parameters or equivalence classes.
4. Define the noise model and observation-generation process.
5. Specify all estimators and baseline settings before comparing outcomes.

## Experimental factors

Vary, under a documented design:
- number of planes;
- plane inclination, azimuth and offset;
- rows, columns and grid spacing;
- covariance eigenvalues and condition number;
- isotropic, repeated-eigenvalue and anisotropic covariance cases;
- amplitude and displacement ranges;
- noise level and noise distribution;
- finite precision and solver initialization.

## Baselines

At minimum, compare:
- conventional nonlinear least squares on the same forward model;
- a geometry-aware estimator only after its objective and constraints are specified;
- where justified, a Bayesian estimator with explicit likelihood and prior.

Use identical synthetic observations, parameter bounds, stopping criteria and accuracy tolerances. Do not compare a tuned method with an untuned baseline.

## Metrics

Report:
- observation-space residual;
- parameter error only for identifiable parameters;
- error modulo declared parameter symmetries where appropriate;
- valid-solution retention;
- failure and non-convergence rate;
- Jacobian singular values and conditioning diagnostics;
- sensitivity to noise, plane design and initialization;
- runtime and peak memory under a recorded environment.

## Repetition and reporting

Use multiple independent seeds and held-out parameter configurations. Preserve generation parameters, raw outputs, software versions and exact code revision. Report negative results and all excluded cases. Separate exploratory runs from confirmatory evaluation.

## Current status

No reconstruction experiment described in this plan is claimed to have been run by the current public repository. The existing GSA-01/02/03 scripts are separate supplementary demonstrations and do not satisfy this plan.
