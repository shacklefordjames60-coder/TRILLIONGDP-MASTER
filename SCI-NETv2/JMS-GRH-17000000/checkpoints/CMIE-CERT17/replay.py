"""CERT17 producer-side remediation; inherited analytic premises remain conditional."""
from fractions import Fraction as Q
from pathlib import Path
from math import factorial
import json,sys,os
R=Path(__file__).resolve().parent
P=Path(os.environ.get('CMIE_PARENT',str(R.parent/'CMIE-CERT10-16')))
sys.path.insert(0,str(P))
if not __debug__: raise RuntimeError('optimized Python prohibited')
import contour_exact as C

def require(ok,msg):
    if not ok: raise ValueError(msg)

def load_pair(paths,expected_k):
    blocks=[json.loads(Path(p).read_text()) for p in paths]
    for g,b in zip((512,1024),blocks):
        require(b['grid']==g and b['max_moment']==expected_k and b['precision']>=95,'metadata mismatch')
        require(len(b['moments'])==expected_k+1,'moment length mismatch')
    p=[Q(0)]*(2*expected_k+1); errors=[]
    for k,(a,b) in enumerate(zip(*(x['moments'] for x in blocks))):
        l,h=Q(a[0]),Q(a[1]); u,v=Q(b[0]),Q(b[1]); require(0<l<=h and 0<u<=v,'invalid enclosure')
        L,H=max(l,u),min(h,v);require(L<=H,'disjoint enclosures')
        p[2*k]=(-1)**k*(L+H)/(2*factorial(2*k));errors.append((H-L)/(2*factorial(2*k)))
    return p,errors

def bound(errors,T):
    R0=T+1; N=2*len(errors)
    require(type(T) is int and T>0 and R0<128,'invalid T')
    tail,r=min((2*factorial(r)*Q(R0,r)**N/(1-Q(R0,r)),r) for r in range(R0+1,129))
    return tail+sum(e*R0**(2*k) for k,e in enumerate(errors)),r

def region(p,errors,T):
    E,r=bound(errors,T)
    C.load_coeffs=lambda:(p,errors)
    C.error_bound=lambda errors,T:E
    out=C.region(T)
    brackets=out['real_sign_brackets']
    def sign(x):
        y=C.eval_poly(p,x)
        return 1 if y>E else -1 if y<-E else 0
    if brackets and Q(brackets[-1][1])==T:
        a,b=map(Q,brackets[-1]);target=sign(b)
        for _ in range(64):
            m=(a+b)/2
            if target and sign(m)==target:
                brackets[-1][1]=str(m);break
            a=m
    out['regional_completeness_conditional']=(out['winding']==len(brackets) and all(0<Q(a)<Q(b)<T and sign(Q(a))*sign(Q(b))==-1 for a,b in brackets) and all(Q(a[1])<=Q(b[0]) for a,b in zip(brackets,brackets[1:])))
    out['cauchy_radius']=r;out['uniform_error_bound_exact']=str(E)
    return out

def main():
    p,e=load_pair([R/'moments-512-256.json',R/'moments-1024-256.json'],256)
    results=[]
    for T in (16,20,24,32):
        try:
            k=160 if T<=24 else 256
            out=region(p[:2*k+1],e[:k+1],T)
            results.append(out);print(T,out['winding'],out['segments'],out['regional_completeness_conditional'],out['uniform_error_bound_approx'],out['cauchy_radius'],flush=True)
        except (ValueError,AssertionError) as ex:
            results.append({'T':T,'status':'INCONCLUSIVE','reason':str(ex)});print(T,'INCONCLUSIVE',str(ex),flush=True)
        (R/'extended-contours.json').write_text(json.dumps(results,indent=2)+'\n')
if __name__=='__main__':main()
