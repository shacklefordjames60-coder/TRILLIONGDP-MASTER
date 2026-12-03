"""Conditional interval cross-check of H(i), not a universal zero-free proof."""
from mpmath import iv
from fractions import Fraction as Q
from zero_replay import coeff,qiv
from refine import exact
import json

def bounds(v): return tuple(map(exact,v._mpi_))
def enc(v): return list(map(str,bounds(v)))
def rectangle(z): return {'real':enc(z.real),'imag':enc(z.imag)}
def boxerr(z,e):
    e=e.b; w=iv.mpf([-e,e]); return z+iv.mpc(w,w)
def from_moments(r):
    if r['scale']!=32 or len(r['scaled_power_sums'])<40: raise ValueError('moment scope')
    h=[]
    for k,p in enumerate(r['scaled_power_sums'][:40]):
        a,b=map(Q,p)
        if a>b: raise ValueError('reversed moment')
        h.append(iv.mpf([qiv(a).a,qiv(b).b])/2**(k+1))
    z=iv.mpc(sum(((-1)**(k//2)*h[k] for k in range(0,40,2)),iv.mpf(0)),sum(((-1)**(k//2)*h[k] for k in range(1,40,2)),iv.mpf(0)))
    # Inherited M0.278: all nodes |x|<=16/25, known 9 plus unknown absolute mass <1.05: total <7.
    E=Q(7)*Q(16,25)**40/(1-Q(16,25))
    return boxerr(z,qiv(E)),E

def from_dirichlet(N=4096):
    # s=1/2-4i sqrt(i); Xi(t)=Lambda(1/2-it).
    v=iv.sqrt(2)/2; root=iv.mpc(v,v); s=iv.mpc(iv.mpf(1)/2+4*v,-4*v); sigma=s.real
    A=coeff(N); L=iv.mpc(0); D=iv.mpc(0); psi=-iv.euler+iv.mpc(0)
    for n in range(1,N+1):
        ln=iv.ln(n)
        if A[n]:
            term=A[n]*iv.exp(-s*ln);L+=term;D-=ln*term
        psi+=iv.mpf(1)/n-1/(s+n-1)
    # For |a_n|<=n, sigma>3 and N>=2, integral bounds for decreasing tails.
    d=sigma-2
    EL=iv.mpf(N)**(-d)/d
    ED=iv.mpf(N)**(-d)*(iv.ln(N)/d+1/d**2)
    EP=abs(s-1)/N
    L=boxerr(L,EL); D=boxerr(D,ED); psi=boxerr(psi,EP)
    if not (bounds(L.real)[0]>0 or bounds(L.real)[1]<0 or bounds(L.imag)[0]>0 or bounds(L.imag)[1]<0): raise ValueError('denominator not isolated')
    H=2*iv.mpc(0,1)/root*(iv.ln(iv.sqrt(23)/(2*iv.pi))+psi+D/L)
    return H,{'N':N,'s':rectangle(s),'L':rectangle(L),'Lprime':rectangle(D),'psi':rectangle(psi),'error_L':enc(EL),'error_Lprime':enc(ED),'error_psi':enc(EP)}

def overlap(a,b):
    return all(max(bounds(x)[0],bounds(y)[0])<=min(bounds(x)[1],bounds(y)[1]) for x,y in [(a.real,b.real),(a.imag,b.imag)])
def run():
    iv.dps=60
    a,E=from_moments(json.load(open('parent-spectral-input.json'))); b,meta=from_dirichlet()
    return {'moment':rectangle(a),'dirichlet':rectangle(b),'moment_tail':str(E),'arithmetic_details':meta,'overlap':overlap(a,b),'independent_certification':False,'display':{'moment':str(a),'dirichlet':str(b)}}
if __name__=='__main__':print(json.dumps(run(),indent=2))
