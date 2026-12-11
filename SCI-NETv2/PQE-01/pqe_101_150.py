"""JShackleford PQE-101–150; project originator James Marcelle Shackelford.
AI-assisted, simulated, not cosmologically certified.
"""
import numpy as np
import sympy as s
from scipy.integrate import solve_ivp


def symbolic():
    t, k, z = s.symbols('t k z', real=True)
    w = s.Function('w')(t)
    u = s.diff(w,t)+w*w
    f = 1/z-u*z/2+(s.diff(u,t,2)-u*u)*z**3/8
    x = w+s.diff(f,t)/(2*f)
    h = (f*f+1/z**2+x*x)/(4*f)
    d = (1/z**2-f*f-x*x)/(4*f)
    c = (s.diff(w,t)**2+3*w**4-2*w*s.diff(w,t,2))/16
    b = (6*w*w*s.diff(w,t)-s.diff(w,t,3))/16
    assert s.simplify(s.series(h,z,0,4).removeO()-1/(2*z)-w*w*z/4-c*z**3)==0
    assert s.simplify(s.series(d,z,0,4).removeO()-s.diff(w,t)*z/4-b*z**3)==0
    assert s.simplify(s.diff(c,t)-2*w*b)==0


def uv(A,x,ks,tol):
    k=np.asarray(ks,float); m=len(k)
    def rhs(t,y):
        f=A*np.exp(-t*t/2); U=(t*t-1)*f+t*t*f*f; ph=np.exp(2j*k*t)
        a,b=y[:m],y[m:]
        return np.r_[1j*U/(2*k)*(a+b*ph),-1j*U/(2*k)*(a/ph+b)]
    sol=solve_ivp(rhs,(-10,x),np.r_[np.ones(m),np.zeros(m)].astype(complex),method='DOP853',rtol=tol,atol=tol/100,max_step=.025)
    assert sol.success
    al,be=sol.y[:m,-1],sol.y[m:,-1]; f=A*np.exp(-x*x/2)
    w=-x*f; wp=(x*x-1)*f; wpp=(3*x-x**3)*f
    c=(wp*wp+3*w**4-2*w*wpp)/16
    u=(al*np.exp(-1j*k*x)+be*np.exp(1j*k*x))/np.sqrt(2*k)
    p=(-1j*k*al*np.exp(-1j*k*x)+1j*k*be*np.exp(1j*k*x))/np.sqrt(2*k)-w*u
    n=abs(np.sqrt(k/2)*(u-1j*p/k))**2
    r=k**4*(n-w*w/(4*k*k))
    return n,r,c


def loss(q,a,b):
    rho=np.diag([(1+(1-a)*(1-b))/2,(1-a)*b/2,a*(1-b)/2,a*b/2]).astype(complex)
    rho[0,3]=rho[3,0]=q*np.sqrt(a*b)/2
    assert np.min(np.linalg.eigvalsh(rho))>-1e-12
    pt=rho.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
    en=np.log(np.sum(abs(np.linalg.eigvalsh(pt))))
    p,r=rho[1,1].real,rho[2,2].real
    theory=np.log1p(max(0,np.sqrt((p-r)**2+q*q*a*b)-p-r))
    assert abs(en-theory)<1e-12
    return theory


def main():
    symbolic(); print('symbolic series and work identity: 3/3 PASS')
    ks=[10,20,40,80,160]
    for A,x in [(.5,0),(.5,1),(1,.5)]:
        n,r,c=uv(A,x,ks,2e-12); _,r2,_=uv(A,x,ks,2e-13)
        print('A,x,C',A,x,c,'scaled residual',r.tolist(),'relative finest error',abs(r[-1]/c-1),'tolerance difference',max(abs(r-r2)))
        assert abs(r[-1]/c-1)<.003
    count=0
    for q in np.linspace(0,1,11):
        for a in np.linspace(0,1,11):
            for b in np.linspace(0,1,11):
                e=loss(q,a,b); expected=a*b>0 and q>np.sqrt((1-a)*(1-b))+1e-12
                assert (e>1e-12)==expected
                count+=1
    print('loss controls',count,'PASS')
    for a in [.1,.25,.5,.75,1]:
        print('T,EN(q=1),EN(q=.5)',a,loss(1,a,a),loss(.5,a,a))
    print('PASS: finite-mode and symbolic checks; full covariant renormalization not established')

if __name__=='__main__': main()
