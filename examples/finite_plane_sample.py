"""Offline Gaussian finite-plane section example; illustrative only."""
import numpy as np
import matplotlib.pyplot as plt
from gsa.geometry import global_gaussian_plane_sample

def main():
    sample=global_gaussian_plane_sample(
        profile_mean=[0.3,-0.8,1.2],
        profile_covariance=np.diag([1.,2.,4.]),
        anchor=[0.0,0.0,0.0],theta=.5,phi=.8,
        rows=55,columns=70,spacing=.06,
    )
    fig,ax=plt.subplots()
    im=ax.imshow(sample,origin='lower',aspect='auto')
    fig.colorbar(im,ax=ax,label='3D density evaluated at plane centers')
    ax.set(xlabel='column',ylabel='row',title='Finite plane sampled from global Gaussian')
    plt.show()

if __name__=='__main__':main()
