# JShackleford CMIE: a floor for the one-predecessor relaxation, not the Hecke space

**Result for the fixed P=5, N=400, n=5^100 instance:** even the exact-coordinate version of the current one-predecessor relaxation has normalized mass **at least 5.941177**, above the target of 2. Finer bins or less rounding alone cannot close this relaxation. The previous 3868.31 upper certificate still holds. This is not a lower bound on the actual compatible dimension: the relaxation minimizes costs independently on different edges and drops constraints.

## Exact relaxed mass and lower transfer

Retain the previous [joint penalty](JS-HECKE-RANK-THREE-FULL-GRID-JOINT-PENALTY.md), but define it at exact predecessor x', exact source x and exact successor y, with no bins and no rounding of the cyclic transfer weights. For x=t+Pa and t+Pe≤n, take the nonnegative minimum of the degree cap and outgoing cap from that checkpoint; minimize the degree-branch incoming penalty using a'=e'=0 (feasible for every x' in this instance because x'≤floor(L0)<n). Minimize the joint outgoing penalty over relaxed predecessor tuples with fixed x'. The sum of products over labeled cycles defines the exact-coordinate relaxed mass.

For source rectangle [l,r] × [A,B], successor bin with upper end y_hi, and predecessor group [lo,hi], a valid local **lower** summand is obtained as follows:

* Use t_hi=r−PA and g_lo=2PA−r, so t≤t_hi and x−2t≥g_lo. Keep only depths e≤floor((n−t_hi)/P), which satisfy the original relaxed depth range for every point in the rectangle.
* In the degree branch use the incoming offset R_hi=n/P²+r−L0. In the outgoing branch use r, t_hi, and y_hi in place of x,t,y. The fractional part of 1+P²L0−P²y−x−t−2Pe is independent of all integer coordinates.
* For the joint penalty, at predecessor x'=hi and offset R_hi minimize only over e'=0 and 0≤a'≤min(K,floor(lo/P)). Any selected a' is feasible at **every** x' in the group: t'=x'−Pa'≥0 and t'≤hi≤n. Holding a' fixed, the cost is nondecreasing in x' and the incoming offset. Thus this chosen worst-endpoint cost is at least the true pointwise minimum for every x' in the group. Subtract it once in the outgoing branch.

Use the exact two-affine depth sum and exact source multiplicities. Every lower weight is constant in each source rectangle and successor/predecessor bin; expanding a grouped trace sums over independent labeled choices of the exact coordinates on the cycle. Each corresponding product is nonnegative and no larger than its exact-coordinate relaxed weight. Round down in the same normalized 10^-12 units and use the outward trace calculation. Therefore a lower bound for this rounded trace is a lower bound for the **exact** relaxed mass. It is not merely a lower bound for the preceding upper bound.

## Replay

The 96×128 grid (6,240 nonempty rectangles) gave 1.679727–1.679728 and could not settle the obstruction. The 144×192 grid (13,984 nonempty rectangles) gave 5.941177–5.941178, enough. Separately, 11,242,410 exact small-integer local checks in 4,096 generated boxes found no lower weight exceeding its exact counterpart. Python interval matrix products use binary64 with round-to-nearest and no reduced-precision multiplication: at most 2,048 nonnegative terms per dot product, multiplicative pad 2^-39 and additive pad 2^-1020. Final scaling and enclosure use exact rationals. No Lean replay or independent RH proof.

**Next mode of attack:** enforce genuinely coupled constraints, such as charging the two flanking edge factors against the same remaining degree across an adjacent pair, rather than continuing to optimize the single-predecessor relaxation.

Save as `grid.cjs` and run `node grid.cjs 144 192 > grid.json`.

```js

function buildLower(nx=96,na=128) {
const P=5n,N=400n,n=P**100n,q=P**N,w=q/P,V=q-1n,S=V/(P-1n),h=1215n*N*N,K=h+n*(S-w)/V,d=(n+1n)*(n+2n)/2n,D=10n**12n;
const Lnum=n*(S-w)+h*V,L=Lnum/w;
const mn=(a,b)=>a<b?a:b,mx=(a,b)=>a>b?a:b, ceil=(x,y)=>x>=0n?(x+y-1n)/y:x/y;
const split=(L,b)=>Array.from({length:b},(_,i)=>[(L+1n)*BigInt(i)/BigInt(b),(L+1n)*BigInt(i+1)/BigInt(b)-1n]);
const X=split(L,nx),A=split(K,na); if(L>=n||nx%8)throw Error('domain');const stride=nx/8;
const pref=(r,b)=>{if(r<0n||b<0n)return 0n;let m=mn(b,r/P);return (m+1n)*(r+1n)-P*m*(m+1n)/2n;};
const sum=(c,s,a,b)=>b<a?0n:(b-a+1n)*(2n*c-s*(a+b))/2n;
let boxes=0;
const splitLo=(x,y)=>x/y-(x%y<0n?1n:0n);
const den=P*P*w, whole=(P*P*Lnum)/w, F=P*P*Lnum-whole*w;
function penalty(R,lo,hi){
 function at(x){
  const L=mx(0n,ceil(x-n,P)),U=mn(K,lo/P);
  if(L>U)return null;
  const H=splitLo(-P*R,2n*den), s=mx(L,H+1n), cands=[];
  if(L<=mn(U,H))cands.push(mn(U,H));
  const g=a=>ceil((2n*x-P*a)*w-F*P*P,den);
  if(s<=U){
    cands.push(s);
    const d=ceil((2n*x*w-F*P*P)-(g(s)-1n)*den,P*w);
    if(d>s&&d<=mn(U,s+P-1n))cands.push(d);
  }
  return cands.map(a=>g(a)+mx(0n,ceil(R+2n*P*w*a,den))).reduce(mn);
 }
 let v=at(hi);if(v===null)throw Error("empty predecessor");return v;
}
const M=X.map(([l,r],i)=>{
const rect=[];for(const [a,b] of A){let H=pref(r,b)-pref(l-1n,b)-pref(r,a-1n)+pref(l-1n,a-1n);if(!H)continue;boxes++;let t=r-P*a,g=2n*P*a-r;
const inc=mx(0n,ceil((n+P*P*r)*w-P*P*Lnum,P*P*w));
rect.push([H,t,n+g+1n-inc,1n-r-t-inc,(n-t)/P]);}
return Array.from({length:8},(_,a)=>{
let hist=X[a*stride][0];
let off=(P**4n*Lnum-hist*w)/(P*P*w);
const R=(n+P*P*r)*w-P*P*Lnum, inc=mx(0n,ceil(R,den));
off=whole-penalty(R,hist,X[a*stride+stride-1][1])+inc;
return X.map(([,y])=>{
let mass=0n;
for(const [H,t,c,bb,T] of rect){
let b=bb+off-P*P*y;if(b<=0n||c<=0n||T<0n)continue;
let end=mn(T,mn((c-1n)/P,(b-1n)/(2n*P)));let cut=b>=c?mn(end,(b-c)/P):-1n;
mass+=H*(sum(c,P,0n,cut)+sum(b,2n*P,cut+1n,end));
}
return mass*P**4n*D/(d*d);
});
});
});
return {M,boxes,scale:D,q};
}


const nx=+process.argv[2],na=+process.argv[3],{boxes,M}=buildLower(nx,na);
console.error({boxes});
console.log(JSON.stringify(M.map(i=>i.map(a=>a.map(w=>{let z=Number(w);if(!Number.isSafeInteger(z)||BigInt(z)!==w)throw Error('unsafe conversion');return z})))));
```

Save as `trace.py` and run `OPENBLAS_NUM_THREADS=2 python trace.py grid.json 144`. Endpoints are in millionths.

```python
import json
from fractions import Fraction
import numpy as np

D=10**12
EPS=2.**-39
DELTA=2.**-1020
def exact(A): return A,A
def product(A,B):
    assert A[0].shape[1]==B[0].shape[0]<=2048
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
 k=int(sys.argv[2])
 with open(sys.argv[1]) as f: M=np.array(json.load(f),dtype=np.float64)
 assert M.shape==(k,8,k) and (M>=0).all() and M.max()<2**53
 M/=2.**40
 T=np.zeros((8*k,8*k))
 for i in range(k):
  g=i//(k//8)
  for a in range(8): T[k*a+i,k*g:k*(g+1)]=M[i,a]
 print(interval(power(exact(T),200)))

```

Optional local verification:

```js
function check() {
 const max=Math.max,min=Math.min;let seed=711223,cases=0;
 const rnd=k=>(seed=(Math.imul(seed,1664525)+1013904223)>>>0)%k;
 for(let j=0;j<4096;j++){
 const p=2+rnd(8),d=p*p,n=12+rnd(40),K=1+rnd(8), Lq=(1+rnd(n))*d+rnd(d),Lb=Math.floor(Lq/d);
 const xl=rnd(Lb+1),xr=xl+rnd(Lb-xl+1),yl=rnd(Lb+1),yr=yl+rnd(Lb-yl+1),pl=rnd(Lb+1),pr=pl+rnd(Lb-pl+1),A=rnd(K+1),B=A+rnd(K-A+1),F=Lq%d;
 const R=x=>n+d*x-Lq;
 const J=(x,a,e,r)=>Math.ceil((2*x-p*a+2*p*e-F)/d)+max(0,Math.ceil((r+p*(2*a+e))/d));
 let Jhi=Infinity;
 for(let a=0;a<=min(K,Math.floor(pl/p));a++)Jhi=min(Jhi,J(pr,a,0,R(xr)));
 for(let x=xl;x<=xr;x++)for(let a=A;a<=B&&p*a<=x;a++){
 const t=x-p*a,tmax=xr-p*A,gmin=2*p*A-xr;
 for(let xpre=pl;xpre<=pr;xpre++){
 let jmin=Infinity;for(let aa=0;aa<=min(K,Math.floor(xpre/p));aa++)for(let e=0;e<=Math.floor((n-xpre+p*aa)/p);e++)jmin=min(jmin,J(xpre,aa,e,R(x)));
 if(jmin>Jhi)throw Error('penalty');
 for(let y=yl;y<=yr;y++)for(let e=0;e<=Math.floor((n-tmax)/p);e++){
 let actual=max(0,min(n+x-2*t+1-p*e-max(0,Math.ceil(R(x)/d)),1+Lb*d+F-d*y-x-t-2*p*e-jmin));
 let lower=max(0,min(n+gmin+1-p*e-max(0,Math.ceil(R(xr)/d)),1+Lb*d+F-d*yr-xr-tmax-2*p*e-Jhi));
 if(lower>actual)throw Error('weight');cases++;
 }
 }
 }
 }
 return cases;
}
if(check()!==11242410)throw Error("fixture count");
```
