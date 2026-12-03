"""Single-threaded prototype: MPFR directed functions, outward binary64 arithmetic."""
import ctypes as c, ctypes.util, math
from fractions import Fraction as Q
from functools import lru_cache
lib=c.CDLL(ctypes.util.find_library('mpfr'))
class MP(c.Structure):
    _fields_=[('prec',c.c_long),('sign',c.c_int),('exp',c.c_long),('limbs',c.c_void_p)]
P=c.POINTER(MP)
for name,args,rest in [('init2',[P,c.c_long],None),('set_d',[P,c.c_double,c.c_int],c.c_int),('get_d',[P,c.c_int],c.c_double),('const_pi',[P,c.c_int],c.c_int),('get_version',[],c.c_char_p)]+[(n,[P,P,c.c_int],c.c_int) for n in ('exp','sin','cos','sqrt')]:
    f=getattr(lib,'mpfr_'+name); f.argtypes=args; f.restype=rest
VERSION=lib.mpfr_get_version().decode(); x,y=MP(),MP(); lib.mpfr_init2(c.byref(x),80); lib.mpfr_init2(c.byref(y),80)
def tr(n,v,r):
    lib.mpfr_set_d(c.byref(x),v,0); getattr(lib,'mpfr_'+n)(c.byref(y),c.byref(x),r); return lib.mpfr_get_d(c.byref(y),r)
def pi(r):
    lib.mpfr_const_pi(c.byref(y),r); return lib.mpfr_get_d(c.byref(y),r)
def dn(x): return math.nextafter(x,-math.inf)
def up(x): return math.nextafter(x,math.inf)
class I:
    __slots__=('lo','hi')
    def __init__(self,x,y=None):
        if isinstance(x,I): self.lo,self.hi=x.lo,x.hi; return
        v=float(x); self.lo=self.hi=v
        if isinstance(x,(str,Q,int)):
            q=Q(x); self.lo=dn(v) if Q(v)>q else v; self.hi=up(v) if Q(v)<q else v
        if y is not None: self.hi=float(y)
        if not math.isfinite(self.lo) or not math.isfinite(self.hi) or self.lo>self.hi: raise ValueError('invalid interval')
    def __add__(a,b):
        b=I(b); return I(dn(a.lo+b.lo),up(a.hi+b.hi))
    __radd__=__add__
    def __neg__(a): return I(-a.hi,-a.lo)
    def __sub__(a,b): return a+-I(b)
    def __rsub__(a,b): return I(b)+-a
    def __mul__(a,b):
        b=I(b); v=[a.lo*b.lo,a.lo*b.hi,a.hi*b.lo,a.hi*b.hi]; return I(dn(min(v)),up(max(v)))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=I(b)
        if b.lo<=0<=b.hi: raise ValueError('division through zero')
        return a*I(dn(1/b.hi),up(1/b.lo))
    def __rtruediv__(a,b): return I(b)/a
    def __pow__(a,n):
        if not isinstance(n,int) or n<0: raise ValueError('invalid power')
        out=I(1)
        while n:
            if n&1: out=out*a
            n//=2
            if n: a=a*a
        return out
    def exp(a): return I(tr('exp',a.lo,3),tr('exp',a.hi,2))
    def trig(a,n):
        w=up(a.hi-a.lo); return I(max(-1,dn(tr(n,a.lo,3)-w)),min(1,up(tr(n,a.lo,2)+w)))
    def mag(a): return max(abs(a.lo),abs(a.hi))
    def mid(a): return (a.lo+a.hi)/2
C0=2*I(pi(3),pi(2))/I(tr('sqrt',23.,3),tr('sqrt',23.,2))
def weight(u):
    q=(-C0*u.exp()).exp(); p=I(1); r=I(1); q23=q**23; s=I(1)
    for j in range(32):
        r=r*q; s=s*q23; p=p*(1-r)*(1-s)
    omitted=q**33/(1-q)+q23**33/(1-q23)
    return 2*(u/2).exp()*q*p*I(max(0,dn(1-omitted.hi)),1)
def tail(k):
    b=C0*I(4).exp(); return 2*4**k*(4-b).exp()/(b-1-I(Q(k,4)))
def dot(a,b): return a[0]*b[0]+a[1]*b[1]
def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def distance2(a,b):
    d=sub(b,a); n=dot(d,d)
    if not n or dot(a,d)>=0: return dot(a,a)
    if dot(b,d)<=0: return dot(b,b)
    return cross(a,b)**2/n
def winding(poly):
    total=0
    for a,b in zip(poly,poly[1:]+poly[:1]):
        if not distance2(a,b): raise ValueError('origin crossing')
        if a[1]<=0<b[1] and cross(a,b)>0: total+=1
        if b[1]<=0<a[1] and cross(a,b)<0: total-=1
    return total
class Evaluator:
    def __init__(self,T,n=128):
        if type(T)!=int or not 1<=T<=20 or n not in (64,128,256): raise ValueError('unsupported bounds')
        self.T=T; self.n=n; h=I(Q(4,n)); self.nodes=[]; m=I(0)
        for j in range(n+1):
            u=h*j; self.nodes.append((u,h*weight(u)*(I('0.5') if j==0 else I(1))))
        a=I('0.5'); b=C0*a.trig('cos'); q=(-b).exp()
        B=2*(I(T)*a).exp()*q/(b*(1-q)**2)
        disc=2*B/((2*I(pi(3),pi(2))*a/h).exp()-1)
        trunc=2*(-C0*I(4).exp()).exp()/C0
        self.err=(disc+trunc).hi
        for j in range(n):
            u=I((h*j).lo,(h*(j+1)).hi); m=m+h*I((2*(u-C0*u.exp()).exp()*u*u).hi)
        self.m2=(m+tail(2)).hi
        a=I(1); b=C0*a.trig('cos'); q=(-b).exp()
        self.shift_bound=2*(1+a*a)*q*(1/b+2/b**2+2/b**3)/(1-q)**2
    def local_m2(self,a,b):
        t=I(min(a[0],b[0])); return min(self.m2,(self.shift_bound*(-t).exp()).hi)
    @lru_cache(maxsize=None)
    def value(self,x,y):
        if not 0<=x<=self.T or abs(y)>Q(1,2): raise ValueError('outside region')
        if y<0:
            a,b=self.value(x,-y); return a,-b
        x,y=I(x),I(y); re=I(0); im=I(0)
        for u,w in self.nodes:
            v=y*u; ep=v.exp(); en=(-v).exp(); z=x*u
            re=re+w*z.trig('cos')*(ep+en)/2
            if y.hi!=0: im=im-w*z.trig('sin')*(ep-en)/2
        return re,im
    @lru_cache(maxsize=None)
    def vertex(self,z):
        re,im=self.value(*z); p=(Q(re.mid()),Q(im.mid())); e=(I((re-I(p[0])).mag())+I((im-I(p[1])).mag())+self.err).hi; return p,e
    def run(self):
        T=Q(self.T); R=Q(1,2); corners=[(Q(0),-R),(T,-R),(T,R),(Q(0),R)]; records=[]; poly=[]
        def seg(a,b,depth=0):
            pa,ea=self.vertex(a); pb,eb=self.vertex(b); d=sub(b,a); err=(I(ea)+eb+I(self.local_m2(a,b))*I(dot(d,d))/8).hi; dist=distance2(pa,pb); ok=dist>Q(err)**2
            if not ok and depth<10 and dist>Q(2*max(ea,eb))**2:
                mid=tuple((x+y)/2 for x,y in zip(a,b)); seg(a,mid,depth+1); seg(mid,b,depth+1); return
            records.append({'a':list(map(str,a)),'b':list(map(str,b)),'vertex':list(map(str,pa)),'error_upper':err,'distance_squared':str(dist),'pass':ok}); poly.append(pa)
        for a,b in zip(corners,corners[1:]+corners[:1]):
            d=sub(b,a); n=int(4*(abs(d[0])+abs(d[1])))
            for j in range(n): seg(tuple(a[k]+d[k]*Q(j,n) for k in range(2)),tuple(a[k]+d[k]*Q(j+1,n) for k in range(2)))
        fails=sum(not r['pass'] for r in records); count=None if fails else winding(poly); prev=None; brackets=[]; signs=[]
        for j in range(self.T*4+1):
            x=Q(j,4); re,_=self.value(x,Q(0)); en=re+I(-self.err,self.err); s=1 if en.lo>0 else -1 if en.hi<0 else 0; signs.append({'t':str(x),'sign':s,'enclosure':[en.lo,en.hi]})
            if s:
                if prev and s!=prev[1]: brackets.append([str(prev[0]),str(x)])
                prev=(x,s)
        complete=count is not None and count==len(brackets) and all(Q(a)>0 and Q(b)<T for a,b in brackets)
        return {'height':self.T,'backend':'MPFR '+VERSION+' directed transcendentals; outward binary64','quadrature_steps':self.n,'quadrature':'analytic strip trapezoid','shift_bound_upper':self.shift_bound.hi,'quadrature_error_upper':self.err,'second_derivative_upper':self.m2,'segments':len(records),'failed_segments':fails,'winding':count,'real_brackets':brackets,'complete_conditional':complete,'records':records,'signs':signs,'certified_artifacts':0}
if __name__=='__main__':
    import sys,json
    print(json.dumps(Evaluator(int(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 128).run(),indent=2))
