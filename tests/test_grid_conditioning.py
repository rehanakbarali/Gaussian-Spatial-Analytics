import unittest
import numpy as np

from tools.diagnose_grid_conditioning import design_matrix, diagnose


class GridConditioningTests(unittest.TestCase):
    def test_unit_grid_is_full_rank(self):
        rank, singular_values, condition = diagnose(1.0, 1.0)
        self.assertEqual(rank, 6)
        self.assertEqual(len(singular_values), 6)
        self.assertTrue(np.isfinite(condition))
        self.assertGreater(condition, 1.0)

    def test_anisotropic_spacing_changes_conditioning(self):
        _, _, unit_condition = diagnose(1.0, 1.0)
        _, _, stretched_condition = diagnose(10.0, 1.0)
        self.assertGreater(stretched_condition, unit_condition)

    def test_invalid_spacing_rejected(self):
        with self.assertRaises(ValueError):
            design_matrix(0.0, 1.0)


if __name__ == "__main__":
    unittest.main()
