# Research charter

## Primary research scope

Gaussian Spatial Analytics (GSA) investigates the mathematical and computational relationship between a three-dimensional Gaussian model and finite planar geometric observations.

The public implementation currently provides a forward sampling path: define a Gaussian profile and plane geometry, construct finite plane-cell centres, transform the Gaussian profile under the declared candidate mapping, and evaluate the 3D density at those centres. This is an exploratory mathematical model, not a completed inverse reconstruction system.

## Primary research questions

1. **Forward model:** What exact mapping relates a trivariate Gaussian profile, plane orientation, finite sampling grid and observed density values?
2. **Identifiability:** Which parameters can be identified from one or more finite planar observations under explicit assumptions?
3. **Observational equivalence:** Which distinct parameter configurations produce identical or indistinguishable observations?
4. **Numerical reconstruction:** How do noise, plane orientation, sampling density, covariance conditioning and parameter symmetries affect reconstruction error and stability?
5. **Comparative value:** Does a geometry-aware estimation procedure offer measurable benefit over conventional nonlinear least squares or Bayesian estimation under matched conditions? No such benefit is currently established.

## Supporting demonstrations

The existing GSA-01 anomaly-scoring, GSA-02 sensor-fusion and GSA-03 spatial-estimation scripts are retained as supplementary synthetic demonstrations of established Gaussian/statistical methods. They are not evidence that the primary finite-plane reconstruction questions have been solved.

## Evidence standards

- State the exact model, parameter domain, coordinate conventions and assumptions.
- Distinguish a forward model from an inverse solver and from an identifiability theorem.
- Derive claims before implementing them; record counterexamples and unresolved conditions.
- Cite established mathematical literature and distinguish standard methods from original contributions.
- State hypotheses and protocols before selecting favourable results.
- Include fixed random seeds, raw parameters, environment details, evaluation rules and baseline methods.
- Use matched inputs, held-out cases and repeated trials for model comparisons.
- Quantify reconstruction error, valid-solution retention, conditioning, sensitivity and runtime where applicable.
- Report limitations, negative results and failures.
- Attribute student, collaborator and AI contributions accurately.

## Near-term deliverables

- Exact forward-model derivation and notation.
- Coordinate and angle convention documentation.
- Parameter symmetry and observational-equivalence analysis.
- Identifiability questions and counterexamples.
- Reproducible inverse-estimation experiment plan.
- Matched baseline implementation and evaluation, after protocol review.
- Independent mathematical review and student contribution statement.
- Research abstract/poster only after the evidence has been evaluated.

## Scope clarification — 2026-12-12

This charter gives the finite-planar-observation Gaussian-geometric research direction described in the academic and industry outreach materials priority over the three pre-existing synthetic demonstrations. The demonstrations remain in the repository and their historical findings are preserved. This scope clarification does not ratify the proposed global-profile candidate, establish equivalence to private USGF/GGC, validate the reported 5,000-case diagnostic, or change any cryptographic gate.
