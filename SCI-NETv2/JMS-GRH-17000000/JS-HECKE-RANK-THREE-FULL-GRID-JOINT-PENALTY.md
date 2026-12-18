# JShackleford CMIE: six-point joint penalty on the full fixed grid

At P=5, N=400 and n=5^100, same 96×128 grid, 6,240 rectangles, eight history groups and normalized upward units of 10^-12 as the [full no-reset replay](JS-HECKE-RANK-THREE-FULL-GRID-NO-RESET.md):
```
old no-reset: 3940.630185 ≤ upper certificate ≤ 3940.630188
joint cap:    3868.309336 ≤ upper certificate ≤ 3868.309338
target:       2
```
4,520 of 73,728 history-indexed rounded entries strictly decreased; none increased. This is a 1.84% improvement of an **upper certificate**, not a bound in the opposite direction on the actual compatible dimension. It remains far from 2. No Lean replay or independent proof.

## Matching the two caps before summing

Write l for the receiving x bin's lower endpoint, t_min for the receiving rectangle's lower t bound, and y_min for the successor bin's lower endpoint. The outgoing branch before its predecessor costs has unrounded cap B_hi = 1 + P² L0 − P² y_min − l − t_min − 2Pe, where e is the receiving depth. The lower incoming offset is R_lo = n/P²+l−L0. For predecessor statistics z=2t'+Pa'+2Pe' and u=2a'+e', the outgoing cap is at most
```
floor(B_hi) − [ceil(z/P²−frac(B_hi)) + max(0,ceil(R_lo+u/P))].
```
This follows by dropping only nonnegative omitted prior terms in the outgoing edge and, separately, in the incoming edge inequality. Both use the *same* preceding tuple. All B_hi terms other than P² L0 are integers, so its fractional part is constant across rectangle, successor and depth; R_lo depends only on l. Therefore the exact relaxed six-point minimum can be computed once per receiving bin and preceding group, not once per rectangle, successor or depth. The relaxed predecessor box includes the actual tuple, so its minimum is safe even if the true constraints are stronger. The first (degree) branch retains only the independent incoming lower bound from the old calculation: it must not be charged the outgoing part of the joint penalty. Both branches are then summed by the same exact clipped-affine formula and multiplied by the same rectangle multiplicity. The no-history comparator is unchanged. The resulting rowwise subset relation was checked on all entries before using the previous directed interval trace kernel.

**Next mode of attack:** the gain is too small to justify simply increasing bin resolution. Seek a coupled necessary condition on multiple incident edges, or a lower diagnostic for the current relaxed certificate that would rule out reaching 2 by merely refining its binning.

## Replay

Save as `joint.cjs` and run `node joint.cjs > joint.json`. The integer builder records the number of strict improvements before exporting both matrices.

```js

function build(joint) {
const P=5n,N=400n,n=P**100n,q=P**N,w=q/P,V=q-1n,S=V/(P-1n),h=1215n*N*N,K=h+n*(S-w)/V,d=(n+1n)*(n+2n)/2n,D=10n**12n;
const Lnum=n*(S-w)+h*V,L=Lnum/w;
const mn=(a,b)=>a<b?a:b,mx=(a,b)=>a>b?a:b, ceil=(x,y)=>x>=0n?(x+y-1n)/y:x/y;
const split=(L,b)=>Array.from({length:b},(_,i)=>[(L+1n)*BigInt(i)/BigInt(b),(L+1n)*BigInt(i+1)/BigInt(b)-1n]);
const X=split(L,96),A=split(K,128);
const pref=(r,b)=>{if(r<0n||b<0n)return 0n;let m=mn(b,r/P);return (m+1n)*(r+1n)-P*m*(m+1n)/2n;};
const sum=(c,s,a,b)=>b<a?0n:(b-a+1n)*(2n*c-s*(a+b))/2n;
let boxes=0;
const splitLo=(x,y)=>x/y-(x%y<0n?1n:0n);
const den=P*P*w, whole=(P*P*Lnum)/w, F=P*P*Lnum-whole*w;
function penalty(R,lo,hi){
 function at(x){
  const L=mx(0n,ceil(x-n,P)),U=mn(K,x/P);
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
 let m=ceil(lo,P)*P,v=at(lo);
 if(m>lo&&m<=hi){let k=at(m);if(k!==null)v=v===null?k:mn(v,k);}
 if(v===null)throw Error("empty predecessor");
 return v;
}
const M=X.map(([l,r],i)=>{
const rect=[];for(const [a,b] of A){let H=pref(r,b)-pref(l-1n,b)-pref(r,a-1n)+pref(l-1n,a-1n);if(!H)continue;boxes++;let t=mx(0n,l-P*b),xx=mn(r,mx(l,P*b)),g=xx-2n*mx(0n,xx-P*b);
const inc=mx(0n,ceil((n+P*P*l)*w-P*P*Lnum,P*P*w));
rect.push([H,t,n+g+1n-inc,1n-l-t-inc,(n-t)/P]);}
return Array.from({length:9},(_,a)=>{
let hist=a===8?0n:X[a*12][0];
let off=(P**4n*Lnum-hist*w)/(P*P*w);
const R=(n+P*P*l)*w-P*P*Lnum, inc=mx(0n,ceil(R,den));
if(joint&&a!==8){
  const v=penalty(R,hist,X[a*12+11][1]), newB=whole-v;
  if(newB>off-inc)throw Error("unexpected weakening");
  off=newB+inc;
}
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


const old=build(false), next=build(true);let strict=0,n=0;
if(old.boxes!==6240||next.boxes!==6240)throw Error('grid');
for(let i=0;i<96;i++)for(let a=0;a<9;a++)for(let j=0;j<96;j++){
 const x=old.M[i][a][j],y=next.M[i][a][j];
 if(y>x||(a===8&&x!==y))throw Error('comparison');
 if(y<x)strict++; if(a<8)n++;
}
const safe=w=>{let x=Number(w);if(!Number.isSafeInteger(x)||BigInt(x)!==w)throw Error('conversion');return x};
console.error({strict,n});
console.log(JSON.stringify([old.M,next.M].map(M=>M.map(i=>i.map(a=>a.map(safe))))));
```

For the outward trace use the Python from the linked previous checkpoint, replacing its entry point with the following; endpoints are in millionths.

```python
if __name__=='__main__':
    import sys
    old,new=json.load(open(sys.argv[1]))
    print('old',run(old)[1],'six',run(new)[1])
```
