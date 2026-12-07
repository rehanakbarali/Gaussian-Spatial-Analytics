# GSA-01: covariance and anomaly detection

**Hypothesis for future testing:** The relative ranking of anomalies changes as feature correlation changes, and covariance estimation accuracy may strongly affect those rankings.

The runnable example generates 3D observations from a known normal distribution and a separate anomalous distribution, then compares simple standardized Euclidean and Mahalanobis scores. Both methods use the same normal training set. It reports top-fraction precision and recall on an independent synthetic evaluation set.

Run: `python -m experiments.gsa_01_anomaly_detection.run`.

**Status:** One controlled example, not a systematic research study. Correlation, sample size, anomaly type, thresholds and repeated seeds must be varied before drawing general conclusions.
