#!/usr/bin/env python3
"""Exact-rational rank verifier for the six-term planar quadratic design.

Uses only the Python standard library. Coordinates are parsed as Fractions,
so integer and rational fixtures are evaluated without floating-point error.
"""
from __future__ import annotations

from fractions import Fraction
from typing import Iterable, Sequence

Point = tuple[Fraction, Fraction]


def F(value: object) -> Fraction:
    """Convert a string/int/Fraction to an exact Fraction."""
    if isinstance(value, Fraction):
        return value
    return Fraction(str(value))


def design_row(point: Point) -> list[Fraction]:
    u, v = point
    return [Fraction(1), u, v, u * u, u * v, v * v]


def design_matrix(points: Iterable[Sequence[object]]) -> list[list[Fraction]]:
    parsed = [(F(p[0]), F(p[1])) for p in points]
    return [design_row(p) for p in parsed]


def exact_rank(matrix: Sequence[Sequence[Fraction]]) -> int:
    """Return matrix rank using exact Gaussian elimination over Q."""
    if not matrix:
        return 0
    a = [[F(x) for x in row] for row in matrix]
    nrows = len(a)
    ncols = len(a[0])
    if any(len(row) != ncols for row in a):
        raise ValueError("matrix rows must have equal length")

    pivot_row = 0
    for col in range(ncols):
        pivot = next((r for r in range(pivot_row, nrows) if a[r][col] != 0), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        pivot_value = a[pivot_row][col]
        a[pivot_row] = [x / pivot_value for x in a[pivot_row]]

        for r in range(nrows):
            if r == pivot_row:
                continue
            factor = a[r][col]
            if factor:
                a[r] = [
                    a[r][c] - factor * a[pivot_row][c]
                    for c in range(ncols)
                ]
        pivot_row += 1
        if pivot_row == nrows:
            break
    return pivot_row


def cartesian_grid(u_levels: Sequence[object],
                   v_levels: Sequence[object]) -> list[Point]:
    return [(F(u), F(v)) for u in u_levels for v in v_levels]


def fixtures() -> dict[str, tuple[list[Point], int]]:
    return {
        "3x3 centered Cartesian grid": (
            cartesian_grid(["-1", "0", "1"], ["-1", "0", "1"]), 6
        ),
        "2x3 Cartesian grid": (
            cartesian_grid(["-1", "1"], ["-1", "0", "1"]), 5
        ),
        "3x2 Cartesian grid": (
            cartesian_grid(["-1", "0", "1"], ["-1", "1"]), 5
        ),
        "six-point full-rank design": (
            [(F(x), F(y)) for x, y in [
                (0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (0, 2)
            ]], 6
        ),
        "six points on two horizontal lines": (
            [(F(x), F(y)) for x, y in [
                (0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)
            ]], 5
        ),
    }


def main() -> int:
    print("Exact rank of X with columns [1, u, v, u^2, uv, v^2]")
    print("All fixture coordinates are rational; no floating-point rank is used.\n")
    failed = False
    for name, (points, expected) in fixtures().items():
        rank = exact_rank(design_matrix(points))
        ok = rank == expected
        print(f"{name}: n={len(points)}, rank={rank}, expected={expected}, "
              f"{'PASS' if ok else 'FAIL'}")
        failed |= not ok
    print("\nCriterion: six planar coefficients are uniquely determined "
          "iff exact rank(X) = 6.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
