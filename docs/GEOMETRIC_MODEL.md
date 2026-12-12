# Geometric model and public forward sampler

## 1. Gaussian profile

Let the reference profile be a trivariate Gaussian with mean \(m_0\in\mathbb R^3\) and symmetric positive-definite covariance \(\Sigma_0\in\mathbb R^{3\times3}\).

For a point \(x\in\mathbb R^3\), the squared Mahalanobis form is

\[
q(x;m,\Sigma)=(x-m)^T\Sigma^{-1}(x-m).
\]

The normalized three-dimensional density is

\[
\varphi(x;m,\Sigma)=
\frac{\exp[-q(x;m,\Sigma)/2]}
{(2\pi)^{3/2}\sqrt{\det\Sigma}}.
\]

This is standard Gaussian mathematics. The public `Gaussian3D.density` method implements the normalized density; `gaussian_kernel` returns the unnormalized kernel.

## 2. Plane frame convention

The public function `plane_frame(theta, phi)` uses inclination \(\theta\in[0,\pi/2]\) and finite azimuth \(\phi\). It defines

\[
e_u=(-\sin\phi,\cos\phi,0),
\]
\[
e_v=(\cos\theta\cos\phi,\cos\theta\sin\phi,\sin\theta),
\]
\[
n=e_u\times e_v=(\sin\theta\cos\phi,\sin\theta\sin\phi,-\cos\theta).
\]

The basis \((e_u,e_v,n)\) is right-handed and orthonormal under the implementation's convention. At \(\theta=0\), the normal points toward negative \(z\). Do not silently replace this convention with another spherical-angle convention.

The implementation checks the inclination range and finite angles. It does not impose a canonical interval on \(\phi\); trigonometric periodicity applies.

## 3. Rotation

`rodrigues(axis, angle)` implements a right-handed active rotation around a normalized nonzero axis. In the finite-plane sampler the rotation axis is \(n\), the plane normal. Denote this rotation matrix by \(R_n(\omega)\).

For a unit axis \(n\), Rodrigues' formula is

\[
R_n(\omega)=I\cos\omega+(1-\cos\omega)nn^T+[n]_\times\sin\omega.
\]

## 4. Candidate profile transformation

The current public `global_gaussian_plane_sample` function applies the following candidate mapping:

\[
m=m_0+\delta n,
\]
\[
\Sigma=s^2R_n(\omega)\Sigma_0R_n(\omega)^T,
\]

where \(\delta\) is the normal displacement, \(s>0\) is the scale, \(\omega\) is the rotation angle and \(a\ge0\) is the amplitude multiplier.

These equations describe the public function's code path. They are not asserted to be the recovered original-source model or equivalent to private USGF/GGC.

## 5. Finite plane grid

For a finite grid with `rows` \(r\), `columns` \(c\), spacing \(h>0\), anchor \(b\in\mathbb R^3\), and zero-based row/column indices \(j=0,\ldots,r-1\), \(i=0,\ldots,c-1\), the cell centres are

\[
x_{j,i}=b+(i+\tfrac12)h e_u+(j+\tfrac12)h e_v.
\]

The returned array has shape \((r,c,3)\).

## 6. Public observation values

The function evaluates the normalized three-dimensional density at each centre and multiplies by amplitude:

\[
y_{j,i}=a\,\varphi(x_{j,i};m,\Sigma).
\]

The result is a matrix of 3D density values evaluated at plane points. It is **not** a normalized two-dimensional probability density on the plane, a plane-integrated probability, or an inverse reconstruction.

## 7. Implemented versus unimplemented

Implemented in the public repository:
- Gaussian density and covariance validation;
- plane-frame construction;
- Rodrigues rotation;
- finite grid-cell centres;
- candidate profile transformation and finite-plane density evaluation.

Not implemented or not established by these functions:
- an inverse solver recovering \(m_0,\Sigma_0,\delta,s,\omega,a\) from observations;
- a proof that those parameters are jointly identifiable;
- a characterization of all parameter symmetries or observational equivalences;
- sample-complexity bounds;
- a general reconstruction-accuracy or computational advantage;
- equivalence to any private USGF/GGC specification.

The tests check selected algebraic and software properties. They do not establish identifiability or inverse recovery.
