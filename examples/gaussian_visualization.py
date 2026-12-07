"""Reproducible illustration of a trivariate Gaussian's z=0 slice.

Run: python examples/gaussian_visualization.py
"""
import numpy as np
import matplotlib.pyplot as plt
from gsa import Gaussian3D


def main():
    model = Gaussian3D(
        mean=np.array([0., 0., 0.]),
        covariance=np.array([[1.5, .7, 0], [.7, 1.0, 0], [0, 0, .5]]),
    )
    x = np.linspace(-3, 3, 121)
    xx, yy = np.meshgrid(x, x)
    xyz = np.stack((xx, yy, np.zeros_like(xx)), axis=-1)
    zz = model.density(xyz)
    plt.figure(figsize=(7, 5))
    plt.contourf(xx, yy, zz, levels=20)
    plt.colorbar(label="Normalized 3D Gaussian density at z=0")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("GSA: trivariate Gaussian — z=0 slice")
    plt.axis("equal")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
