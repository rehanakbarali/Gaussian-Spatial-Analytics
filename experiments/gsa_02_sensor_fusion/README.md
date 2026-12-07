# GSA-02: sensor fusion and model assumptions

**Question:** What is the effect of unequal sensor variances and systematic bias on common scalar estimation?

The script generates repeated simulated measurements of a known constant from three independent sensors. It compares equal averaging against known-variance inverse weighting, first under unbiased measurement noise and then after adding bias to one sensor.

Run: `python -m experiments.gsa_02_sensor_fusion.run`.

**Status:** Simple known-variance model; not a general sensor-fusion result. Later work should test correlation, unknown variances, multiple seeds and uncertainty calibration.
