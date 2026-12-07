# Gaussian Spatial Analytics: Mathematical Representations, Plane Sampling, and Uncertainty

**Working research manuscript, December 2026. Draft / not peer reviewed.**  
**Student research involvement:** Rehan Akbar Ali (exact individual contributions require evidence review).  
**Contributions:** Previously collaborative conceptual work, current AI-assisted documentation and code, and independently demonstrated student contributions must be distinguished before submission.

## Abstract

This research programme studies the geometry and numerical behavior of three-dimensional Gaussian representations. It distinguishes normalised probability densities, unnormalised scalar kernels and independently specified spatial fields, then considers mean/covariance parameterisation, orientation, finite plane sampling and parameter identifiability. Historical notes describe two geometric approaches: a Gaussian profile moving with a sampled plane and a candidate fixed global profile sliced by an oriented finite grid. Algebra shows that a co-moving profile can lose global position and orientation information in its sampled scalar matrix. A fixed global profile avoids this particular cancellation generally, but does not establish unique recovery of its parameters. A standalone Python library now implements standard trivariate Gaussian evaluation, Mahalanobis distance, conventional estimation and a finite-plane sampling convention. The demonstrations and numerical tests do not establish a new Gaussian theorem or empirical advantage. Future study will assess sensitivity to sampling, covariance condition number and measurement uncertainty under explicit baselines.

## 1. Background

The original conceptual research proposed selecting a two-dimensional finite sample from a larger three-dimensional Gaussian-like space. Early notes clarified that a Gaussian field, a probability distribution, and a surface plot are distinct mathematical objects. The source concept initially left field semantics, coordinate frames, finite sampling and boundary conventions unresolved; these unresolved choices must be preserved rather than retroactively described as completed methods.

## 2. The mathematical object

Given a mean `mu ∈ R³` and an SPD covariance `Sigma ∈ R³ˣ³`, the standard Gaussian quadratic form is `q(x)=(x-mu)^T Sigma^-1 (x-mu)`. The unnormalised kernel is `exp(-q/2)`; the normalized three-dimensional density divides by `(2π)^(3/2) sqrt(det(Sigma))`. An amplitude factor rescales height and integral but not the underlying level-set geometry for positive constant amplitude.

## 3. Geometry and finite plane sampling

A finite sheet requires an anchor, oriented basis, row/column counts and grid spacing. One possible basis uses inclination `theta` and azimuth `phi` to define perpendicular vectors `e_u`, `e_v` and normal `n`; the mathematical derivation is preserved in the historical record. A fixed global Gaussian profile compared against a translated/rotated plane yields sampled values that depend on its location and orientation in general. A profile whose center and axes move with the same plane may cancel those dependencies. These are different mathematical models and should never be merged silently.

## 4. Identifiability and uncertainty

A scalar Gaussian value generally does not uniquely identify a spatial location. Equal values can occur along ellipsoidal level surfaces; an isotropic covariance has rotational symmetry. Multiple finite samples can narrow ambiguity but do not demonstrate global uniqueness without a precise observation map and a proof or comprehensive counterexample.

## 5. Current computational implementation

- `gsa/gaussian.py`: SPD validation, normalized trivariate density, Gaussian kernel, Mahalanobis quadratic form and synthetic sampling.
- `gsa/geometry.py`: explicit plane frame, Rodrigues rotation, finite cell centers and candidate fixed-profile section samples.
- `gsa/estimation.py`: inverse-variance fusion and Gaussian kernel smoothing.
- `experiments/`: synthetic baseline-oriented teaching experiments, not peer-reviewed validation.
- `archive/teaching-demos/`: historical five demonstration programs, including non-Gaussian illustrative planar geometry cases.

## 6. Historical mathematical evidence

A past proposed derivation reported a 5,000-case floating-point diagnostic with small rotation orthogonality residuals and positive sampled covariance eigenvalues. Those numbers are recorded as *source-reported*, not independently reproduced by the GSA project. The standalone mathematical tests verify implementation properties, not original conception, novelty, or historical authorship.

## 7. Experimental plan

Future controlled studies should examine (a) how covariance estimation errors affect anomaly scores, (b) the reliability of inverse-variance sensor fusion under correlated or biased noise, and (c) the effect of station density, kernel bandwidth and covariance anisotropy on spatial estimation. Predefine train/test splits and baselines; report uncertainty, negative findings, source data and reproducibility details.

## 8. Limitations

The exact mathematical meaning of the original infinite-field analogy was never settled; some historical material remains mixed with other research domains; source raw verification scripts and full chronological logs have not been independently recovered. A plot or passing unit test does not establish scientific novelty. Rehan's exact independent contributions remain to be verified with dated evidence. Applications remain hypotheses unless tested against suitable baselines.

## 9. Conclusion

GSA provides a disciplined mathematical and computational research workspace. Its next scientific contribution should be a narrow, falsifiable analysis of identifiability, numerical precision or estimation limitations, rigorously separated from standard background mathematics and historical research proposals.
