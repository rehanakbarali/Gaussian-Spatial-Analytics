"""Two conventional Gaussian-related estimation methods with explicit assumptions."""
import numpy as np


def inverse_variance_fusion(readings, variances):
    """Estimate a common scalar from independent unbiased sensors.

    Variances must be known, strictly positive, and refer to independent
    errors. Returns (fused_mean, fused_variance). The model does *not* correct
    biased or correlated sensors.
    """
    x = np.asarray(readings, dtype=float)
    v = np.asarray(variances, dtype=float)
    if x.ndim != 1 or not x.size or x.shape != v.shape:
        raise ValueError("readings and variances must be same-length nonempty 1D arrays")
    if not np.all(np.isfinite(x)) or not np.all(np.isfinite(v)) or np.any(v <= 0):
        raise ValueError("all inputs must be finite and variances positive")
    weights = 1.0 / v
    total = np.sum(weights)
    return float(np.dot(x, weights) / total), float(1.0 / total)


def gaussian_kernel_estimate(stations, values, query_points, bandwidth):
    """Gaussian-kernel weighted estimate in 2D or 3D spatial coordinates.

    This is an elementary Nadaraya-Watson kernel estimator, not Gaussian
    process regression, kriging, or a measure of predictive uncertainty.
    The bandwidth has the same units as station coordinates.
    """
    p = np.asarray(stations, dtype=float)
    v = np.asarray(values, dtype=float)
    q = np.asarray(query_points, dtype=float)
    if p.ndim != 2 or p.shape[1] not in (2, 3) or p.shape[0] == 0:
        raise ValueError("stations must be a nonempty (N, 2) or (N, 3) array")
    if v.shape != (p.shape[0],) or q.ndim != 2 or q.shape[1] != p.shape[1]:
        raise ValueError("values must have length N; queries must match coordinate dimension")
    if not np.isfinite(bandwidth) or bandwidth <= 0:
        raise ValueError("bandwidth must be strictly positive")
    if not all(np.all(np.isfinite(a)) for a in (p, v, q)):
        raise ValueError("all coordinates and values must be finite")
    square_distances = np.sum((q[:, None, :] - p[None, :, :]) ** 2, axis=2)
    # Row-wise stable exponential weights to prevent underflow far from sensors.
    logw = -square_distances / (2.0 * bandwidth ** 2)
    logw -= logw.max(axis=1, keepdims=True)
    weights = np.exp(logw)
    return (weights @ v) / weights.sum(axis=1)
