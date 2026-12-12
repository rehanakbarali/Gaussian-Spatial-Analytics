"""Explicit three-dimensional Gaussian mathematics.

This module implements conventional, established formulas. It is not a new
probability model and does not implement the source repository's USGF/GGC.
"""
from dataclasses import dataclass
import numpy as np


def _validate_covariance(covariance: np.ndarray, dimensions: int) -> np.ndarray:
    matrix = np.asarray(covariance, dtype=float)
    if matrix.shape != (dimensions, dimensions):
        raise ValueError(f"covariance must have shape ({dimensions}, {dimensions})")
    if not np.all(np.isfinite(matrix)) or not np.allclose(
        matrix, matrix.T, rtol=0.0, atol=1e-12
    ):
        raise ValueError("covariance must be finite and symmetric")
    try:
        np.linalg.cholesky(matrix)
    except np.linalg.LinAlgError as exc:
        raise ValueError("covariance must be positive definite") from exc
    return matrix


def mahalanobis_squared(points, mean, covariance):
    """Squared Mahalanobis distances for points with shape (..., D)."""
    center = np.asarray(mean, dtype=float)
    if center.ndim != 1 or not np.all(np.isfinite(center)):
        raise ValueError("mean must be a finite 1D vector")
    cov = _validate_covariance(covariance, center.size)
    data = np.asarray(points, dtype=float)
    if data.shape[-1:] != center.shape or not np.all(np.isfinite(data)):
        raise ValueError("points must be finite and have the mean's dimension")
    delta = data - center
    solved = np.linalg.solve(cov, delta.reshape(-1, center.size).T).T.reshape(delta.shape)
    return np.sum(delta * solved, axis=-1)


def gaussian_kernel(points, mean, covariance):
    """Unnormalized Gaussian kernel, with unit maximum at the mean.

    Unlike a probability density, this omits the normalization constant.
    """
    return np.exp(-0.5 * mahalanobis_squared(points, mean, covariance))


@dataclass(frozen=True)
class Gaussian3D:
    """A *normalized* trivariate Gaussian distribution."""
    mean: np.ndarray
    covariance: np.ndarray

    def __post_init__(self):
        center = np.asarray(self.mean, dtype=float)
        if center.shape != (3,) or not np.all(np.isfinite(center)):
            raise ValueError("mean must be a finite vector of exactly three coordinates")
        cov = _validate_covariance(self.covariance, 3)
        object.__setattr__(self, "mean", center.copy())
        object.__setattr__(self, "covariance", cov.copy())

    def kernel(self, points):
        return gaussian_kernel(points, self.mean, self.covariance)

    def density(self, points):
        """Normalized probability density with integral equal to 1."""
        normalization = (2 * np.pi) ** 1.5 * np.sqrt(np.linalg.det(self.covariance))
        return self.kernel(points) / normalization

    def sample(self, size: int, seed: int = 0):
        if not isinstance(size, (int, np.integer)) or size < 0:
            raise ValueError("size must be a nonnegative integer")
        return np.random.default_rng(seed).multivariate_normal(
            self.mean, self.covariance, size=size
        )
