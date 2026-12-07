# GSA-03: Gaussian-kernel spatial estimation

**Question:** How does a Gaussian-kernel spatial smoother compare with simple spatial baselines on a known synthetic field?

The script generates spatially scattered measurements of a smooth 2D synthetic surface and evaluates predictions on withheld locations. It compares nearest-neighbor, inverse-distance weighting, and the GSA Gaussian-kernel estimator using mean absolute error and RMSE.

Run: `python -m experiments.gsa_03_spatial_estimation.run`.

**Status:** Educational 2D synthetic demonstration; this does not validate the model on environmental field data or prove a general method is best. Later work should compare bandwidth choices with training-only validation and evaluate varying station density, noise and 3D fields.
