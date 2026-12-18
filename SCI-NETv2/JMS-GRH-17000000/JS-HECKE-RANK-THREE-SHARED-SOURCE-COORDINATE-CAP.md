# JShackleford CMIE: shared-coordinate cap over the transfer grid

This is an upper certificate for the same fixed rank-three model, not a claim about the genuine Hecke dimension or an independent RH proof. Compare the [partial joint degree-depth grid](JS-HECKE-RANK-THREE-PARTIAL-JOINT-TAG-GRID.md) and the [depth-band sensitivity](JS-HECKE-RANK-THREE-TAG-EXPOSURE-SCREEN.md).

## Cancellation before bounding the rectangle

For actual source tuple x=t+Pa and source depth e, the two integer branch caps can be bounded by `C+x−2t−Pe` and `B−x−t−2Pe`. Here `C=n+1−inc` and `B=1+whole−v−P²y`, with inc and v the same relaxed predecessor costs and y the lower successor x endpoint. This keeps the actual x in both caps, without charging any incoming penalty twice. Adding the two branches cancels x. Since t≥t_min in the source rectangle, their minimum also obeys
```
floor((C+B−3t_min−3Pe)/2).
```
Intersect with both original individual affine caps. On the relaxed continuous domain with t=max(0,x−P*b), where b is the upper degree endpoint, this three-line envelope solves the shared x optimization: if the rectangle starts above P*b, both branches are nonincreasing. Otherwise the only possible maximum is on the interval from l to min(r,P*b), where one cap rises at slope +1 and the other falls at slope −1. Clamp the unconstrained intersection to that interval. This continuous relaxation ignores the lower degree endpoint and additional depth feasibility, which is safe but need not be sharp on the lattice.

The depth sum is exact for the integer envelope. In notation c−Pe, b−2Pe and floor((A−3Pe)/2), first clip the positive support of all three. The third branch is below both unrounded individual branches precisely where `e>(A−2c)/P` and `e<(2b−A)/P`; on integer e use strict integer endpoints. Sum this affine numerator and subtract the exact count of odd values before dividing by two. 16,384 exact integer range checks agreed with direct summation (3,032 strictly tighter than the two-branch sum). A separate 16,384-case integer-rectangle fixture had 8018 nonempty cases; all remained upper bounds and 539 tightened.

## Full-grid results

| Variant | Normalized upper certificate |
|---|---:|
| Prior partial degree-depth grid | 1048.273472–1048.273474 |
| Shared coordinate cap only in the highest-exposure band | 1048.272512–1048.272515 |
| Shared coordinate cap in every band | **1048.269733–1048.269736** |

The all-band variant tightened 40,632 rounded entries relative to the band-only variant; the maximum reduction was 751 units at the existing 10^-12 scaling. Active dimension 3,193 in both cases. The total gain is under 0.004 and is negligible against target 2. Stream hashes: band `f1cab1c2d30cef5caf8984c679bc2bd4af166dee2d1e4257265939fc621e15d3`; all `db56ca0be228d9fedd65304449be5ae5d2021e0656fdfcd7fae3ed21724234d4`.

The shortcut adds no states. Next mode of attack: prioritize a shared source budget across multiple incident edges, not more rounding or bin refinement. The lattice-aware optimum below is an exact diagnostic candidate, but the small gain does not justify making it the main strategy. Before P*b, within each segment of fixed floor(x/P), both branch caps decrease with x at the maximal feasible degree. Thus a partial first segment and the multiples of P straddling the relaxed intersection are the useful candidates; incorporate the integer degree range and depth feasibility before claiming an exact lattice optimum.

## Replay

Save as `joint.cjs` and run `node joint.cjs 0 band > band.json` and `node joint.cjs 0 all > all.json`. Both are compatible with the [prior trace.py](JS-HECKE-RANK-THREE-PARTIAL-JOINT-TAG-GRID.md); run it with OPENBLAS_NUM_THREADS=3. Keep the same upward edge rounding and outward trace enclosure.

```js
function buildDepth(scheme, coupled) {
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
rect.push([H,n+g+1n,1n-l-t,(n-t)/P,a,b,t]);}
return Array.from({length:8*depthCount},(_,state)=>{
const g0=Math.floor(state/depthCount), [E,,A0,A1]=tags[state%depthCount], hist=X[g0*12][0], R=(n+P*P*l)*w-P*P*Lnum;
const v=penalty(R,hist,X[g0*12+11][1],E,A0,A1);
if(v===null)return X.map(()=>tags.map(()=>0n));
const amin=mx(A0,ceil(mx(hist,P*A0)+P*E-n,P)), inc=mx(0n,ceil(R+P*w*(2n*amin+E),den));
return X.map(([y])=>{
 const mass=tags.map(()=>0n);
 for(const [H,cc,bb,T,arl,arh,tmin] of rect){
 let c=cc-inc,b=bb+whole-v-P*P*y;
 if(b<=0n||c<=0n||T<0n)continue;
 let end=mn(T,mn((c-1n)/P,(b-1n)/(2n*P)));
 let cut=b>=c?mn(end,(b-c)/P):-1n;
 const aSum=n+2n-3n*tmin-inc+whole-v-P*P*y;
 for(let out=0;out<depthCount;out++){
  const [e0,e1,al,ah]=tags[out];if(e0>end)break;if(arh<al||arl>ah)continue;if(arl<al||arh>ah)throw Error('unaligned');
  const use=coupled==="all"||(coupled==="band"&&e0===EE[2][0]);
  const ee=mn(mn(end,e1),use?splitLo(aSum-2n,3n*P):end);
  if(e0>ee)continue;
  const oldSum=(u,v)=>sum(c,P,u,mn(cut,v))+sum(b,2n*P,mx(u,cut+1n),v);
  let z=oldSum(e0,ee);
  if(use){
    const lo=mx(e0,splitLo(aSum-2n*c,P)+1n),hi=mn(ee,ceil(2n*b-aSum,P)-1n);
    if(lo<=hi){
      const ct=hi-lo+1n,odd=((aSum-3n*P*lo)%2n+2n)%2n;
      const odds=P%2n===0n?ct*odd:(ct+odd)/2n;
      z+=(sum(aSum,3n*P,lo,hi)-odds)/2n-oldSum(lo,hi);
    }
  }
  if(z<0n)throw Error("negative");
  mass[out]+=H*z;
 }
 }
 return mass.map(x=>ceil(x*P**4n*D,d*d));
});
});
});
return {M,boxes,scale:D,q};
}



const A=buildDepth(process.argv[2],process.argv[3]);if(A.boxes!==6240)throw Error("grid");const conv=x=>{let z=Number(x);if(!Number.isSafeInteger(z)||BigInt(z)!==x)throw Error("integer");return z;};console.log(JSON.stringify(A.M.map(i=>i.map(s=>s.map(y=>y.map(conv))))));
```
