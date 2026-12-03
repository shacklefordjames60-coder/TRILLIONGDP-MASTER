"""Conditional producer-side shifted contour engine, no certification authority."""
from base import I,Q,C0,pi,Evaluator
from functools import lru_cache
import json, sys

def add(a,b): return a[0]+b[0],a[1]+b[1]
def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def expc(a,b):
    e=a.exp(); return e*b.trig('cos'),e*b.trig('sin')
def coeff(N):
    # product q prod(1-q^j)(1-q^(23j)); exact integers
    a=[0]*(N+1); a[1]=1
    for step in (1,23):
        for j in range(step,N,step):
            for k in range(N,j,-1): a[k]-=a[k-j]
    return a
A=coeff(128)
def halfweight(x,a):
    # W(x+ia)/2, with explicit complex Fourier tail
    ex=x.exp(); z=expc(-C0*ex*a.trig('cos'),-C0*ex*a.trig('sin'))
    v=(I(0),I(0))
    for n in reversed(A): v=add(mul(v,z),(I(n),I(0)))
    v=mul(v,expc(x/2,a/2)); q=(-C0*ex*a.trig('cos')).exp()
    err=((x/2).exp()*q**129*(129-128*q)/(1-q)**2).hi
    return tuple(t+I(-err,err) for t in v)
class Shifted(Evaluator):
    def __init__(self,T,n=128):
        if type(T)!=int or not 1<=T<=40 or n not in (128,256): raise ValueError('scope')
        self.T=T; self.n=n; self.a=I('0.5'); h=I(Q(4,n)); self.nodes=[]
        for j in range(n+1):
            u=h*j; re,im=halfweight(u,self.a)
            if j==0: im=I(0)
            w=h*(I('0.5') if j==0 else 1); self.nodes.append((u,2*w*re,2*w*im))
        d=I('0.25'); b=C0*(self.a+d).trig('cos'); q=(-b).exp()
        B=2*(I(T)*d).exp()*q/(b*(1-q)**2)
        disc=2*B/((2*I(pi(3),pi(2))*d/h).exp()-1)
        b=C0*self.a.trig('cos'); q4=(-b*I(4).exp()).exp(); trunc=2*q4/(b*(1-q4)**2)
        self.err=(disc+trunc).hi
        delta=I('0.5'); b=C0*(self.a+delta).trig('cos'); q=(-b).exp()
        self.shift_bound=2*(1+delta*delta)*q*(1/b+2/b**2+2/b**3)/(1-q)**2
        self.m2=self.shift_bound.hi
    def local_m2(self,a,b): return (self.shift_bound*(-I(min(a[0],b[0]))/2).exp()).hi
    @lru_cache(maxsize=None)
    def value(self,x,y):
        if not 0<=x<=self.T or abs(y)>Q(1,2): raise ValueError('outside scope')
        if y<0:
            a,b=self.value(x,-y); return a,-b
        x,y=I(x),I(y); re=I(0); im=I(0)
        for u,a,b in self.nodes:
            v=y*u; ep=v.exp(); en=(-v).exp(); z=x*u; co=z.trig('cos'); si=z.trig('sin')
            re=re+(a*co-b*si)*(ep+en)/2
            if y.hi!=0: im=im-(a*si+b*co)*(ep-en)/2
        return re,im
    def run(self):
        r=super().run(); r['quadrature']='shifted analytic strip trapezoid, G(z)=exp(z/2) Xi(z)'; r['shift']='1/2'; return r
if __name__=='__main__': print(json.dumps(Shifted(int(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 128).run(),indent=2))
