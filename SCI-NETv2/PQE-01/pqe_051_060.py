"""JShackleford PQE-051--060. Project originator: James Marcelle Shackelford.
AI-assisted implementation; established physics retains original attribution.
SIMULATED; no novelty, cosmological detection, or legal inventorship claim.
"""
import numpy as np
from scipy.integrate import solve_ivp
from itertools import combinations


def entropy(rho):
    p = np.linalg.eigvalsh(rho)
    p = p[p > 1e-14]
    return -np.sum(p*np.log(p))


def reduce(rho, keep, N):
    keep = list(keep)
    rest = [i for i in range(N) if i not in keep]
    order = keep+rest+[i+N for i in keep+rest]
    d, e = 2**len(keep), 2**len(rest)
    return np.trace(rho.reshape([2]*2*N).transpose(order).reshape(d,e,d,e),axis1=1,axis2=3)


def ghz(N,q):
    rho = np.zeros((2**N,2**N))
    rho[0,0]=rho[-1,-1]=.5
    rho[0,-1]=rho[-1,0]=q/2
    return rho


def negativity_cut(rho,N):
    pt=rho.reshape(2,2**(N-1),2,2**(N-1)).transpose(2,1,0,3).reshape(rho.shape)
    return np.log(np.sum(abs(np.linalg.eigvalsh(pt))))


def split_pair(n,T):
    a,b,m=n+.5,T*n+.5,np.sqrt(T*n*(n+1))
    V=np.array([[a,0,m,0],[0,a,0,-m],[m,0,b,0],[0,-m,0,b]])
    J=np.kron(np.eye(2),np.array([[0,1],[-1,0]]))
    P=np.diag([1,1,1,-1]); Vpt=P@V@P
    nu=min(abs(np.linalg.eigvals(1j*J@Vpt)))
    expected=(a+b-np.sqrt((a-b)**2+4*m*m))/2
    assert np.isclose(nu,expected,atol=1e-12)
    return max(0.,-np.log(2*nu))


def work_balance(k,A,L=9.):
    # I^2 Q' = P. E=|P|^2/(2 I^2), B=k^2 I^2 |Q|^2/2.
    def parts(t,y):
        f=A*np.exp(-t*t/2); I2=np.exp(2*f); W=-t*f
        Q,P=y[:2]
        E=abs(P)**2/(2*I2); B=k*k*I2*abs(Q)**2/2
        return I2,W,E,B
    def rhs(t,y):
        I2,W,E,B=parts(t,y)
        Q,P=y[:2]
        return [P/I2,-k*k*I2*Q,2*W*(B-E)]
    Q=1/np.sqrt(2*k); I=np.exp(A*np.exp(-L*L/2))
    y0=np.array([Q/I,-1j*k*Q*I,0j])
    sol=solve_ivp(rhs,(-L,L),y0,method='DOP853',rtol=1e-12,atol=1e-14,max_step=.1,dense_output=True)
    assert sol.success
    t=np.linspace(-L,L,2001); y=sol.sol(t)
    _,_,E,B=parts(t,y)
    energy=E+B; work=y[2].real
    res=max(abs(energy-energy[0]-work))
    n=energy[-1]/k-.5
    assert res<1e-9*max(1.,max(energy))
    return n,res,max(energy),energy[-1],work[-1]


def main():
    print('JShackleford PQE-051--060; simulated')
    pair_count=0
    print('N,q,pair_marginal_max_difference,cut_log_negativity')
    for N in [3,4,5,6]:
        classical=ghz(N,0.)
        for q in [0.,.25,.5,.75,1.]:
            rho=ghz(N,q)
            err=0.
            for pair in combinations(range(N),2):
                marg=reduce(rho,pair,N)
                err=max(err,np.max(abs(marg-reduce(classical,pair,N))))
                mi=entropy(reduce(rho,[pair[0]],N))+entropy(reduce(rho,[pair[1]],N))-entropy(marg)
                assert np.isclose(mi,np.log(2))
                pair_count+=1
            en=negativity_cut(rho,N)
            assert err==0 and np.isclose(en,np.log1p(q))
            print(N,q,err,f'{en:.12g}',sep=',')
    print('pair_marginal_comparisons',pair_count)
    print('n,transmission,log_negativity')
    for n in [.1,1.,10.]:
        for T in [0.,.1,.3,.6,1.]:
            print(n,T,f'{split_pair(n,T):.12g}',sep=',')
    print('k,A,occupation,work_balance_max_abs_residual,peak_energy,out_energy,net_work')
    max_res=0.; max_ratio=0.
    for A in [0.,.1,.5,1.]:
        for k in [.25,.5,1.,2.]:
            n,res,peak,end,work=work_balance(k,A)
            max_res=max(max_res,res); max_ratio=max(max_ratio,peak/end)
            if A==0: assert abs(n)<1e-9
            print(','.join(f'{x:.12g}' for x in [k,A,n,res,peak,end,work]))
    print('max_work_balance_residual',max_res)
    print('max_peak_to_final_energy_ratio',max_ratio)
    print('PASS: 20 GHZ configurations, 170 pair comparisons, 15 Gaussian checks, 16 ODE runs')

if __name__=='__main__':
    main()
