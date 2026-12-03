"""Fixed-point replay and alternative residual Chebyshev probes. Producer research."""
from fractions import Fraction as Q
from pathlib import Path
from cheb_growth import polys
from math import isqrt
import json,sys
sys.set_int_max_str_digits(0)
BITS=4096; S=1<<BITS

def rnd(a,b=None):
    a=Q(a); b=a if b is None else Q(b)
    if a>b: raise ValueError('reversed interval')
    return ((a*S).__floor__(),(b*S).__ceil__())
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def mul(a,b):
    p=[x*y for x in a for y in b];return min(p)//S,-(-max(p)//S)
def sm(a,c):return (a[0]*c,a[1]*c) if c>=0 else (a[1]*c,a[0]*c)
def encode(a):return [str(Q(v,S)) for v in a]
def endpoint(x,N,L):
    x=rnd(x);v=sub(sm(x,2*L),rnd(1));a=rnd(1);d=sub(v,a);out=[x]
    for _ in range(N):
        a=add(a,d);out.append(mul(x,a));d=add(d,mul(sm(sub(v,rnd(1)),2),a))
    return out

def inside(x,N,L):
    v=sub(sm(x,2*L),rnd(1));a=rnd(1);b=v;out=[x]
    for _ in range(N):
        out.append(mul(x,b));a,b=b,sub(sm(mul(v,b),2),a)
    return out

def sweep(full,brackets,L=64):
    if L not in (8,16,32,64) or full['scale']!=32 or brackets['height']!=32 or len(brackets['rows'])!=22:raise ValueError('scope')
    h=[rnd(Q(a)*Q(L,2)**k/2,Q(b)*Q(L,2)**k/2) for k,(a,b) in enumerate(full['scaled_power_sums'])]
    # These source endpoints are dyadic and exactly representable at 4096 bits.
    for k,(a,b) in enumerate(full['scaled_power_sums']):
        assert Q(h[k][0],S)==Q(a)*Q(L,2)**k/2 and Q(h[k][1],S)==Q(b)*Q(L,2)**k/2
    N=len(h)-1;known=[(0,0)]*(N+1)
    for row in brackets['rows']:
        l,u=Q(row['lower']),Q(row['upper']);assert 0<l<u<32
        xlo,xhi=16/u**2,16/l**2
        if L*xlo>=1:
            low,high=endpoint(xlo,N,L),endpoint(xhi,N,L)
            terms=[(a[0],b[1]) for a,b in zip(low,high)]
        else:
            terms=inside(rnd(xlo,xhi),N,L)
        known=[add(a,b) for a,b in zip(known,terms)]
    out=[]
    for n,p in enumerate(polys(N)):
        fullpoly=(sum(c*h[j][0 if c>=0 else 1] for j,c in enumerate(p)),sum(c*h[j][1 if c>=0 else 0] for j,c in enumerate(p)))
        lo,hi=sub(fullpoly,known[n]);assert lo<=hi
        out.append({'n':n,'lo':str(Q(lo,S)),'hi':str(Q(hi,S))})
    mlo,mhi=map(Q,(out[0]['lo'],out[0]['hi']));assert mlo>0
    prefix=0
    for r in out[1:]:
        lo,hi=Q(r['lo']),Q(r['hi']);r['status']='PASS' if max(abs(lo),abs(hi))<mlo else 'VIOLATION' if lo>mhi or hi<-mhi else 'INCONCLUSIVE'
        if r['n']==prefix+1 and r['status']=='PASS':prefix+=1
    return {'consecutive':prefix,'passes':sum(r.get('status')=='PASS' for r in out),'violations':sum(r.get('status')=='VIOLATION' for r in out),'rows':out}

def geometry(L,T=32):
    C=16*Q(L);T=Q(T)
    if not 0<C<T*T:raise ValueError('strict interior scaling needed')
    d=C/(2*T*T*(T*T-C));a=1+d
    # S_ellipse<=a, square root rounded upward.
    rho=a+Q(isqrt(((a*a-1)*(1<<128)).__floor__())+1,1<<64)
    R=Q((rho*10**9).__ceil__(),10**9)
    assert (R+1/R)/2>=a
    return {'scale':L,'S_upper':str(a),'rho_upper':str(R),'display':float(R)}

def main():
    p=Path(__file__).parent
    full=json.loads((p/'fresh-320.json').read_text());br=json.loads((p/'deep-brackets.json').read_text());parent=json.loads((p/'parent-results.json').read_text())
    old=sweep(full,br,64);assert old==parent['sweep'],'parent replay mismatch'
    results={'parent_exact_replay':True,'scales':{}}
    for L in (32,16,8):
        result=sweep(full,br,L);results['scales'][str(L)]={'geometry':geometry(L),'sweep':result}
        print(L,result['consecutive'],result['passes'],result['violations'],geometry(L)['display'],flush=True)
    (p/'results.json').write_text(json.dumps(results,indent=2))
if __name__=='__main__':main()
