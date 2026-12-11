# Identifiability, symmetries and limitations

## Purpose

The outreach research asks what can be inferred about a trivariate Gaussian profile from finite planar observations. This document defines the questions and evidence still required. It does not claim that the inverse problem has been solved.

## Distinguish three questions

1. **Forward evaluation:** given parameters and a plane, can the model produce observation values?
2. **Identifiability:** do the observations uniquely determine the parameters within a stated parameter domain?
3. **Numerical recoverability:** can a specified algorithm estimate identifiable parameters stably under finite precision and noise?

A working forward sampler answers only the first question.

## Observational equivalence

For a specified forward operator \(F\), observation design \(D\), and parameter vector \(\theta\), define

\[
y=F(\theta;D).
\]

Two parameter vectors are observationally equivalent under design \(D\) if

\[
\theta_1\sim_D\theta_2
\quad\Longleftrightarrow\quad
F(\theta_1;D)=F(\theta_2;D)
\]

(or are within a separately declared tolerance in a noisy/numerical setting).

The equivalence relation depends on the exact forward model, parameter domain, observation geometry, amplitude treatment and noise model. It must be derived rather than assumed.

## Open questions

- Which parameter combinations are identifiable from one finite plane?
- Which additional plane orientations or offsets remove specific ambiguities?
- Can amplitude and covariance scaling be separated under the chosen observation model?
- Which rotational symmetries remain for isotropic or repeated-eigenvalue covariance matrices?
- How do finite grid size, spacing and plane placement affect local sensitivity?
- What happens near ill-conditioned covariance matrices or nearly equivalent parameter configurations?
- Which parameters should be estimated only modulo a symmetry group or equivalence class?

## Jacobian diagnostics

For a differentiable forward map \(F(\theta;D)\), a local sensitivity matrix may be formed as

\[
J(\theta;D)=\frac{\partial F(\theta;D)}{\partial\theta}.
\]

Rank deficiency can indicate local non-identifiability under the selected parameterization and design. Singular values can diagnose local sensitivity and conditioning. They do not by themselves establish global identifiability, uniqueness or a reconstruction guarantee.

The public repository does not currently include a validated Jacobian-based identifiability study.

## Required caution

Do not use the words “unique recovery,” “identifiable,” “sample-efficient,” “stable reconstruction” or “improved candidate-space reduction” as established results without a declared parameter domain, exact forward map, proof or carefully scoped numerical evidence, and comparison protocol.
