# Reproducibility instructions

## Environment
Python 3.10 or later is recommended. Install dependencies with:

```bash
python -m pip install -r requirements.txt
```

## Tests

```bash
python -m unittest discover -s tests -v
```

Record the Python, NumPy and operating-system versions, command, exit code and full output.

## Demonstrations

```bash
python -m examples.gaussian_visualization
python -m experiments.gsa_01_anomaly_detection.run
python -m experiments.gsa_02_sensor_fusion.run
python -m experiments.gsa_03_spatial_estimation.run
```

The scripts use seeded synthetic inputs. Save standard output, parameters and generated figures under a dated subdirectory of `results/`. Do not replace a previous result; create a new run record.

## Independent verification
A second implementation or independently calculated expected values should be used for important claims. Running the same implementation twice is a reproducibility check, not an independent correctness check.
