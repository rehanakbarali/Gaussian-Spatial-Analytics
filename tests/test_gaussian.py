import unittest
import numpy as np
from gsa import Gaussian3D, gaussian_kernel, mahalanobis_squared
from gsa import gaussian_kernel_estimate, inverse_variance_fusion


class GaussianMathTests(unittest.TestCase):
    def setUp(self):
        self.g = Gaussian3D(np.zeros(3), np.diag([1., 4., 9.]))

    def test_kernel_at_mean(self):
        self.assertAlmostEqual(float(self.g.kernel(np.zeros(3))), 1.)

    def test_density_at_mean(self):
        expected = 1 / ((2 * np.pi) ** 1.5 * 6.)
        self.assertAlmostEqual(float(self.g.density(np.zeros(3))), expected)

    def test_distance(self):
        self.assertAlmostEqual(float(mahalanobis_squared([1., 2., 3.], [0, 0, 0], np.diag([1, 4, 9]))), 3.)

    def test_kernel_batch(self):
        result = gaussian_kernel(np.array([[0.,0.,0.], [1.,0.,0.]]), [0,0,0], np.eye(3))
        np.testing.assert_allclose(result, [1., np.exp(-0.5)])

    def test_reject_invalid_covariance(self):
        with self.assertRaises(ValueError):
            Gaussian3D(np.zeros(3), np.diag([1., 1., -1.]))

    def test_reject_nonsymmetric_covariance(self):
        with self.assertRaises(ValueError):
            Gaussian3D(np.zeros(3), np.array([[1,2,0],[0,1,0],[0,0,1]]))

    def test_sampling_reproducible(self):
        np.testing.assert_array_equal(self.g.sample(5, seed=123), self.g.sample(5, seed=123))

    def test_inverse_variance(self):
        mean, variance = inverse_variance_fusion([10, 14], [1, 3])
        self.assertAlmostEqual(mean, 11.)
        self.assertAlmostEqual(variance, 0.75)

    def test_invalid_variance(self):
        with self.assertRaises(ValueError):
            inverse_variance_fusion([1,2], [0,1])

    def test_spatial_estimate_at_symmetry(self):
        result = gaussian_kernel_estimate([[0,0],[2,0]], [5,9], [[1,0]], 1.)
        self.assertAlmostEqual(float(result[0]), 7.)

    def test_three_dimensional_interpolation(self):
        result = gaussian_kernel_estimate([[0,0,0],[2,0,0]], [5,9], [[1,0,0]], 1.)
        self.assertAlmostEqual(float(result[0]), 7.)


if __name__ == "__main__":
    unittest.main()
