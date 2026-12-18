# JShackleford CMIE: nonuniform depth thresholds on the full fixed grid

Same P=5, N=400, n=5^100, 96×128 geometry, 6,240 rectangles, eight predecessor x groups, norm and outward rounding as the [depth-memory transfer](JS-HECKE-RANK-THREE-DEPTH-MEMORY-TRANSFER.md). Change only the partition of depths e∈[0,H], H=floor(n/P). For ordered cuts c_i with endpoints 0 and 24, use integer ranges [floor((H+1)c_i/24), floor((H+1)c_(i+1)/24)−1].

| Depth partition | Enclosed normalized upper certificate |
|---|---|
| Three equal classes (previous) | 1481.739459–1481.739462 |
| A: cuts 0,3,6,12,24 | 1072.677048–1072.677050 |
| B: cuts 0,2,4,8,24 | 1193.304118–1193.304120 |

A improves the last evaluated bound by approximately 27.6%; moving cuts lower still, as in B, was worse. These partitions are **not** refinements of one another, so no monotonicity or threshold optimality is inferred. The dimension of the lifted transfer increases from 2,304 to 3,072. The depth classes are disjoint exact intersections of each allowed integer depth interval. The emitted depth class still supplies the same predecessor information at the following edge. For A, the sum of the four clipped-affine pieces matched direct integer enumeration in 8,192 small tests.

**Mode of attack:** prioritize additional shared edge constraints rather than assuming bin optimization alone can remove the remaining factor of more than 536. These are upper certificates for a fixed parameter model, target 2; no independent RH proof or Lean replay, and no lower bound for the genuine Hecke dimension.

Run `node grid.cjs a > a.json` and `node grid.cjs b > b.json`, followed by `OPENBLAS_NUM_THREADS=4 python trace.py a.json` and the analogous command for b. Outputs are integer millionth enclosures.

```js

function buildDepth(scheme) {
const P=5n,N=400n,n=P**100n,q=P**N,w=q/P,V=q-1n,S=V/(P-1n),h=1215n*N*N,K=h+n*(S-w)/V,d=(n+1n)*(n+2n)/2n,D=10n**12n;
const Lnum=n*(S-w)+h*V,L=Lnum/w;
const mn=(a,b)=>a<b?a:b,mx=(a,b)=>a>b?a:b, ceil=(x,y)=>x>=0n?(x+y-1n)/y:x/y;
const split=(L,b)=>Array.from({length:b},(_,i)=>[(L+1n)*BigInt(i)/BigInt(b),(L+1n)*BigInt(i+1)/BigInt(b)-1n]);
const X=split(L,96),A=split(K,128),EE=scheme==="uniform"?split(n/P,3):cuts(n/P,scheme==="a"?[0,3,6,12,24]:[0,2,4,8,24]),depthCount=EE.length;
function cuts(H,cs){return cs.slice(1).map((b,i)=>[(H+1n)*BigInt(cs[i])/24n,(H+1n)*BigInt(b)/24n-1n]);}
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



const A=buildDepth(process.argv[2]);if(A.boxes!==6240)throw Error("grid");const conv=x=>{let z=Number(x);if(!Number.isSafeInteger(z)||BigInt(z)!==x)throw Error("integer");return z;};console.log(JSON.stringify(A.M.map(i=>i.map(s=>s.map(y=>y.map(conv))))));
```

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
