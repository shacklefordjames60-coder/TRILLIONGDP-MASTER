"""JShackleford PQE-061–070 | finite-mode semiclassical toy model.
Project originator: James Marcelle Shackelford (JShackleford).
AI-assisted implementation. Not a continuum renormalization or observational claim.
"""
import numpy as np
from scipy.integrate import solve_ivp

K = np.array([.25, .5, 1., 1.5, 2.])
W = np.full(K.shape, .05)
M = len(K)


def run(g, gravity=0., feedback=True, method='DOP853', tol=1e-10):
    # I=exp(g*phi); V=phi^2/2. Cosmic time, a(0)=1.
    I = np.exp(g)
    y0 = np.r_[1., 0., 0., np.sqrt(gravity/6),
               1/(I*np.sqrt(2*K)), -1j*I*np.sqrt(K/2)].astype(complex)
    def parts(y):
        phi,v,lna,H = y[:4].real
        Q,P = y[4:4+M],y[4+M:]
        a = np.exp(lna); I2 = np.exp(2*g*phi)
        E = abs(P)**2/(2*I2); B = K**2*I2*abs(Q)**2/2
        rho = np.sum(W*(E+B-K/2),axis=0)/a**4
        force = 2*g*np.sum(W*(E-B),axis=0)/a**4
        return phi,v,a,H,Q,P,I2,E,B,rho,force
    def rhs(t,y):
        phi,v,a,H,Q,P,I2,E,B,rho,F = parts(y)
        return np.r_[v,-3*H*v-phi+(F if feedback else 0),H,
                     -gravity/2*(v*v+4*rho/3), P/(a*I2),-K**2*I2*Q/a]
    t = np.linspace(0,20,2001)
    sol = solve_ivp(rhs,(0,20),y0,method=method,rtol=tol,atol=tol/100,
                    t_eval=t,max_step=.1)
    assert sol.success, sol.message
    # Evaluate diagnostics at sampled times (no continuum error bound).
    vals = [parts(y) for y in sol.y.T]
    phi,v,a,H,Q,P,I2,E,B,rho,F = map(np.asarray,zip(*vals))
    total = .5*(v*v+phi*phi)+rho
    occ = (E+B)/K-.5
    wr = np.max(abs(2*np.imag(np.conj(Q)*P)+1))
    constraint = np.max(abs(H*H-gravity*total/3))
    # Independently integrate continuity work as a sampled diagnostic.
    from scipy.integrate import cumulative_simpson
    dilution = cumulative_simpson(3*H*v*v+4*H*rho,x=t,initial=0)
    balance = np.max(abs(total-total[0]+dilution))
    assert np.min(occ)>-1e-7
    if feedback: assert wr < 1e-7
    if feedback:
        assert constraint < 1e-8 and balance < 2e-7
    return dict(g=g,gravity=gravity,feedback=feedback,method=method,
                peak_em=float(rho.max()),final_em=float(rho[-1]),
                final_scalar=float(.5*(v[-1]**2+phi[-1]**2)),
                final_a=float(a[-1]),max_wronskian=float(wr),
                max_constraint=float(constraint),max_balance=float(balance),
                final_n=occ[-1].tolist(), peak_em_fraction=float(np.max(rho/total)), wr_pass=bool(wr<1e-7))


def main():
    import json
    results=[]
    for grav in [0.,.15]:
        for g in [0.,.3,.7,1.2]:
            a=run(g,grav); b=run(g,grav,method='RK45',tol=1e-11)
            delta=max(abs(np.array(a['final_n'])-b['final_n']))
            assert delta<1e-7
            if g==0: assert a['peak_em']<1e-8
            a['cross_solver_final_n_max_abs']=float(delta)
            results.append(a)
    for g in [.3,.7,1.2]:
        results.append(run(g,feedback=False,tol=1e-13))
    print(json.dumps(results,indent=2))
    print('PASS: 16 coupled solver runs; 3 prescribed-source controls reported with separate wr_pass flags')

if __name__=='__main__':
    main()
