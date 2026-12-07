"""GSA-02: Monte Carlo fusion example with known truth; educational only."""
import numpy as np
from gsa.estimation import inverse_variance_fusion


def rmse(estimates, truth):
    return float(np.sqrt(np.mean((estimates - truth) ** 2)))


def main():
    rng = np.random.default_rng(20261206)
    truth = 10.0
    variances = np.array([.25, 1., 4.])
    weight = (1 / variances) / np.sum(1 / variances)
    reference, reference_variance = inverse_variance_fusion([truth] * 3, variances)
    assert np.isclose(reference, truth)
    for label, bias in [('Unbiased independent sensors', np.zeros(3)), ('First sensor biased by +2', [2., 0., 0.])]:
        readings = truth + rng.normal(size=(10000, 3)) * np.sqrt(variances) + np.array(bias)
        unweighted = readings.mean(axis=1)
        weighted = readings @ weight
        print(f'{label}: mean RMSE={rmse(unweighted, truth):.4f}, weighted RMSE={rmse(weighted, truth):.4f}')
    print(f'Nominal fused variance under independent unbiased assumptions: {reference_variance:.5f}')
    print('Illustrative synthetic comparison; not a novel estimation method.')


if __name__ == '__main__':
    main()
