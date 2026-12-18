# JShackleford CMIE: partial joint degree-depth transfer on the fixed grid

This applies the [joint local minimizer](JS-HECKE-RANK-THREE-JOINT-DEGREE-DEPTH-CLASS.md) to the original fixed grid, not small fixtures. The exact geometry remains P=5, N=400, n=5^100, 96 by 128, 6,240 nonempty source rectangles, eight history groups and e-cuts [0,3,6,12,24]/24.

## Why only one degree split per test?

Instead of doubling every depth tag, split just one of the four depth classes at the boundary of residual-degree bins 63 and 64 (zero-indexed). This uses five rather than eight joint tags in each history group. Each rectangle belongs wholly to one degree interval and each allowed depth intersects the depth tags disjointly. For a state tagged [A,B]×[E,F], trim the predecessor x interval to start at max(x_lo,PA), recompute the joint penalty, and use a≥max(A,ceil((max(x_lo,PA)+PE−n)/P)) for the separate degree branch. Actual emitted tags constrain the next edge. Same normalization and upward rounding as the original control.

## Full-grid enclosures

| Scheme | Active transfer dimension | Normalized enclosure |
|---|---:|---:|
| control (depth only) | 2,819 | 1072.677048–1072.677050 |
| 0 (split shallowest depth) | 3,193 | **1048.273472–1048.273474** |
| 3 (split deepest depth) | 3,129 | 1064.748283–1064.748285 |

Shallow splitting improved the control by about 2.27%, versus 0.74% for deep splitting. Comparing descendant rows collapsed back to the prior output labels found 177,075 strictly lower entries for the shallow split and 183,841 for the deep split, alongside 78,618 and 70,804 increases, respectively; all increases were exactly one scaled integer unit from outward rounding. Counting improved entries alone did not predict the better cyclic bound.

SHA-256 of the generated JSON (including trailing newline): `77e1eb4a91bcbad25c551a6b1b8b900b014bdc51856dd711136e4d4e9d821840` (control), `a9ca1d639bb56b4e49186493dc4124dcaba2f39214e22b4cce2b949548ef3de4` (0), `fbf01c886586d7e0bff5bd83207f5ce56679259a766cba278b4d77ef56c44dbc` (3).

The reported intervals enclose the respective *upper certificates*, not the genuine Hecke dimension. The goal is 2, not reached here. No uniform-in-parameters bound, genuine exceptional-prime witness, Lean replay, or independent RH proof follows.

The trace is unchanged by removing vertices whose row or column is identically zero, since none can appear in a positive-weight closed walk. A support-SCC diagnostic showed that the remaining control and shallow-split vertices each form a single large strongly connected component; decomposing into strongly connected components alone is therefore not a route to a materially smaller core. Before entry rounding, summing the refined outgoing tags at fixed incoming history cannot exceed the coarse row, as the mass pieces partition exactly and the minima tighten. Ceiling each of two pieces separately can add one unit in the scaled integer matrix; do not infer numeric improvement from the symbolic comparison.

**Next mode of attack:** target the tags contributing most to cyclic mass and test a coupled penalty that can improve the certificate before considering a full uniform split. Merely deleting zero-support states is exhausted in the tested control and shallow split.

## Reproduction

Save the two code blocks as `grid.cjs` and `trace.py`. Run `node grid.cjs control > control.json` and repeat for the numerical schemes in the table. Then run `OPENBLAS_NUM_THREADS=4 python trace.py control.json`, analogously for the other schemes. The replay starts from exact integer entries and checks conversion at the binary64 boundary. The ends printed are integer millionths. The binary64 product enclosure assumes ordinary IEEE 754 operations with at most one multiply and one add per term (or fused equivalent), and no overflows; the relative padding 2^-38 exceeds the corresponding dot-product error for up to 3840 nonnegative terms; the absolute padding covers gradual underflow. Entry-to-trace scaling after the floating interval is exact rational arithmetic.

```js
function buildDepth(scheme) {
const P=5n,N=400n,n=P**100n,q=P**N,w=q/P,V=q-1n,S=V/(P-1n),h=1215n*N*N,K=h+n*(S-w)/V,d=(n+1n)*(n+2n)/2n,D=10n**12n;
const Lnum=n*(S-w)+h*V,L=Lnum/w;
const mn=(a,b)=>a<b?a:b,mx=(a,b)=>a>b?a:b, ceil=(x,y)=>x>=0n?(x+y-1n)/y:x/y;
const split=(L,b)=>Array.from({length:b},(_,i)=>[(L+1n)*BigInt(i)/BigInt(b),(L+1n)*BigInt(i+1)/BigInt(b)-1n]);
const X=split(L,96),A=split(K,128),EE=cuts(n/P,[0,3,6,12,24]),tags=EE.flatMap(([e0,e1],i)=>scheme!=="control"&&i===Number(scheme)?[[e0,e1,0n,A[64][0]-1n],[e0,e1,A[64][0],K]]:[[e0,e1,0n,K]]),depthCount=tags.length;
function cuts(H,cs){return cs.slice(1).map((b,i)=>[(H+1n)*BigInt(cs[i])/24n,(H+1n)*BigInt(b)/24n-1n]);}
const pref=(r,b)=>{if(r<0n||b<0n)return 0n;let m=mn(b,r/P);return (m+1n)*(r+1n)-P*m*(m+1n)/2n;};
const sum=(c,s,a,b)=>b<a?0n:(b-a+1n)*(2n*c-s*(a+b))/2n;
let boxes=0;
const splitLo=(x,y)=>x/y-(x%y<0n?1n:0n);
const den=P*P*w, whole=(P*P*Lnum)/w, F=P*P*Lnum-whole*w;
function penalty(R,lo,hi,E,A0,A1){
 lo=mx(lo,P*A0);if(lo>hi)return null;
 R+=P*w*E;
 function at(x){
  const L=mx(A0,ceil(x+P*E-n,P)),U=mn(A1,x/P);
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
rect.push([H,n+g+1n,1n-l-t,(n-t)/P,a,b]);}
return Array.from({length:8*depthCount},(_,state)=>{
const g0=Math.floor(state/depthCount), [E,,A0,A1]=tags[state%depthCount], hist=X[g0*12][0], R=(n+P*P*l)*w-P*P*Lnum;
const v=penalty(R,hist,X[g0*12+11][1],E,A0,A1);
if(v===null)return X.map(()=>tags.map(()=>0n));
const amin=mx(A0,ceil(mx(hist,P*A0)+P*E-n,P)), inc=mx(0n,ceil(R+P*w*(2n*amin+E),den));
return X.map(([y])=>{
 const mass=tags.map(()=>0n);
 for(const [H,cc,bb,T,arl,arh] of rect){
 let c=cc-inc,b=bb+whole-v-P*P*y;
 if(b<=0n||c<=0n||T<0n)continue;
 let end=mn(T,mn((c-1n)/P,(b-1n)/(2n*P)));
 let cut=b>=c?mn(end,(b-c)/P):-1n;
 for(let out=0;out<depthCount;out++){
  const [e0,e1,al,ah]=tags[out];if(e0>end)break;if(arh<al||arl>ah)continue;if(arl<al||arh>ah)throw Error('unaligned');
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
    assert A[0].shape[1]==B[0].shape[0]<=3840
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
 keep=(T!=0).any(axis=0)&(T!=0).any(axis=1)
 T=T[np.ix_(keep,keep)]
 print(T.shape,interval(power(exact(T),200)),flush=True)
```
