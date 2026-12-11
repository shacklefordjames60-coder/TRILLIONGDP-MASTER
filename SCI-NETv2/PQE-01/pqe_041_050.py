"""PQE-041--050: prescribed electromagnetic pulse; no observational claim."""
import numpy as np
from scipy.integrate import solve_ivp, simpson


def spectrum(k, A, L=9., tol=2e-11):
    k = np.atleast_1d(np.asarray(k, dtype=float))
    m = len(k)
    # Rotating Bogoliubov amplitudes; U=I''/I with I=exp(A exp(-x^2/2)).
    def rhs(x, y):
        f = A*np.exp(-x*x/2)
        U = (x*x-1)*f + x*x*f*f
        p = np.exp(2j*k*x)
        a,b = y[:m], y[m:]
        return np.r_[1j*U/(2*k)*(a+b*p), -1j*U/(2*k)*(a/p+b)]
    # For sign convention above, mode u=(a exp(-ikx)+b exp(ikx))/sqrt(2k).
    sol = solve_ivp(rhs,(-L,L),np.r_[np.ones(m),np.zeros(m)].astype(complex),
                    method='DOP853',rtol=tol,atol=tol/100,max_step=.15)
    if not sol.success:
        raise RuntimeError(sol.message)
    a,b = sol.y[:m,-1],sol.y[m:,-1]
    return abs(b)**2, np.max(abs(abs(a)**2-abs(b)**2-1))


def born(k,A):
    return 8*np.pi*A*A*k*k*np.exp(-4*k*k)


def main():
    modes=np.array([.25,.5,1.,2.])
    n0,e0=spectrum(modes,0.)
    assert np.max(n0)==0
    nweak,ew=spectrum(modes,.001)
    assert np.max(abs(nweak/born(modes,.001)-1))<.01
    print('k,n_A0.1,n_A0.5,n_A1,E_N_A1')
    runs=[spectrum(modes,A) for A in [.1,.5,1.]]
    for i,k in enumerate(modes):
        ns=[r[0][i] for r in runs]
        print(','.join(f'{v:.12g}' for v in [k,*ns,2*np.arcsinh(np.sqrt(ns[-1]))]))
    reciprocal,er=spectrum(modes,-1.)
    diff=np.max(abs(reciprocal-runs[-1][0]))
    assert diff<1e-8
    print('max_reciprocal_absolute_difference',diff)
    print('max_weak_Born_relative_difference',np.max(abs(nweak/born(modes,.001)-1)))
    print('A,energy_coarse,energy_fine,relative_grid_difference,energy_over_Born')
    residuals=[e0,ew,er]+[r[1] for r in runs]
    for A in [.001,.1,.5,1.]:
        energies=[]
        for count in [101,201]:
            k=np.linspace(.005,6,count)
            n,e=spectrum(k,A)
            residuals.append(e)
            energies.append(simpson(k**3*n,x=k)/np.pi**2)
        d=abs(energies[0]-energies[1])/energies[1]
        assert d<.002
        print(','.join(f'{v:.12g}' for v in [A,*energies,d,energies[1]/(A*A/(8*np.pi))]))
    assert max(residuals)<1e-7
    print('max_normalization_residual',max(residuals))
    print('PASS: zero coupling, Born limit, reciprocal pulse, quadrature convergence, normalization')

if __name__=='__main__':
    main()
