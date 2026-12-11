"""Regression witnesses for GSA-DOC-01 and GSA-DOC-02 only."""
import unittest

import numpy as np

from gsa.geometry import plane_frame, global_gaussian_plane_sample


class MathematicalErrataTests(unittest.TestCase):
    def test_normal_closed_form_and_orthogonality(self):
        # Exercise the current public inclination domain, not the pending D-02 change.
        for theta in (0.0, 0.7, np.pi / 2):
            for phi in (0.0, 0.2, np.pi / 4, np.pi / 2, 3 * np.pi / 4, 2 * np.pi):
                with self.subTest(theta=theta, phi=phi):
                    u, v, n = plane_frame(theta, phi)
                    expected = np.array([
                        np.sin(theta) * np.cos(phi),
                        np.sin(theta) * np.sin(phi),
                        -np.cos(theta),
                    ])
                    np.testing.assert_allclose(n, expected, rtol=0, atol=1e-14)
                    np.testing.assert_allclose([u @ n, v @ n], [0, 0], rtol=0, atol=1e-14)
                    np.testing.assert_allclose(n @ n, 1, rtol=0, atol=1e-14)
                    frame = np.column_stack((u, v, n))
                    np.testing.assert_allclose(frame.T @ frame, np.eye(3), rtol=0, atol=1e-14)
                    np.testing.assert_allclose(np.linalg.det(frame), 1, rtol=0, atol=1e-14)

    def test_normal_boundary_orientation(self):
        # These independent axis checks distinguish the correct normal from the
        # swapped components in the erroneous documentation.
        for theta, phi, expected in (
            (0.0, 0.9, [0, 0, -1]),
            (np.pi / 2, 0.0, [1, 0, 0]),
            (np.pi / 2, np.pi / 2, [0, 1, 0]),
            (np.pi / 2, 3 * np.pi / 4, [-1 / np.sqrt(2), 1 / np.sqrt(2), 0]),
        ):
            with self.subTest(theta=theta, phi=phi):
                _, _, n = plane_frame(theta, phi)
                np.testing.assert_allclose(n, expected, rtol=0, atol=1e-14)

    def test_positive_tolerance_is_not_transitive(self):
        # Exact dyadic values give a purely mathematical counterexample.
        epsilon = 1.0
        x, y, z = 0.0, 0.75, 1.5
        self.assertLessEqual(abs(x - y), epsilon)
        self.assertLessEqual(abs(y - z), epsilon)
        self.assertGreater(abs(x - z), epsilon)

    def test_forward_observation_compatibility_is_not_transitive(self):
        # Diagnostic tolerance only; no project-wide tolerance policy is set.
        args = ([0, 0, 0], np.eye(3), [0, 0, 0], np.pi / 2, 0.0, 1, 1, 1.0)
        def observe(amplitude):
            return float(global_gaussian_plane_sample(*args, amplitude=amplitude)[0, 0])
        epsilon = observe(1.0)
        self.assertGreater(epsilon, 0.0)
        x, y, z = (observe(a) for a in (1.0, 1.75, 2.5))
        self.assertLessEqual(abs(x - y), epsilon)
        self.assertLessEqual(abs(y - z), epsilon)
        self.assertGreater(abs(x - z), epsilon)


if __name__ == "__main__":
    unittest.main()
