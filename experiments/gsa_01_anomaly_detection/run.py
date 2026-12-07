"""GSA-01: seeded, synthetic anomaly-score comparison; educational only."""
import numpy as np
from gsa.gaussian import mahalanobis_squared


def precision_recall_at_top_fraction(scores, labels, fraction):
    n = len(scores)
    k = max(1, int(round(n * fraction)))
    predicted = np.zeros(n, dtype=bool)
    predicted[np.argsort(scores)[-k:]] = True
    positive = labels.astype(bool)
    tp = int(np.sum(predicted & positive))
    return tp / k, tp / max(int(np.sum(positive)), 1)


def main():
    rng = np.random.default_rng(20261206)
    cov = np.array([[1.0, .85, .2], [.85, 1.0, .1], [.2, .1, 1.]])
    normal_train = rng.multivariate_normal(np.zeros(3), cov, size=500)
    normal_test = rng.multivariate_normal(np.zeros(3), cov, size=900)
    outliers = rng.multivariate_normal([2.0, -2.0, 0.0], cov, size=100)
    test = np.vstack((normal_test, outliers))
    labels = np.array([False] * len(normal_test) + [True] * len(outliers))
    mean = normal_train.mean(axis=0)
    sample_cov = np.cov(normal_train, rowvar=False)
    std = normal_train.std(axis=0, ddof=1)
    euclidean_standardized = np.sum(((test - mean) / std) ** 2, axis=1)
    mahalanobis = mahalanobis_squared(test, mean, sample_cov)
    print('GSA-01 synthetic example: 500 normal train / 900 normal test / 100 anomalies')
    for name, score in [('Standardized Euclidean', euclidean_standardized), ('Mahalanobis', mahalanobis)]:
        precision, recall = precision_recall_at_top_fraction(score, labels, .10)
        print(f'{name}: top-10%-precision={precision:.3f}, recall={recall:.3f}')
    print('Not evidence of general performance or a novel anomaly detector.')


if __name__ == '__main__':
    main()
