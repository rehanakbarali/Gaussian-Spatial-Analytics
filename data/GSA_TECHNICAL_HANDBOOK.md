# GSA technical handbook — mathematics, historical questions, and reproducibility

**Edition:** Standalone mathematical adaptation, December 2026.  
**Purpose:** Preserve the mathematical substance of the earlier student technical preparation alongside the expanded finite-plane derivation. This is *not* a verbatim reproduction of the earlier application-specific handbook.

## 1. Explain GSA in 60 seconds

Gaussian Spatial Analytics investigates how three-dimensional Gaussian distributions and spatial fields can represent measurements, geometry and uncertainty. The research distinguishes normalized distributions from unnormalized kernels, studies mean/covariance and orientation, examines how a three-dimensional function is sampled along a finite two-dimensional plane, and asks when distinct parameters produce indistinguishable observations. Initial anomaly, fusion and spatial-estimation exercises are software demonstrations, not established research advances.

## 2. Precise mathematical objects

1. A trivariate random vector is a vector of **three random variables**. A two-variable density plotted as a 3D surface is not a trivariate random vector.
2. An SPD covariance matrix represents quadratic spread and coordinate correlation. A positive eigenvalue test and Cholesky decomposition are useful sanity checks.
3. A Gaussian **probability density** integrates to one over its specified domain. An unnormalized Gaussian **kernel** need not.
4. A spatial Gaussian-like field may be a deterministic scalar field, a sample of a Gaussian random field, or the restriction of a probability density; these are not synonyms.
5. A finite sampled plane is a set of observations, not automatically a valid new probability density on that plane.

## 3. Standard multivariate Gaussian

Let `x,mu ∈ R³`, `Sigma=Sigma.T` and `Sigma` SPD.

```text
D²(x) = (x-mu).T * inv(Sigma) * (x-mu)
k(x)  = exp(-D²(x)/2)
p(x)  = k(x) / ((2*pi)^(3/2) * sqrt(det(Sigma)))
```

For a constant positive amplitude `alpha`, multiplying `p` by `alpha` changes its total integral to `alpha` but does not change the center or covariance geometry. If two unconstrained multiplicative amplitude parameters only occur as their product, they cannot generally be distinguished by scalar evaluations.

## 4. Rotation and covariance

An active orthogonal rotation `R` transforms covariance to `R*Sigma*R.T`. Eigenvalues and determinant remain unchanged under the rotation. The chosen coordinate convention must say whether the axes rotate or the data rotate. `R` is orthogonal with `det(R)=+1` for a proper rotation; its transpose is its inverse.

A scale factor `s>0` in standard-deviation units transforms covariance to `s² R*Sigma0*R.T`, giving determinant `s^6 det(Sigma0)` in three dimensions.

## 5. Finite-plane geometry

The historical research used the idea of selecting a finite two-dimensional sheet from a surrounding three-dimensional field. Distinguish the global anchor `(X,Y,Z)` from local sheet coordinates `(x,y)`. Specifying only a point and vague direction does not generally identify a unique sampled grid; give its normal, local axes, row/column counts, spacing and unit conventions.

Under the explicit convention recorded in `archive/history/GLOBAL_PROFILE_PLANE_SAMPLING_DERIVATION_2026-11-28.md`, the plane can be sampled at cell centers after constructing an orthonormal frame and fixed global Gaussian profile. The archive's implementation is in `gsa/geometry.py` and tests in `tests/test_geometry.py`.

## 6. Identifiability, failures and precision

- A positive Gaussian scalar value usually describes a level surface, not a unique 3D location.
- Isotropic covariance does not reveal a rotation orientation.
- A co-moving Gaussian can lose absolute translation/orientation in its sampled scalar matrix.
- Distinct parameterizations can represent the same covariance; finitely many matching probes do not establish global equality.
- Floating-point rounding, underflow and covariance ill-conditioning can change observable behavior. Report precision, condition number, units, error tolerance and seed.
- A plane-restricted function needs a declared interpretation before it can be normalized or integrated as a planar density.

## 7. Three educational experiment tracks

**GSA-01:** Compare covariance-aware anomaly scoring with distance baselines; vary sample size, contamination, and covariance conditioning.  
**GSA-02:** Compare equal-weight and inverse-variance estimates; deliberately violate independence and unbiasedness assumptions.  
**GSA-03:** Compare spatial Gaussian smoothing with basic interpolation baselines; withhold stations and vary observation density.

Methods are established; any contribution must be supported by a novel question, carefully executed experiments, sound comparisons, or independently checked analysis.

## 8. Questions Rehan must be able to answer

1. What is the mathematical difference between a true three-dimensional Gaussian and a 3D plot of a two-dimensional Gaussian?
2. Why must covariance be SPD, and how do you verify that numerically?
3. What does the Gaussian normalization constant mean?
4. How do the three plane frame vectors depend on inclination and azimuth?
5. Why do fixed global and co-moving profiles behave differently under sample-plane translation?
6. What does finite-sample equivalence fail to prove?
7. What happens as the covariance approaches singularity?
8. How does sensor bias undermine inverse-variance fusion?
9. What did you derive, program, test, or verify independently?
10. How was AI used, and what did a human independently check?

## 9. Eight-minute technical presentation

Problem and research question (1 minute); Gaussian mathematics (2); plane and covariance geometry (2); verified numerical examples and negative cases (2); limitations, attribution and next experiments (1).

## 10. Scientific classification

Throughout: **established mathematics**, **historical proposal**, **reported past diagnostic**, **currently reproduced test**, **independently reviewed finding**, and **unresolved question** must remain separate categories.
