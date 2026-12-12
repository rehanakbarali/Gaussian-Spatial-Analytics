# Finite-planar-observation findings: GSA-ID-03 and GSA-ID-04

**Status:** mathematical research note for independent review  
**Public GSA base reviewed:** `9e6015ffa3e702b9306ae0db73b1e47dee0b00d0`  
**Integration baseline checked (2026-12-12):** `147ea21e4db07d7f4012dcb0d829f18999b387ef`; the intervening changes affect covariance validation and research/integrity records only. No forward-model equations changed. This is a review candidate, not an accepted source correction.  
**Scope:** the public finite-plane Gaussian model only  
**Not in scope:** private cryptography, key generation, entropy, or security claims

## 1. Plain-language problem

The public GSA forward model evaluates a transformed, normalized three-dimensional Gaussian density at finitely many points on a plane.

Two distinct questions must be separated:

1. Can the finite planar samples determine the six coefficients of the quadratic polynomial obtained by taking the logarithm of the positive planar density samples?
2. Do those six planar coefficients uniquely determine the complete three-dimensional Gaussian parameters?

The first is a finite-dimensional linear-algebra question. The second is a separate inverse/identifiability question. A positive answer to the first does not imply a positive answer to the second.

## 2. Source model and notation

The public model uses a three-dimensional Gaussian density with mean \(m\in\mathbb R^3\), symmetric positive-definite covariance \(\Sigma\in\mathbb R^{3\times3}\), and precision \(P=\Sigma^{-1}\). Let \(E=[e_u\ e_v]\in\mathbb R^{3\times2}\) contain the declared orthonormal plane basis vectors. Let \(b\in\mathbb R^3\) be a plane anchor, and let \(t=(u,v)^T\in\mathbb R^2\) be plane coordinates, so \(x=b+Et\).

The observed value is
\[
y(t)=a\,\varphi(b+Et;m,\Sigma),
\]
where \(a>0\) is required for the logarithm used below. The Gaussian density is strictly positive for finite \(x,m\) and positive-definite \(\Sigma\).

Define
\[
z=b-m,\qquad A=E^TPE,\qquad g=E^TPz,\qquad c=z^TPz.
\]
Here \(A\) is a symmetric \(2\times2\) matrix, \(g\in\mathbb R^2\), and \(c\in\mathbb R\).

Expanding the quadratic form gives
\[
(b+Et-m)^TP(b+Et-m)
=t^TAt+2g^Tt+c.
\]

Taking the logarithm of the normalized density yields
\[
\log y(t)=\beta-g^Tt-\tfrac12t^TAt,
\]
where
\[
\beta=\log a-\tfrac32\log(2\pi)-\tfrac12\log\det\Sigma-\tfrac12c.
\]

Thus the planar log-observation is a polynomial in the six-dimensional basis
\[
1,\quad u,\quad v,\quad u^2,\quad uv,\quad v^2.
\]

The six coefficient vector is
\[
\gamma=
\begin{bmatrix}
\beta & -g_1 & -g_2 & -A_{11}/2 & -A_{12} & -A_{22}/2
\end{bmatrix}^T.
\]

This is a representation of the planar log-profile. It is not, by itself, a parameterization of all 3D Gaussian degrees of freedom.

## 3. GSA-ID-04 — exact finite-grid rank criterion

For \(N\) plane samples at coordinates \((u_i,v_i)\), define the design matrix \(X\in\mathbb R^{N\times6}\) by
\[
X_i=[1,\ u_i,\ v_i,\ u_i^2,\ u_iv_i,\ v_i^2].
\]
Let \(\ell_i=\log y(u_i,v_i)\). Then the exact noiseless coefficient equations are
\[
X\gamma=\ell.
\]

### Theorem (finite planar coefficient identifiability)

For a fixed set of sample coordinates and the six-coefficient model above, the six planar polynomial coefficients are uniquely determined by exact observations if and only if
\[
\operatorname{rank}(X)=6.
\]

**Reason:** If rank is six, the linear map from \(\gamma\in\mathbb R^6\) to \(X\gamma\) is injective, so at most one coefficient vector fits. Conversely, if rank is below six, a nonzero vector \(h\) exists with \(Xh=0\); whenever \(\gamma\) is a solution, \(\gamma+\lambda h\) is also a solution for every scalar \(\lambda\), so the coefficients are not unique.

At least six observations are necessary, but six observations alone are not sufficient.

**Domain qualification (integration review):** The rank equivalence above concerns exact data consistent with the six-coefficient model and uniqueness in the unrestricted coefficient space. For an admissible unrestricted Gaussian log-profile with positive amplitude, the quadratic block is negative definite; strict definiteness is an open condition. Sufficiently small nonzero nullspace perturbations retain that condition. With the effective mean unrestricted and positive amplitude free, every such planar polynomial is realizable by a 3D Gaussian (choose a block-diagonal precision in the plane frame, a mean on the plane that gives the required linear term, and a positive amplitude that matches the intercept). Thus rank deficiency also gives nonuniqueness within that unrestricted admissible profile family. Extra prior constraints or fixed parameters can change the identifiability question and require their own argument. The theorem does not assert that arbitrary noisy observations are consistent with the model.

### Geometric interpretation

Rank is below six exactly when there is a nonzero polynomial
\[
p(u,v)=c_0+c_1u+c_2v+c_3u^2+c_4uv+c_5v^2
\]
that vanishes at every sampled point. Equivalently, all sample points lie on the zero set of some nonzero (possibly degenerate) quadratic polynomial. Therefore, simply counting points is not an adequate design criterion.

### Rectangular Cartesian grid result

Suppose the sample design is a Cartesian product \(U\times V\), where \(U\) contains at least three distinct \(u\)-coordinates and \(V\) contains at least three distinct \(v\)-coordinates. Then \(X\) has rank six.

**Proof:** Suppose a polynomial \(p(u,v)\) of total degree at most two vanishes at every point of \(U\times V\). Fix any \(v\in V\). As a polynomial in \(u\), \(p(u,v)\) has degree at most two and vanishes at three distinct values in \(U\); it must therefore be the zero polynomial in \(u\). Each coefficient of powers of \(u\) is itself a polynomial in \(v\) of degree at most two. Since each such coefficient vanishes at the three distinct values in \(V\), each coefficient is identically zero. Hence \(p\) is the zero polynomial, so the columns of \(X\) are linearly independent.

This proves that a Cartesian grid with at least three distinct levels in each in-plane coordinate is sufficient for exact six-coefficient identifiability.

### Degenerate Cartesian grids

If a Cartesian grid has only two distinct \(u\)-levels, the nonzero polynomial
\[
p(u,v)=(u-u_1)(u-u_2)
\]
vanishes at every grid point. Therefore rank is below six. The same argument applies if there are only two distinct \(v\)-levels.

A 2-by-3 or 3-by-2 Cartesian grid has six observations but rank only five, not six. This is a concrete demonstration that the sample count alone is insufficient.

### Generic non-Cartesian designs

A Cartesian grid is not required. Any finite point design with at least six observations and rank-six design matrix is sufficient. For exactly six points, this is equivalent to the determinant of the resulting 6-by-6 design matrix being nonzero.

## 4. Exact-rational fixtures

The accompanying verifier uses `fractions.Fraction` and exact Gaussian elimination.

Expected fixture results:

| Design | Number of points | Exact rank | Six coefficients unique? |
|---|---:|---:|---|
| Cartesian levels \(u,v\in\{-1,0,1\}\) | 9 | 6 | Yes |
| Cartesian levels \(u\in\{-1,1\}, v\in\{-1,0,1\}\) | 6 | 5 | No |
| Cartesian levels \(u\in\{-1,0,1\}, v\in\{-1,1\}\) | 6 | 5 | No |
| Six-point non-Cartesian fixture \((0,0),(1,0),(2,0),(0,1),(1,1),(0,2)\) | 6 | 6 | Yes |
| Six points on two horizontal lines \(v=0,1\) | 6 | 5 | No |

These are exact finite fixtures, not a probabilistic study and not a general numerical-conditioning result.

## 5. Conditioning is distinct from rank

Full rank establishes uniqueness in exact arithmetic. It does not establish stable recovery in finite precision or under noisy observations.

A full-rank matrix may have a very small minimum singular value. In that case, small observation perturbations can produce large coefficient changes. A future numerical study should report:
- singular values of a declared, scaled design matrix;
- a stated condition-number convention;
- coordinate units and coordinate centring/scaling;
- noise model and observation perturbation level;
- coefficient error and observation residual separately.

An invertible affine re-scaling/translation of the plane coordinates preserves the polynomial model space and exact rank, but changes the numerical conditioning of the raw basis matrix. Therefore conditioning comparisons must state the coordinate scaling convention. No universal threshold for acceptable conditioning is adopted in this note.

The logarithm also changes the noise model. Additive noise on \(y\) is not additive homoscedastic noise on \(\log y\), and observations near zero can be especially problematic. The exact rank theorem is a noiseless algebraic statement; it does not prescribe a statistical estimator.

## 6. GSA-ID-03 — full 3D covariance is not determined by one plane

A separate ambiguity persists even if the planar log-quadratic coefficients are known perfectly.

Consider the plane \(z=0\), mean \(m=0\), and the two precision matrices
\[
P_1=\begin{bmatrix}1&0&0\\0&1&0\\0&0&1\end{bmatrix},\qquad
P_2=\begin{bmatrix}1&0&1\\0&1&0\\1&0&2\end{bmatrix}.
\]
Both are symmetric positive definite. The leading principal minors of \(P_2\) are \(1,1,1\), and \(\det P_1=\det P_2=1\).

Their covariance matrices are
\[
\Sigma_1=P_1^{-1}=
\begin{bmatrix}1&0&0\\0&1&0\\0&0&1\end{bmatrix},
\qquad
\Sigma_2=P_2^{-1}=
\begin{bmatrix}2&0&-1\\0&1&0\\-1&0&1\end{bmatrix}.
\]
They are distinct and both positive definite.

For every point \(x=(u,v,0)^T\) on the plane,
\[
x^TP_1x=u^2+v^2=x^TP_2x.
\]
The determinants of the covariance matrices are both one, so the normalized Gaussian density prefactors are also equal. Consequently the two normalized 3D Gaussian densities agree at every point on the entire plane \(z=0\), for the same positive amplitude.

They are not the same 3D profile: at \(x=(0,0,1)^T\), the two squared Mahalanobis values are respectively 1 and 2.

**Finding:** one complete plane section does not uniquely determine an unrestricted full 3D covariance matrix, even when the mean is fixed, the amplitude is positive and the planar density is known continuously and exactly. This is stronger than a finite-grid counterexample.

### General family

For any symmetric positive-definite \(2\times2\) matrix \(A\), any \(v\in\mathbb R^2\), and any \(S>0\), define
\[
P(v,S)=
\begin{bmatrix}
A&v\\
v^T&S+v^TA^{-1}v
\end{bmatrix}.
\]
The Schur complement of \(A\) is \(S>0\), so \(P(v,S)\) is positive definite. Its determinant is \(\det(A)S\), independent of \(v\). On \(z=0\), the quadratic form is \(t^TAt\), also independent of \(v\). Thus varying \(v\) produces distinct valid 3D precision matrices with identical normalized planar densities.

This establishes a continuum of full-covariance alternatives for the stated single-plane setup.

## 7. What the findings do and do not establish

### Established under stated assumptions

- GSA-ID-04: exact finite planar observations uniquely determine the six planar polynomial coefficients if and only if the design matrix has rank six.
- A Cartesian product grid with at least three distinct coordinate levels along each in-plane axis is sufficient for rank six.
- Six observations can still be rank deficient.
- GSA-ID-03: one plane does not uniquely determine an unrestricted full 3D covariance matrix under the counterexample's assumptions.

### Not established

- Recovery of \(m,\Sigma,a\) or the public transformation parameters from the six planar coefficients.
- Identifiability from multiple planes.
- Any multi-plane theorem, because the public charter does not settle which parameters are shared across planes.
- A stable or statistically optimal estimator.
- Reconstruction accuracy, sample complexity or performance advantage.
- Application validation, including ADAS or safety-critical suitability.

## 8. Evidence labels and review status

| Item | Status |
|---|---|
| Six-coefficient log-quadratic expansion | DERIVED from the public forward model |
| Rank-six necessary-and-sufficient criterion | PROVED under the stated exact linear model |
| 3-by-3 Cartesian grid sufficiency | PROVED under distinct coordinate levels |
| Two-level Cartesian grid rank deficiency | PROVED by a nonzero vanishing quadratic |
| GSA-ID-03 covariance ambiguity | PROVED by explicit positive-definite counterexample and general family |
| Exact-rational verifier fixtures | REPRODUCIBLE TOOL PROVIDED; execution status must be recorded by the reviewer |
| Numerical conditioning study | NOT ESTABLISHED |
| Multi-plane identifiability | BLOCKED pending authoritative parameter-sharing definition |
| Inverse reconstruction | NOT IMPLEMENTED / NOT ESTABLISHED |

## 9. Reproduction

From the package root:
```bash
python -m unittest discover -s tests -v
python tools/verify_finite_grid_rank.py
```
The verifier uses only the Python standard library and exact rational arithmetic for its rank calculations. The tests validate the fixtures and rank criterion implementation; they do not test Rehan's GSA source code or establish full 3D identifiability.


## 5A. Numerical conditioning illustration (EMPIRICAL DIAGNOSTIC)

The exact rank theorem does not guarantee stable coefficient estimation. To illustrate the distinction, the package also includes `tools/diagnose_grid_conditioning.py`, which computes singular values and the 2-norm condition number for a 3-by-3 Cartesian grid using NumPy's floating-point SVD.

For the centred levels `{-h_u, 0, h_u}` and `{-h_v, 0, h_v}`, the following diagnostic was run in the preparation environment with NumPy 2.3.5:

| \(h_u\) | \(h_v\) | Floating-point rank | 2-norm condition number |
|---:|---:|---:|---:|
| 1 | 1 | 6 | 4.24264 |
| 10 | 1 | 6 | 227.47282 |
| 1 | 10 | 6 | 227.47282 |
| 100 | 1 | 6 | 22,745.54720 |
| 1 | 100 | 6 | 22,745.54720 |
| 0.01 | 0.01 | 6 | 21,213.20362 |
| 100 | 100 | 6 | 23,570.22621 |

These results are empirical diagnostics for the listed coordinate scales, not universal bounds. All listed matrices remain full rank in floating-point arithmetic, but their condition numbers differ substantially. The coordinate units and scale therefore matter to numerical coefficient recovery.

An affine coordinate normalization to order-one centred coordinates preserves the exact polynomial model space and exact rank, while changing the numerical basis matrix and its condition number. Any implementation that normalizes coordinates must retain the invertible coordinate transformation needed to interpret coefficients in the original coordinate system. This is a numerical recommendation for investigation, not a change to the public model convention.

Reproduce the complete seven-configuration table (the unchanged script defaults produce only four configurations):
```bash
python tools/diagnose_grid_conditioning.py \
  --hu 1 10 1 100 1 0.01 100 \
  --hv 1 1 10 1 100 0.01 100
```
