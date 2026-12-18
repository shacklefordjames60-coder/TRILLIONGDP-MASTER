# JShackleford CMIE: exact joint predecessor penalty at fixed x

For the relaxed source box in the [scalar fiber reduction](JS-HECKE-RANK-THREE-SCALAR-HISTORY-FIBER.md), keep the two one-predecessor costs together in the receiving outgoing cap. Let R be the real incoming offset (including the receiving x), and F in [0,1) the fractional part of the receiving outgoing cap before subtracting this predecessor and the integer incoming correction. The cost is
```
J(a,e) = ceil((2x-Pa+2Pe)/P²-F) + max(0,ceil(R+(2a+e)/P)).
```
The first term follows from floor(B)-floor(B-z/P²)=ceil(z/P²-frac(B)). If the receiving outgoing cap also has a separate degree cap, apply the joint minimum to the outgoing cap and the individual incoming minimum to the degree cap; do not charge the outgoing penalty twice.

At fixed x and a both terms are nondecreasing in e, and e=0 is allowed whenever any e is allowed in the relaxed box. The feasible range is consequently L=max(0,ceil((x-n)/P)) to U=min(K,floor(x/P)); if empty there is no predecessor. Extra restrictions on the true predecessor may only raise the minimum. Write a=a0+Pj for the first representative of each occupied residue class in this interval. Then
```
J(a,0) = ceil((2x-Pa0)/P²-F) - j + max(0,S+2j)
S = ceil(R+2a0/P).
```
The expression decreases up to the switch, and increases after it. Evaluate only j=floor(-S/2), j=floor(-S/2)+1, clipped to the available range. This is an exact minimum for the relaxed source box at fixed x using at most 2P candidates, independent of n and K. It is at least as strong as minimizing each cost separately, which can pick incompatible predecessor tuples. For R equal to an integer numerator divided by P², the last j with inactive incoming penalty can equivalently be computed by flooring the exact rational threshold before applying the ceiling.

Exact fixture replay: 7232 comparisons against direct (a,e) enumeration, 96 empty cases, 2915 cases strictly stronger than separate minima (maximum gain 10 units in these fixtures). The fixtures are not the full Hecke operator. This preserves exact x and applies only to the relaxed predecessor constraints stated above. No revised full small-prime bound: the earlier computed 4310.57 vs 2 remains. Next mode of attack: incorporate the joint minimum into a phase-preserving transfer and compare like for like, including conservative handling of x bins. No independent RH proof or fresh Lean replay.

```js
function check(){
 const f=(a,b)=>a/b-(a%b<0n?1n:0n), c=(a,b)=>-f(-a,b), mx=(a,b)=>a>b?a:b,mn=(a,b)=>a<b?a:b;
 function fast(P,n,K,x,R,F){
  const V=P*P,L=mx(0n,c(x-n,P)),U=mn(K,f(x,P));if(L>U)return null;
  let best=null, separate=null;
  const g=a=>c(2n*x-P*a-F,V),h=a=>mx(0n,c(R+2n*P*a,V));
  for(let a=L;a<=mn(U,L+P-1n);a++){
   const tmax=f(U-a,P),T=f(-R-2n*P*a,2n*V);
   for(let t of [T,T+1n]){
    t=mx(0n,mn(tmax,t));const j=a+P*t,v=g(j)+h(j);best=best===null?v:mn(v,best);
   }
  }
  return {best,separate:g(U)+h(L)};
 }
 let comparisons=0,strict=0,empty=0, maxGain=0n;
 for(const P of [2n,3n,5n,7n])for(const n of [15n,40n])for(const K of [1n,9n,22n])for(let x=0n;x<n+P*K+2n;x+=2n)for(const R of [-51n,-5n,0n,113n])for(const F of [0n,P*P-1n]){
  const r=fast(P,n,K,x,R,F);let b=null;
  for(let a=0n;a<=K;a++)for(let e=0n;e<=n/P;e++){
   let t=x-P*a;if(t<0n||t+P*e>n)continue;
   let z=2n*x-P*a+2n*P*e,v=c(z-F,P*P)+mx(0n,c(R+P*(2n*a+e),P*P));b=b===null?v:mn(v,b);
  }
  if((r?.best??null)!==b||r&&r.separate>b)throw Error("mismatch");
  comparisons++; if(r&&b>r.separate){strict++;maxGain=mx(maxGain,b-r.separate)} if(!r)empty++;
 }
 return {comparisons,strict,empty,maxGain:Number(maxGain)};
}
console.log(check());
```
