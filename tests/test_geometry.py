import unittest
import numpy as np
from gsa.geometry import plane_frame, rodrigues, plane_cell_centers, global_gaussian_plane_sample

class PlaneGeometryTests(unittest.TestCase):
    def test_orthonormal_frame(self):
        for theta in (0., 0.2, 0.7, np.pi/2):
            for phi in (0., 0.9, 2.1):
                u,v,n=plane_frame(theta,phi)
                basis=np.stack([u,v,n],axis=1)
                np.testing.assert_allclose(basis.T@basis,np.eye(3),atol=1e-12)
                self.assertAlmostEqual(float(np.linalg.det(basis)),1.)
    def test_rodrigues_orthogonal(self):
        r=rodrigues([1,2,3],0.72)
        np.testing.assert_allclose(r.T@r,np.eye(3),atol=1e-12)
        self.assertAlmostEqual(float(np.linalg.det(r)),1.)
    def test_grid_shape(self):
        p=plane_cell_centers([0,0,0],0.,0.,3,4,0.2)
        self.assertEqual(p.shape,(3,4,3))
    def test_sample_is_positive_and_finite(self):
        v=global_gaussian_plane_sample([0,0,0],np.diag([1,2,4]),[0,0,0],.4,.6,5,7,.15)
        self.assertEqual(v.shape,(5,7))
        self.assertTrue(np.isfinite(v).all())
        self.assertTrue((v>0).all())
    def test_amplitude(self):
        args=([0,0,0],np.diag([1,2,4]),[0,0,0],.4,.6,5,7,.15)
        a=global_gaussian_plane_sample(*args,amplitude=1.)
        b=global_gaussian_plane_sample(*args,amplitude=.4)
        np.testing.assert_allclose(b,.4*a)
    def test_bad_covariance(self):
        with self.assertRaises(ValueError):
            global_gaussian_plane_sample([0,0,0],np.diag([1,1,-1]),[0,0,0],.4,.6,2,2,.15)
    def test_rotation_isotropy(self):
        args=([0,0,0],np.eye(3),[0,0,0],.4,.6,5,7,.15)
        a=global_gaussian_plane_sample(*args,rotation=0.)
        b=global_gaussian_plane_sample(*args,rotation=1.2)
        np.testing.assert_allclose(a,b,atol=1e-12)

if __name__=='__main__':unittest.main()
