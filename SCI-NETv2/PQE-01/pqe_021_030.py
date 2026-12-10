"""PQE-021--030: dimensionless toy-model regression, not cosmological evidence."""
import numpy as np
from scipy.integrate import solve_ivp


def scatter(k, L, potential, tol=1e-10):
    def rhs(t, y):
        return [y[1], (potential(t)-k*k)*y[0]]
    u = np.exp(1j*k*L)/np.sqrt(2*k)
    sol = solve_ivp(rhs, (-L, L), [u, -1j*k*u], method='DOP853',
                    rtol=tol, atol=tol/100, max_step=0.25)
    if not sol.success:
        raise RuntimeError(sol.message)
    u, p = sol.y[:, -1]
    alpha = np.sqrt(k/2)*(u+1j*p/k)*np.exp(1j*k*L)
    beta = np.sqrt(k/2)*(u-1j*p/k)*np.exp(-1j*k*L)
    n = abs(beta)**2
    return n, abs(abs(alpha)**2-n-1)


def bounce(t):
    return 1/(1+t*t)**2


def witness(n, coherence, T, thermal):
    # Symmetric Gaussian pair; coherence is retained fraction of anomalous moment.
    N = T*n+(1-T)*thermal
    M = T*coherence*np.sqrt(n*(n+1))
    return M-N, max(0., -np.log(1+2*(N-M)))


def main():
    modes = (0.25, 0.5, 1., 2., 4.)
    zero = [scatter(k, 40, lambda t: 0.) for k in modes]
    assert max(n for n, _ in zero) < 1e-18
    residuals = [e for _, e in zero]
    print('k,n_L40,n_L80,relative_window_shift,log_negativity')
    for k in modes:
        n0, e0 = scatter(k, 40, bounce)
        n1, e1 = scatter(k, 80, bounce)
        n2, e2 = scatter(k, 80, bounce, 1e-12)
        residuals.extend([e0, e1, e2])
        assert abs(n2-n1) < 1e-7*max(1., n2)
        shift = abs(n2-n0)/max(n2, 1e-30)
        w, en = witness(n2, 1., 1., 0.)
        assert w > 0 and np.isclose(en, 2*np.arcsinh(np.sqrt(n2)))
        print(f'{k:g},{n0:.10g},{n2:.10g},{shift:.6g},{en:.8g}')
    assert max(residuals) < 1e-6
    print('max_normalization_residual', max(residuals))
    print('witness_cases: n,coherence,T,thermal,W,E_N')
    for n, c, T, th in [(1,1,1,0),(1,0,1,0),(1,1,.5,.1),(1,1,.5,1),(100,.99,1,0)]:
        w, en = witness(n,c,T,th)
        print(n,c,T,th,w,en)
    assert witness(1,1,1,0)[0] > 0
    assert witness(1,0,1,0)[0] < 0
    assert witness(1,1,.5,.1)[0] > 0
    assert witness(1,1,.5,1)[0] < 0
    assert witness(100,.99,1,0)[0] < 0
    print('PASS: 20 ODE configurations and 5 witness controls')


if __name__ == '__main__':
    main()
