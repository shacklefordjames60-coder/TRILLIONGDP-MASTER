"""JShackleford PQE-071–100. Project originator James Marcelle Shackelford.
AI-assisted research; simulated, not cosmologically certified."""
import numpy as np
import mpmath as mp
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
from scipy.special import gammainc,gammaincc,factorial
import json

def repair(steps):
    with mp.workdps(45):
        ks=list(map(mp.mpf,['.25','.5','1','1.5','2'])); h=mp.mpf(20)/steps; g=mp.mpf('1.2'); t=mp.mpf(0)
        q=[mp.mpc(mp.exp(-g)/mp.sqrt(2*k)) for k in ks]; p=[-1j*mp.exp(g)*mp.sqrt(k/2) for k in ks]
        z=1/(2-mp.root(2,3)); stages=[z,1-2*z,z]; err=mp.mpf(0)
        for _ in range(steps):
            for c in stages:
                dt=c*h; I2=mp.exp(2*g*mp.cos(t+dt/2))
                for i,k in enumerate(ks):
                    co=mp.cos(k*dt); si=mp.sin(k*dt)
                    q[i],p[i]=co*q[i]+si*p[i]/(k*I2),-k*I2*si*q[i]+co*p[i]
                t+=dt
            err=max(err,max(abs(2*mp.im(mp.conj(x)*y)+1) for x,y in zip(q,p)))
        I2=mp.exp(2*g*mp.cos(t)); n=[(abs(y)**2/I2+k*k*I2*abs(x)**2)/(2*k)-mp.mpf('.5') for k,x,y in zip(ks,q,p)]
        assert err<mp.mpf('1e-7')
        return dict(steps=steps,n=list(map(float,n)),wr=float(err),energy=float(sum(mp.mpf('.05')*k*v for k,v in zip(ks,n))))

def uv():
    A=.5; x=1.; k=np.array([10.,20.,40.,80.,160.]); m=len(k)
    def rhs(t,y):
        f=A*np.exp(-t*t/2); U=(t*t-1)*f+t*t*f*f; ph=np.exp(2j*k*t); a,b=y[:m],y[m:]
        return np.r_[1j*U/(2*k)*(a+b*ph),-1j*U/(2*k)*(a/ph+b)]
    sol=solve_ivp(rhs,(-9,x),np.r_[np.ones(m),np.zeros(m)].astype(complex),rtol=1e-11,atol=1e-13,method='DOP853',max_step=.02); assert sol.success
    al,be=sol.y[:m,-1],sol.y[m:,-1]; W=-x*A*np.exp(-x*x/2)
    u=(al*np.exp(-1j*k*x)+be*np.exp(1j*k*x))/np.sqrt(2*k)
    p=(-1j*k*al*np.exp(-1j*k*x)+1j*k*be*np.exp(1j*k*x))/np.sqrt(2*k)-W*u
    n=abs(np.sqrt(k/2)*(u-1j*p/k))**2; ratio=4*k*k*n/W**2; assert abs(ratio[-1]-1)<1e-3
    return dict(k=k.tolist(),n=n.tolist(),ratio=ratio.tolist(),W=W)

def amp(c,t):
    D=len(c); B=np.zeros((D,D),complex)
    for N,cN in enumerate(c):
        if cN==0: continue
        off=np.arange(1,N+1)*np.sqrt(np.arange(N,0,-1)); H=np.diag(off,1)+np.diag(off,-1) if N else np.zeros((1,1))
        e,v=eigh(H); u=v@(np.exp(-1j*t*e)*v[0,:].conj())
        for m in range(N+1): B[N-m,m]=cN*u[m]
    return B

def measures(B):
    R=B.T@B.conj(); prob=abs(B)**2; p,m=np.indices(prob.shape); vals=np.linalg.eigvalsh(R); pos=vals[vals>1e-14]
    return dict(norm=float(prob.sum()),total=float(np.sum(prob*(p+m))),pairs=float(np.sum(prob*m)),EN=float(np.log(np.sum(abs(R)))),entropy=float(-sum(pos*np.log(pos))),rho=R)

def quantum():
    rows=[]; errors=np.zeros(3); count=0
    for mu in [.5,2.,4.]:
        j=np.arange(25); c=np.exp(-mu/2)*mu**(j/2)/np.sqrt(factorial(j)); tail=float(gammainc(25,mu)); c/=np.linalg.norm(c)
        for t in [.2,.5,1.,1.5]:
            v=measures(amp(c,t)); diag=np.zeros(25)
            for s in range(25):
                f=np.zeros(25); f[s]=1; a=measures(amp(f,t)); diag+=c[s]**2*np.diag(a['rho']).real; assert abs(a['EN'])<1e-12; count+=1
            er=max(abs(diag-np.diag(v['rho']).real)); errors=np.maximum(errors,[abs(v['norm']-1),abs(v['total']-sum(j*c*c)),er]); rows.append(dict(mu=mu,t=t,tail=tail,pairs=v['pairs'],EN=v['EN'],pump_entropy=v['entropy'],twirled_EN=0.,diagonal_error=float(er)))
    bell=measures(amp(np.array([1,1])/np.sqrt(2),np.pi/2)); assert abs(bell['EN']-np.log(2))<1e-12; assert max(errors)<1e-11
    return dict(rows=rows,max_errors=errors.tolist(),fock_controls=count,bell_EN=bell['EN'])

def main():
    s=[repair(n) for n in [500,1000,2000]]; ref=np.array(s[-1]['n']); shifts=[float(max(abs(np.array(a['n'])-ref)/abs(ref))) for a in s[:-1]]; assert shifts[-1]<2e-5 and shifts[-1]<shifts[0]
    tails=[dict(K=k,upper=float(gammaincc(3,4*k*k)),lower=float(gammainc(3,4*k*k))) for k in [.005,.5,1,2,3,6]]
    print(json.dumps(dict(symplectic=s,relative_shifts=shifts,uv=uv(),born_tails=tails,quantum=quantum()),indent=2)); print('PASS: tested assertions; not certification')
if __name__=='__main__': main()
