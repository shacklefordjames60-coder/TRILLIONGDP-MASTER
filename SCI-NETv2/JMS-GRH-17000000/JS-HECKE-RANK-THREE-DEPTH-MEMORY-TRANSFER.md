# JShackleford CMIE: retain the same predecessor depth class on both edges

**Full fixed-grid result:** keeping one predecessor-depth class in the state lowers the P=5, N=400, n=5^100 rank-three upper certificate from **3868.30933… to 1481.739459–1481.739462**, with three equal-width integer depth classes and the previous 96×128 grid (6,240 rectangles). The one-depth-class control gives 3868.309333–3868.309340, consistent with the previous narrower outward enclosure, using a deliberately wider floating-point padding for both runs. The target remains 2. This is a finite model estimate, not a lower bound on the actual space, a Lean replay, or an independent RH proof.

## Same predecessor on adjacent edges

Partition every integer depth e∈[0,floor(n/P)] into disjoint intervals. On an edge from current x bin i to successor j, split every source rectangle's exact affine depth summation by the **actual source e class** c. This is an exact intersection of integer depth intervals, even when source rectangle bounds on t are enlarged: each e appears in exactly one class. Send that summand to state (j,g(i),c). At the next edge the predecessor x and e classes are then carried together. The lifted cyclic trace counts each class sequence once, with no independence assumption between the emitted class and the class used on the next edge. Round edge weights upward in the same normalized 10^-12 units and apply the same trace prefactor.

For predecessor class with x' in [lo,hi] and e'≥E, the joint penalty from the [earlier full-grid calculation](JS-HECKE-RANK-THREE-FULL-GRID-JOINT-PENALTY.md) is nondecreasing in e' for fixed x',a'. Replacing e' by E preserves t'+Pe'≤n. At a fixed x' the allowed interval now starts at max(0,ceil((x'+PE−n)/P)) and ends at min(K,floor(x'/P)). The two-representative argument still works: within a P-block reducing x' keeps a' fixed and decreases t'; to reduce x' by P, subtract one from a' if a'>0, otherwise subtract P from t'. Both mappings keep E fixed and preserve feasibility and nonincrease of the joint penalty. The three-candidate formula applies after shifting the incoming offset by E/P and the outgoing expression by 2E/P. Thus at most six evaluations are needed for the relaxed predecessor-class minimum, even with this extra depth restriction. The degree branch independently uses the incoming minimum with u bounded below by (2\max(0,\lceil(lo+PE-n)/P\rceil)+E), without also charging the outgoing penalty. Empty predecessor classes contribute zero.

4,096 exact small-integer comparisons (924 empty) agreed with exhaustive enumerations for the class-restricted joint penalty. Full-grid trace replay uses exact integer edge construction and a padded binary64 interval, with exact final normalization; maximum dot length 3,072 and padding 2^-38 plus 2^-1020. The **mode of attack** is to retain more information about the same predecessor (or a deeper shared budget), and test whether an exact-coordinate obstruction persists for this stronger relaxation before simply increasing bins.

Run `node grid.cjs 1 > one.json` and `node grid.cjs 3 > three.json`.

```js

function buildDepth(depthCount=3) {
const P=5n,N=400n,n=P**100n,q=P**N,w=q/P,V=q-1n,S=V/(P-1n),h=1215n*N*N,K=h+n*(S-w)/V,d=(n+1n)*(n+2n)/2n,D=10n**12n;
const Lnum=n*(S-w)+h*V,L=Lnum/w;
const mn=(a,b)=>a<b?a:b,mx=(a,b)=>a>b?a:b, ceil=(x,y)=>x>=0n?(x+y-1n)/y:x/y;
const split=(L,b)=>Array.from({length:b},(_,i)=>[(L+1n)*BigInt(i)/BigInt(b),(L+1n)*BigInt(i+1)/BigInt(b)-1n]);
const X=split(L,96),A=split(K,128),EE=split(n/P,depthCount);
const pref=(r,b)=>{if(r<0n||b<0n)return 0n;let m=mn(b,r/P);return (m+1n)*(r+1n)-P*m*(m+1n)/2n;};
const sum=(c,s,a,b)=>b<a?0n:(b-a+1n)*(2n*c-s*(a+b))/2n;
let boxes=0;
const splitLo=(x,y)=>x/y-(x%y<0n?1n:0n);
const den=P*P*w, whole=(P*P*Lnum)/w, F=P*P*Lnum-whole*w;
function penalty(R,lo,hi,E){
 R+=P*w*E;
 function at(x){
  const L=mx(0n,ceil(x+P*E-n,P)),U=mn(K,x/P);
  if(L>U)return null;
  const H=splitLo(-P*R,2n*den), s=mx(L,H+1n), cands=[];
  if(L<=mn(U,H))cands.push(mn(U,H));
  const g=a=>ceil((2n*x-P*a+2n*P*E)*w-F*P*P,den);
  if(s<=U){
    cands.push(s);
    const d=ceil(((2n*x+2n*P*E)*w-F*P*P)-(g(s)-1n)*den,P*w);
    if(d>s&&d<=mn(U,s+P-1n))cands.push(d);
  }
  return cands.map(a=>g(a)+mx(0n,ceil(R+2n*P*w*a,den))).reduce(mn);
 }
 let m=ceil(lo,P)*P,v=at(lo);
 if(m>lo&&m<=hi){let k=at(m);if(k!==null)v=v===null?k:mn(v,k);}
 if(v===null)return null;
 return v;
}
const M=X.map(([l,r],i)=>{
const rect=[];for(const [a,b] of A){let H=pref(r,b)-pref(l-1n,b)-pref(r,a-1n)+pref(l-1n,a-1n);if(!H)continue;boxes++;let t=mx(0n,l-P*b),xx=mn(r,mx(l,P*b)),g=xx-2n*mx(0n,xx-P*b);
rect.push([H,n+g+1n,1n-l-t,(n-t)/P]);}
return Array.from({length:8*depthCount},(_,state)=>{
const g0=Math.floor(state/depthCount), E=EE[state%depthCount][0], hist=X[g0*12][0], R=(n+P*P*l)*w-P*P*Lnum;
const v=penalty(R,hist,X[g0*12+11][1],E);
if(v===null)return X.map(()=>EE.map(()=>0n));
const amin=mx(0n,ceil(hist+P*E-n,P)), inc=mx(0n,ceil(R+P*w*(2n*amin+E),den));
return X.map(([y])=>{
 const mass=EE.map(()=>0n);
 for(const [H,cc,bb,T] of rect){
 let c=cc-inc,b=bb+whole-v-P*P*y;
 if(b<=0n||c<=0n||T<0n)continue;
 let end=mn(T,mn((c-1n)/P,(b-1n)/(2n*P)));
 let cut=b>=c?mn(end,(b-c)/P):-1n;
 for(let out=0;out<depthCount;out++){
  const [e0,e1]=EE[out];if(e0>end)break;
  const ee=mn(end,e1);
  mass[out]+=H*(sum(c,P,e0,mn(cut,ee))+sum(b,2n*P,mx(e0,cut+1n),ee));
 }
 }
 return mass.map(x=>ceil(x*P**4n*D,d*d));
});
});
});
return {M,boxes,scale:D,q};
}



const A=buildDepth(+process.argv[2]);if(A.boxes!==6240)throw Error("grid");const conv=x=>{let z=Number(x);if(!Number.isSafeInteger(z)||BigInt(z)!==x)throw Error("integer");return z;};console.log(JSON.stringify(A.M.map(i=>i.map(s=>s.map(y=>y.map(conv))))));
```

Run `OPENBLAS_NUM_THREADS=3 python trace.py one.json` and then repeat for `three.json`. Endpoints are printed in millionths.

```python
import json
from fractions import Fraction
import numpy as np

D=10**12
EPS=2.**-38
DELTA=2.**-1020
def exact(A): return A,A
def product(A,B):
    assert A[0].shape[1]==B[0].shape[0]<=3072
    x=A[0]@B[0]; y=A[1]@B[1]
    assert np.isfinite(x).all() and np.isfinite(y).all()
    return np.maximum(0,x*(1-EPS)-DELTA),y*(1+EPS)+DELTA
def power(A,m):
    R=None
    while m:
        if m&1: R=A if R is None else product(R,A)
        m//=2
        if m: A=product(A,A)
    return R
def interval(A):
    q=5**400
    factor=Fraction(2**40,D)**200 * Fraction(q*q+q+1,q*q)
    lo,hi=[sum(map(Fraction,B.diagonal()),Fraction())*factor for B in A]
    F=10**6
    return (lo.numerator*F//lo.denominator, -(-hi.numerator*F//hi.denominator))
if __name__=='__main__':
 import sys
 with open(sys.argv[1]) as f: M=np.array(json.load(f),dtype=np.float64)
 n,s,n2,E=M.shape
 assert n==n2==96 and s==8*E and (M>=0).all() and M.max()<2**53
 M/=2.**40
 T=np.zeros((n*s,n*s))
 for i in range(n):
  g=i//12
  for a in range(s):
   for u in range(E):
    T[n*a+i,n*(E*g+u):n*(E*g+u+1)]=M[i,a,:,u]
 print(interval(power(exact(T),200)))

```

Optional exact class-minimum replay:

```js
function verify(){
 const floor=Math.floor,ceil=Math.ceil,min=Math.min,max=Math.max;
 let seed=154772,count=0,empty=0; const rand=n=>(seed=(1664525*seed+1013904223)>>>0)%n;
 for(let i=0;i<4096;i++){
  let P=2+rand(10), n=rand(81), K=rand(13), E=rand(floor(n/P)+1), lo=rand(n+P*K+2),hi=lo+rand(11), d=P*P,F=rand(d),R=rand(6*d)-3*d;
  const cost=(x,a,e)=>ceil((2*x-P*a+2*P*e-F)/d)+max(0,ceil((R+P*(2*a+e))/d));
  const at=x=>{
    const L=max(0,ceil((x+P*E-n)/P)),U=min(K,floor(x/P));if(L>U)return Infinity;
    const H=floor((-R-P*E)/(2*P)),s=max(L,H+1),v=[];
    if(L<=min(U,H))v.push(min(U,H));
    if(s<=U){v.push(s);const gs=ceil((2*x-P*s+2*P*E-F)/d);const t=ceil((2*x+2*P*E-F-(gs-1)*d)/P);if(s<t&&t<=min(U,s+P-1))v.push(t);}
    return min(...v.map(a=>cost(x,a,E)));
  };
  let w=Infinity;for(let x=lo;x<=hi;x++)for(let a=0;a<=K;a++)for(let e=E;e<=floor(n/P);e++){let t=x-P*a;if(t>=0&&t+P*e<=n)w=min(w,cost(x,a,e));}
  let xp=ceil(lo/P)*P,z=min(at(lo),xp<=hi?at(xp):Infinity);
  if(z!==w)throw Error([i,z,w,P,n,K,E,lo,hi,R,F]);count++;if(w===Infinity)empty++;
 }
 return {count,empty};
}
console.log(verify());
```
