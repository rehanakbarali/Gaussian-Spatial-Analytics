import unittest
from fractions import Fraction

from tools.verify_finite_grid_rank import (
    cartesian_grid,
    design_matrix,
    exact_rank,
    fixtures,
)


class FiniteGridRankTests(unittest.TestCase):
    def test_declared_fixtures_match_exact_expected_ranks(self):
        for name, (points, expected_rank) in fixtures().items():
            with self.subTest(name=name):
                self.assertEqual(exact_rank(design_matrix(points)), expected_rank)

    def test_three_by_three_cartesian_grid_has_full_rank(self):
        points = cartesian_grid(["-1", "0", "1"], ["-1", "0", "1"])
        self.assertEqual(exact_rank(design_matrix(points)), 6)

    def test_two_u_levels_are_rank_deficient(self):
        points = cartesian_grid(["-1", "1"], ["-1", "0", "1"])
        self.assertLess(exact_rank(design_matrix(points)), 6)

    def test_two_v_levels_are_rank_deficient(self):
        points = cartesian_grid(["-1", "0", "1"], ["-1", "1"])
        self.assertLess(exact_rank(design_matrix(points)), 6)

    def test_rational_coordinates_remain_exact(self):
        points = [
            (Fraction(0), Fraction(0)),
            (Fraction(1, 2), Fraction(0)),
            (Fraction(1), Fraction(0)),
            (Fraction(0), Fraction(1, 2)),
            (Fraction(1, 2), Fraction(1, 2)),
            (Fraction(0), Fraction(1)),
            (Fraction(1), Fraction(1)),
        ]
        self.assertEqual(exact_rank(design_matrix(points)), 6)


if __name__ == "__main__":
    unittest.main()
