# JShackleford CMIE: full-grid evaluation of the no-reset rank-three transfer

**Result:** for the fixed rank-three residue model at P=5, N=400, n=5^100, h=1215N², the reconstructed 96×128 grid (6,240 nonempty rectangles; 8 history groups) gives:
```
four-edge reset:  4310.571728 ≤ rounded upper certificate ≤ 4310.571731
no reset:          3940.630185 ≤ rounded upper certificate ≤ 3940.630188
target:           2
```
Retaining the predecessor across every block lowers this certificate by about 8.58%, but does not meet the target. These intervals are for *upper certificates*, not the compatible dimension itself. No six-point aggregate input, Lean replay, or independent RH proof.

## Comparison and normalization

Use source rectangle multiplicity, incoming consumption and the minimum-of-two-affines depth sum from the incoming-slack checkpoint. For the group with lower endpoint u, the integer outgoing intercept uses floor(P² L0 − u/P²), as in the two-step-memory checkpoint. Source x spans 0..floor(L0), a spans 0..K, and adjacent sets of 12 x bins give the eight groups. Every first-edge reset uses u=0. Each edge is independently rounded upward after multiplying by P^4/binomial(n+2,2)^2, to units of 10^-12. The trace of the 200-edge cycle then carries the overall prefactor (q²+q+1)/q². Both variants below use that **same** grid and rounding; the small difference from the previously reported 4310.571734… baseline is consistent with the changed upward units (the prior computation used units C/10^12 before normalization), not an exact reproduction of that integer matrix. We check that each history entry is no larger than its reset entry.

Write T for the full 768-state matrix, R for the rectangular map from a bare source bin to the lifted states with a reset edge, and P0 for the projection that sums terminal predecessor states by bin. The comparator is tr((R T³ P0)^50); the no-reset result is tr(T^200). These implement the respective ordered products, not an average over phases.

## Outward rounding

The integer entries and binary scaling by 2^-40 are exact before multiplication. All stored matrix products are enclosed componentwise. Under ordinary IEEE binary64 round-to-nearest sums/products, each nonnegative dot product of length ≤768 has relative rounding error below 2^-41 outside underflow (fewer than 1536 rounded arithmetic operations, each unit roundoff 2^-53); total propagated additive underflow error is below 2^-1040. We use the wider multiplicative pad 2^-40 on each computed lower/upper product and additive pad 2^-1020. These exceed both errors, including the rounding of the pad itself. Nonnegativity makes endpoint propagation monotone. For the final trace use exact rational sums of the stored diagonal endpoints, followed by exact normalization and integer floor/ceiling at 10^-6. The script assumes binary64 nonnegative BLAS arithmetic without flush-to-zero or reduced-precision multiplication; it is an interval numerical replay, not a Lean certificate.

**Next mode of attack:** enclose the six-point contributions on this exact grid, or find another retained constraint that substantially reduces the transition masses. Extra history alone did not come close to 2.

## Reproduce

Save the following as `grid.cjs`, then run `node grid.cjs > grid.json`.

```js

function build() {
const P=5n,N=400n,n=P**100n,q=P**N,w=q/P,V=q-1n,S=V/(P-1n),h=1215n*N*N,K=h+n*(S-w)/V,d=(n+1n)*(n+2n)/2n,D=10n**12n;
const Lnum=n*(S-w)+h*V,L=Lnum/w;
const mn=(a,b)=>a<b?a:b,mx=(a,b)=>a>b?a:b, ceil=(x,y)=>x>=0n?(x+y-1n)/y:x/y;
const split=(L,b)=>Array.from({length:b},(_,i)=>[(L+1n)*BigInt(i)/BigInt(b),(L+1n)*BigInt(i+1)/BigInt(b)-1n]);
const X=split(L,96),A=split(K,128);
const pref=(r,b)=>{if(r<0n||b<0n)return 0n;let m=mn(b,r/P);return (m+1n)*(r+1n)-P*m*(m+1n)/2n;};
const sum=(c,s,a,b)=>b<a?0n:(b-a+1n)*(2n*c-s*(a+b))/2n;
let boxes=0;
const M=X.map(([l,r],i)=>{
const rect=[];for(const [a,b] of A){let H=pref(r,b)-pref(l-1n,b)-pref(r,a-1n)+pref(l-1n,a-1n);if(!H)continue;boxes++;let t=mx(0n,l-P*b),xx=mn(r,mx(l,P*b)),g=xx-2n*mx(0n,xx-P*b);
const inc=mx(0n,ceil((n+P*P*l)*w-P*P*Lnum,P*P*w));
rect.push([H,t,n+g+1n-inc,1n-l-t-inc,(n-t)/P]);}
return Array.from({length:9},(_,a)=>{
let hist=a===8?0n:X[a*12][0];
let off=(P**4n*Lnum-hist*w)/(P*P*w);
return X.map(([y])=>{
let mass=0n;
for(const [H,t,c,bb,T] of rect){
let b=bb+off-P*P*y;if(b<=0n||c<=0n||T<0n)continue;
let end=mn(T,mn((c-1n)/P,(b-1n)/(2n*P)));let cut=b>=c?mn(end,(b-c)/P):-1n;
mass+=H*(sum(c,P,0n,cut)+sum(b,2n*P,cut+1n,end));
}
return ceil(mass*P**4n*D,d*d);
});
});
});
return {M,boxes,scale:D,q};
}

const {M,boxes}=build(); if(boxes!==6240) throw Error('grid');
const exactNumber=w=>{const v=Number(w);if(!Number.isSafeInteger(v)||BigInt(v)!==w)throw Error('unsafe conversion');return v};
console.log(JSON.stringify(M.map(i=>i.map(a=>a.map(exactNumber)))));
```

Save as `trace.py` and run `OPENBLAS_NUM_THREADS=2 python trace.py grid.json`. Endpoints print in millionths.

```python
import json
from fractions import Fraction
import numpy as np

D=10**12
EPS=2.**-40
DELTA=2.**-1020
def exact(A): return A,A
def product(A,B):
    assert A[0].shape[1]==B[0].shape[0]<=768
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
def run(M):
    M=np.array(M,dtype=np.float64)
    assert M.shape == (96,9,96) and (M>=0).all() and M.max()<2**53
    # Each input is an exactly represented integer divided by a power of two.
    M/=2.**40
    R=np.zeros((96,768)); T=np.zeros((768,768)); P=np.tile(np.eye(96),(8,1))
    for i in range(96):
        g=i//12
        sl=slice(96*g,96*(g+1))
        R[i,sl]=M[i,8]
        for a in range(8):
            assert (M[i,a]<=M[i,8]).all()
            T[96*a+i,sl]=M[i,a]
    B=product(product(exact(R),power(exact(T),3)),exact(P))
    return interval(power(B,50)),interval(power(exact(T),200))
if __name__=='__main__':
    import sys
    with open(sys.argv[1]) as stream:
        print(run(json.load(stream)))

```
