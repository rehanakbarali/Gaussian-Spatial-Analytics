# Three-dimensional geometry research guide

This guide defines a reproducible way to extend the current three-dimensional Gaussian work. Items below are research tasks unless a result is entered in the findings register with evidence.

## Coordinate and covariance record
For every study, record:
- Coordinate frame name, axis meanings, units and handedness.
- Mean vector and full covariance matrix.
- Covariance eigenvalues and eigenvectors, with numerical tolerance.
- Any coordinate transformation and its direction.
- Sampling domain, grid spacing, boundary convention and precision.

## Rotation study
Specify a rotation matrix, verify orthogonality and determinant, transform the covariance consistently with the declared coordinate convention, and compare invariant quantities before and after transformation. Retain the exact matrix and test fixture.

## Covariance ellipsoid study
Declare the chosen level set and its scale parameter. Explain how eigenvectors determine principal directions and eigenvalues determine squared axis scales. Do not describe a visualization as a probability mass without integrating over a defined region.

## Plane-section study
Specify a plane by a point and a nonzero normal vector, its coordinate frame, and the requested output (section geometry, conditional distribution, or restriction of a density function). These are distinct mathematical questions. Derive the selected operation before coding it.

## Numerical controls
Record floating-point type, library versions, tolerances, condition numbers, and behavior near singular covariance matrices. Keep failed cases and counterexamples.

## Status
No rotation utility, ellipsoid constructor, or plane-section solver is claimed as implemented in the inherited source code. They are clearly scoped follow-on tasks.
