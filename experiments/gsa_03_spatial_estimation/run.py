"""GSA-03: spatial interpolation baselines on synthetic field; educational only."""
import numpy as np
from gsa.estimation import gaussian_kernel_estimate


def true_field(points):
    x, y = points[:, 0], points[:, 1]
    return np.sin(1.5 * x) + .7 * np.cos(1.2 * y) + .15 * x * y


def inverse_distance(stations, values, queries):
    distances = np.linalg.norm(queries[:, None, :] - stations[None, :, :], axis=2)
    weights = 1 / np.maximum(distances, 1e-10) ** 2
    return weights @ values / weights.sum(axis=1)


def main():
    rng = np.random.default_rng(20261206)
    stations = rng.uniform(-2, 2, size=(100, 2))
    values = true_field(stations)
    queries = rng.uniform(-2, 2, size=(300, 2))
    truth = true_field(queries)
    distances = np.linalg.norm(queries[:, None, :] - stations[None, :, :], axis=2)
    predictions = {
        'Nearest neighbor': values[np.argmin(distances, axis=1)],
        'Inverse distance': inverse_distance(stations, values, queries),
        'Gaussian kernel (bandwidth=0.5)': gaussian_kernel_estimate(stations, values, queries, .5),
    }
    print('GSA-03 synthetic smooth field; 100 train stations, 300 held-out query locations')
    for name, pred in predictions.items():
        mae = np.mean(np.abs(pred - truth))
        rmse = np.sqrt(np.mean((pred - truth) ** 2))
        print(f'{name}: MAE={mae:.4f}, RMSE={rmse:.4f}')
    print('Synthetic illustration only. Bandwidth was not selected by independent validation.')


if __name__ == '__main__':
    main()
