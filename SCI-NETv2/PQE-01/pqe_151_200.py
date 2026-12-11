"""JShackleford PQE-151–200: project originator James Marcelle Shackelford.
AI-assisted; homogeneous subtraction and synthetic state tests, not cosmological certification.
"""
import numpy as np
import sympy as s
from scipy.integrate import quad


def symbolic():
    t=s.symbols('t'); x=s.Function('chi')(t); w=s.diff(x,t)
    L=(s.diff(w,t)**2+w**4)/16
    p2=s.diff(L,s.diff(w,t)); p1=s.diff(L,w)-s.diff(p2,t)
    C=(s.diff(w,t)**2+3*w**4-2*w*s.diff(w,t,2))/16
    B=(6*w*w*s.diff(w,t)-s.diff(w,t,3))/16
    assert s.simplify(w*p1+s.diff(w,t)*p2-L-C)==0
    assert s.simplify(-s.diff(p1,t)+2*B)==0
    assert s.simplify(s.diff(C,t)-2*w*B)==0
    print('symbolic identities: 3 PASS')


def window_diff(k,a,b):
    # f_a - f_b, evaluated without subtracting near-unity values
    return k**4*(b**4-a**4)/((k**4+a**4)*(k**4+b**4))


def scale_tests():
    err=0.; count=0
    for a in [.25,.5,1.,2.,4.]:
        for b in [.25,.5,1.,2.,4.]:
            for power,exact in [(1,np.pi*(b*b-a*a)/4),(-1,np.log(b/a))]:
                v,e=quad(lambda k:k**power*window_diff(k,a,b),0,np.inf,epsabs=1e-11,epsrel=1e-11)
                err=max(err,abs(v-exact)); count+=1
                assert abs(v-exact)<1e-9
    print('scale integral tests',count,'max absolute error',err)


def lower(rho):
    p,q=rho[1,1].real,rho[2,2].real; c=abs(rho[0,3])
    return np.log1p(max(0.,np.hypot(p-q,2*c)-p-q))


def exact(rho):
    pt=rho.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
    return np.log(np.sum(abs(np.linalg.eigvalsh(pt))))


def state_tests():
    rng=np.random.default_rng(151200); count=hits=entangled=0; gap=0.; excess=0.
    for rank in [1,2,3,4]:
        for _ in range(500):
            z=rng.normal(size=(4,rank))+1j*rng.normal(size=(4,rank)); rho=z@z.conj().T; rho/=np.trace(rho)
            a,b=lower(rho),exact(rho); assert a<=b+1e-12
            count+=1; hits+=a>1e-12; entangled+=b>1e-12; gap=max(gap,b-a); excess=max(excess,a-b)
    print('random states',count,'witness positive',hits,'NPT',entangled,'max missed log negativity',gap,'max bound excess',excess)
    for _ in range(500):
        rho=np.zeros((4,4),complex)
        for w in rng.dirichlet(np.ones(4)):
            x=rng.normal(size=2)+1j*rng.normal(size=2); y=rng.normal(size=2)+1j*rng.normal(size=2)
            v=np.kron(x/np.linalg.norm(x),y/np.linalg.norm(y)); rho+=w*np.outer(v,v.conj())
        assert lower(rho)<1e-12 and abs(exact(rho))<1e-12
    print('separable mixture controls 500 PASS')
    q,a,b=.95,.54,.45
    rho=np.diag([(1+(1-a)*(1-b))/2,(1-a)*b/2,a*(1-b)/2,a*b/2]).astype(complex)
    rho[0,3]=rho[3,0]=q*np.sqrt(a*b)/2
    print('selected loss case q,TA,TB',q,a,b,'threshold',np.sqrt((1-a)*(1-b)),'EN',exact(rho),'bound',lower(rho))
    assert abs(exact(rho)-lower(rho))<1e-12
    # Conservative simultaneous interval example (absolute uncertainty 0.01).
    c=max(0,abs(rho[0,3])-.01); p=rho[1,1].real+.01; r=rho[2,2].real+.01
    print('interval example witness margin',c*c-p*r,'EN lower',np.log1p(max(0,np.hypot(p-r,2*c)-p-r)))
    print('PASS: all state and scale assertions')


if __name__=='__main__':
    symbolic(); scale_tests(); state_tests()
