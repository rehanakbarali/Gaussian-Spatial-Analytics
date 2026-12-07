# Technical reference

## Implemented mathematical objects

### Trivariate Gaussian random vector
The `Gaussian3D` class represents a three-dimensional Gaussian model with a finite mean vector and a symmetric positive-definite 3 by 3 covariance matrix. The coordinate frame and units are supplied by the caller; the library does not assign physical meaning to axes.

### Mahalanobis distance
For displacement from the mean, the implementation solves a covariance linear system and evaluates the quadratic form. It avoids explicitly forming a matrix inverse.

### Kernel versus density
`gaussian_kernel` returns an unnormalized shape with unit peak. `Gaussian3D.density` divides by the trivariate normalization constant. These outputs have different meanings and must not be interchanged.

### Sampling
`Gaussian3D.sample` uses NumPy's seeded generator. A fixed seed supports repeatability in a given software environment; it is not a claim about a physical randomness source.

### Scalar measurement fusion
`inverse_variance_fusion` assumes independent, unbiased scalar measurements with known, strictly positive variances. Correlation, unknown variances, or bias require a different explicitly stated model.

### Spatial smoothing
`gaussian_kernel_estimate` is a Nadaraya-Watson-style weighted smoother. The bandwidth has the same units as spatial coordinates. The output is an estimate, not a predictive distribution or calibrated uncertainty interval.

## Input contracts
- Means and points must be finite.
- Covariance shape must match the dimension; the 3D class requires exactly three coordinates.
- Covariance must be finite, symmetric and positive definite for the implemented factorization.
- Variances and bandwidth must be finite and strictly positive.
- Station/value/query dimensions must agree.

## Known implementation caveat
`Gaussian3D` is declared as a frozen dataclass, but its NumPy arrays are mutable objects. The current copy-on-construction does not make the arrays read-only. Callers should not mutate `mean` or `covariance`; a future hardening change should make stored arrays immutable and add a regression test.
