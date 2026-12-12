# Research limitations and scope

This document records the current evidence boundaries of the public Gaussian Spatial Analytics (GSA) repository.

## Current implementation

The public implementation provides conventional trivariate Gaussian density and Mahalanobis calculations, plane-frame construction under the documented angle convention, Rodrigues rotation, finite plane-cell centres, and a candidate forward sampler that evaluates a transformed 3D Gaussian density at finite plane-cell centres.

These components implement selected mathematical and software operations. They do not constitute an inverse reconstruction system.

## Open scientific questions

The following remain open:
- parameter identifiability from finite planar observations;
- parameter symmetries and observational equivalence;
- reconstruction accuracy and stability;
- sensitivity to noise, sampling density and covariance conditioning;
- matched comparisons with conventional estimation methods; and
- independent reproduction and validation.

A proposed experiment is not evidence that the experiment has been executed. Synthetic demonstrations must not be generalized beyond their stated data-generating assumptions and recorded runs.

## Application boundaries

Potential relevance to spatial analytics, computer vision, sensor data analysis or other applied domains is a research direction only. No application performance, real-world suitability, safety performance or controller benefit is established by the current package.

## Provenance and licensing

AI assistance is disclosed in `PROVENANCE.md`. Individual contributions should not be attributed beyond what source history, records and the contributors themselves support.

No operative project licence is currently declared. Candidate licence texts are not permissions. Rights and contributor authority must be resolved before reuse or redistribution.

## Scope

GSA is a standalone mathematical and scientific-computing project. Its public research scope is Gaussian modelling, geometry, finite observations, numerical analysis and statistical estimation.
