"""Three-dimensional Gaussian plane geometry; conventional vector/matrix methods.

This module is an independent implementation of explicit, documented mathematical
conventions. It is not a claim of research novelty or a source-equivalent model.
"""
from dataclasses import dataclass
import numpy as np


def plane_frame(theta: float, phi: float):
    """Orthonormal (e_u, e_v, n) frame under the declared angle convention.

    theta is inclination in [0, pi/2]; phi is azimuth in [0, 2*pi).
    n = e_u cross e_v, so the normal points toward negative z for theta=0.
    """
    if not np.isfinite(theta) or not np.isfinite(phi) or not 0 <= theta <= np.pi/2:
        raise ValueError("theta must be in [0, pi/2], with finite phi")
    u = np.array([-np.sin(phi), np.cos(phi), 0.0])
    v = np.array([np.cos(theta)*np.cos(phi), np.cos(theta)*np.sin(phi), np.sin(theta)])
    normal = np.cross(u, v)
    return u, v, normal


def rodrigues(axis, angle: float):
    """Right-handed active rotation of three-vectors around a unit axis."""
    n = np.asarray(axis, dtype=float)
    if n.shape != (3,) or not np.all(np.isfinite(n)) or not np.isfinite(angle):
        raise ValueError("axis must be a finite 3-vector and angle finite")
    magnitude = np.linalg.norm(n)
    if magnitude <= 0:
        raise ValueError("axis cannot be zero")
    n = n / magnitude
    nx, ny, nz = n
    k = np.array([[0.,-nz,ny],[nz,0.,-nx],[-ny,nx,0.]])
    return np.eye(3)*np.cos(angle) + (1-np.cos(angle))*np.outer(n,n) + np.sin(angle)*k


def plane_cell_centers(anchor, theta, phi, rows: int, columns: int, spacing: float):
    """Return (rows, columns, 3) centers of a finite oriented planar grid."""
    anchor = np.asarray(anchor,dtype=float)
    if anchor.shape != (3,) or not np.all(np.isfinite(anchor)):
        raise ValueError("anchor must be a finite 3-vector")
    if not isinstance(rows,int) or not isinstance(columns,int) or rows<1 or columns<1:
        raise ValueError("grid dimensions must be positive integers")
    if not np.isfinite(spacing) or spacing <= 0:
        raise ValueError("spacing must be finite and positive")
    u,v,_=plane_frame(theta,phi)
    j,i=np.meshgrid(np.arange(rows)+.5,np.arange(columns)+.5,indexing='ij')
    return anchor + (i*spacing)[...,None]*u + (j*spacing)[...,None]*v


def global_gaussian_plane_sample(profile_mean, profile_covariance, anchor,
                                 theta, phi, rows, columns, spacing,
                                 displacement=0., scale=1., rotation=0., amplitude=1.):
    """Sample a transformed global 3D Gaussian density on a finite plane.

    Returns amplitude-scaled 3D *density values* evaluated at plane centers,
    not a normalized 2D probability distribution. Definitions are a candidate
    mathematical model and should not be assumed source-equivalent.
    """
    from .gaussian import Gaussian3D
    if not np.isfinite(displacement) or not np.isfinite(scale) or scale<=0:
        raise ValueError("invalid Gaussian displacement/scale")
    if not np.isfinite(amplitude) or amplitude < 0:
        raise ValueError("amplitude must be finite and nonnegative")
    u,v,n=plane_frame(theta,phi)
    profile_mean=np.asarray(profile_mean,dtype=float)
    covariance=np.asarray(profile_covariance,dtype=float)
    if profile_mean.shape!=(3,) or covariance.shape!=(3,3):
        raise ValueError("invalid profile mean or covariance dimension")
    rotation_matrix=rodrigues(n,rotation)
    m=profile_mean+displacement*n
    cov=(scale*scale)*rotation_matrix@covariance@rotation_matrix.T
    model=Gaussian3D(m,cov)
    points=plane_cell_centers(anchor,theta,phi,rows,columns,spacing)
    return amplitude*model.density(points)
