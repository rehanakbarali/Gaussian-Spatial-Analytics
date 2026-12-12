#!/usr/bin/env python3
"""Floating-point SVD diagnostics for a 3x3 planar quadratic design."""
from __future__ import annotations

import argparse
import numpy as np


def design_matrix(hu: float, hv: float) -> np.ndarray:
    if not np.isfinite(hu) or not np.isfinite(hv) or hu <= 0 or hv <= 0:
        raise ValueError("hu and hv must be finite and strictly positive")
    us = (-hu, 0.0, hu)
    vs = (-hv, 0.0, hv)
    return np.asarray(
        [[1.0, u, v, u*u, u*v, v*v] for u in us for v in vs],
        dtype=np.float64,
    )


def diagnose(hu: float, hv: float) -> tuple[int, np.ndarray, float]:
    x = design_matrix(hu, hv)
    singular_values = np.linalg.svd(x, compute_uv=False)
    rank = int(np.linalg.matrix_rank(x))
    condition = float(singular_values[0] / singular_values[-1])
    return rank, singular_values, condition


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--hu", type=float, nargs="*", default=[1, 10, 100, 0.01])
    parser.add_argument("--hv", type=float, nargs="*", default=[1, 1, 1, 0.01])
    args = parser.parse_args()
    if len(args.hu) != len(args.hv):
        parser.error("--hu and --hv must contain the same number of values")

    print(f"NumPy {np.__version__}; float64 SVD; 3x3 centred Cartesian grid")
    print("hu\thv\trank\tcondition_2\tsingular_values_desc")
    for hu, hv in zip(args.hu, args.hv):
        rank, singular_values, condition = diagnose(hu, hv)
        print(
            f"{hu:g}\t{hv:g}\t{rank}\t{condition:.8g}\t"
            + ",".join(f"{s:.8g}" for s in singular_values)
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
