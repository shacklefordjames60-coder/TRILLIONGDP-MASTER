"""PQE-031--040: effective radiation bounce, test fields, numerical diagnostics."""
import numpy as np
import scipy
from scipy.integrate import solve_ivp


def background(t):
    q = 1 + t*t
    a = q**0.25
    rho = 1/q
    H = t/(2*q)
    dH = (1-t*t)/(2*q*q)
    drho = -2*t/(q*q)
    U = a*a*(2*H*H+dH)
    return a, rho, H, dH, drho, U


def scatter(k, L, method='DOP853', tol=1e-10, conformal=False):
    # t_b=a_b=1; p is the conformal-time derivative of u.
    def rhs(t,y):
        a, _, _, _, _, U = background(t)
        return np.array([y[1], ((0 if conformal else U)-k*k)*y[0]])/a
    u0 = 1/np.sqrt(2*k)
    sol=solve_ivp(rhs,(-L,L),[u0+0j,-1j*k*u0],method=method,
                  rtol=tol,atol=tol/100,max_step=1.)
    if not sol.success:
        raise RuntimeError(sol.message)
    u,p=sol.y[:,-1]
    A=np.sqrt(k/2)*(u+1j*p/k)
    B=np.sqrt(k/2)*(u-1j*p/k)
    n=abs(B)**2
    return n, abs(abs(A)**2-n-1)


def main():
    print('numpy',np.__version__,'scipy',scipy.__version__)
    t=np.linspace(-20,20,4001)
    a,r,H,dH,dr,U=background(t)
    # normalized 8*pi*G*rho_c/3 = 1/4
    residuals=[np.max(abs(H*H-r*(1-r)/4)),
               np.max(abs(dH+r*(1-2*r)/2)),
               np.max(abs(dr+4*H*r)),
               np.max(abs(U-0.5/(1+t*t)**1.5))]
    assert max(residuals)<1e-14
    print('background residuals (Friedmann, Raychaudhuri, continuity, potential)',residuals)
    modes=[0.25,0.5,1.,2.,4.]
    errors=[]
    shifts=[]
    wr=[]
    print('k,n_L100,n_L400_DOP853,n_L400_RK45,solver_relative_diff,window_relative_diff,log_negativity,Maxwell_n')
    for k in modes:
        n0,e0=scatter(k,100)
        n1,e1=scatter(k,400,tol=1e-12)
        n2,e2=scatter(k,400,method='RK45',tol=1e-11)
        n3,e3=scatter(k,400,conformal=True,tol=1e-12)
        err=abs(n1-n2)/max(n1,1e-30)
        shift=abs(n1-n0)/max(n1,1e-30)
        errors.append(err); shifts.append(shift); wr.extend([e0,e1,e2,e3])
        assert n3<1e-18
        assert abs(n1-n2)<1e-7*max(n1,1e-8)
        print(','.join(f'{x:.12g}' for x in [k,n0,n1,n2,err,shift,2*np.arcsinh(np.sqrt(n1)),n3]))
    assert max(wr)<1e-7
    print('max_solver_relative_diff',max(errors))
    print('max_window_relative_diff',max(shifts))
    print('max_normalization_residual',max(wr))
    print('PASS: four background residual checks, 20 ODE cases, 5 solver comparisons and 5 conformal controls')

if __name__=='__main__':
    main()
