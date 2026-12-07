# Gaussian mathematics: definitions and assumptions

Let \(x,\mu\in\mathbb{R}^{3}\) and let \(\Sigma\in\mathbb{R}^{3\times3}\) be symmetric positive definite.

### Squared Mahalanobis distance

\[
d^2(x,\mu)=(x-\mu)^T\Sigma^{-1}(x-\mu).
\]

### Unnormalized Gaussian kernel

\[
K(x)=\exp(-d^2(x,\mu)/2).
\]

This kernel has maximum one at \(x=\mu\), but is not a probability density in general.

### Normalized trivariate Gaussian probability density

\[
p(x)=\frac{1}{(2\pi)^{3/2}\sqrt{\det\Sigma}}\exp(-d^2(x,\mu)/2).
\]

Integrating \(p\) over all \(\mathbb R^3\) gives one; the unnormalized kernel integrates to \((2\pi)^{3/2}\sqrt{\det\Sigma}\).

### Independent inverse-variance fusion

For independent unbiased scalar readings \(r_i\) with *known*, positive error variance \(v_i\):

\[
\widehat\theta=\frac{\sum_i r_i/v_i}{\sum_i1/v_i},\quad
\mathrm{Var}(\widehat\theta)=\frac1{\sum_i1/v_i}.
\]

A sensor bias or correlated errors invalidates the variance formula unless the model is modified.

### Gaussian-kernel spatial estimator

For observations \((s_i,y_i)\) with spatial coordinates \(s_i\) and bandwidth \(h>0\):

\[
\widehat f(s)=\frac{\sum_i y_i\exp(-\|s-s_i\|^2/(2h^2))}{\sum_i\exp(-\|s-s_i\|^2/(2h^2))}.
\]

This is a kernel smoother (a Nadaraya–Watson estimator), **not** Gaussian process regression or kriging. No calibrated predictive uncertainty is provided.

## Scientific boundaries

All expressions above are textbook methods. No novel Gaussian construction or empirical improvement is claimed. A research claim requires a specified problem, literature comparison, baseline, evaluation, replication, and clearly established human authorship. A numerical plot alone is not a research finding.

## Numerical evaluation

The runnable experiments use synthetic data with chosen random seeds. Results describe those specific experimental assumptions, not universal accuracy or field performance. Use independent repetitions, confidence intervals, and out-of-sample evaluation for a research-grade study.
