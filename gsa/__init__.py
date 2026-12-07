"""Mathematical utilities for Gaussian Spatial Analytics (GSA)."""
from .gaussian import Gaussian3D, gaussian_kernel, mahalanobis_squared
from .estimation import inverse_variance_fusion, gaussian_kernel_estimate

__all__ = [
    "Gaussian3D", "gaussian_kernel", "mahalanobis_squared",
    "inverse_variance_fusion", "gaussian_kernel_estimate",
]
