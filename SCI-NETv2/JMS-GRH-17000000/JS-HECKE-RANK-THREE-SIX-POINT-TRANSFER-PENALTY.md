# JShackleford CMIE: six-point bound for a rounded transfer penalty

This sharpens the [two-coordinate interval reduction](JS-HECKE-RANK-THREE-PREDECESSOR-BIN-MINIMUM.md). In the relaxed predecessor box, e=0 suffices. At fixed x put G=2x/P²−F, g(a)=ceil(G−a/P), h(a)=max(0,ceil(R+2a/P)). On the admissible integer interval [L,U], let H=floor(−PR/2) and s=max(L,H+1).

* If the inactive interval [L,min(U,H)] is nonempty, evaluate its right endpoint: h=0 and g is nonincreasing.
* If s≤U, evaluate s and, if it falls in [s+1,min(U,s+P−1)], evaluate d=ceil(P(G−g(s)+1)). On the active side g(a+P)=g(a)−1 and h(a+P)=h(a)+2, hence shifting a back by P whenever it stays active decreases the sum. In the first P positions g can drop at most once; d is precisely its first drop. Between drops h is nondecreasing, so no other candidate is needed.

Thus three positions at each of at most two predecessor coordinates suffice: six cost evaluations per relaxed bin, independent of P. This is a bound on the number of evaluations, not bit complexity.

For the receiving bin, take an upper bound B_hi on the *unrounded* outgoing cap and a lower bound R_lo on its incoming offset. Pointwise,
```
floor(B − z/P²) − max(0,ceil(R+u/P))
 ≤ floor(B_hi − z/P²) − max(0,ceil(R_lo+u/P)).
```
Use F=frac(B_hi) in the joint minimization and subtract its minimum from floor(B_hi). This avoids assuming that fractional parts are monotone or constant across the receiving bin. Likewise use a safe separate cap for the branch without outgoing cost. This bounds an individual outgoing dimension cap; it does not preserve correlations between successive edges by itself and is not an evaluated cycle bound.

Exact replay for the three-position rule: 15000 integer-arithmetic comparisons, 107 empty intervals, 1667 large-integer cases. The minimum was strictly below both endpoints in 1839 cases. These are local fixtures. The last full bound remains 4310.57 against 2. Next mode of attack: use the bin penalty in a transfer that preserves edge order and compare on the original grid. No fresh Lean replay and no independent RH proof.

```js
function replay(){
const fl=(a,b)=>a/b-(a%b<0n?1n:0n),ce=(a,b)=>-fl(-a,b),mn=(a,b)=>a<b?a:b,mx=(a,b)=>a>b?a:b;
function g(x,a,P,F,Q){return ce(Q*(2n*x-P*a)-F*P*P,Q*P*P);}
function j(x,a,P,R,F,Q){return g(x,a,P,F,Q)+mx(0n,ce(R*P+2n*Q*a,Q*P));}
function fast(x,P,L,U,R,F,Q){
 const H=fl(-P*R,2n*Q);
 const s=mx(L,H+1n), candidates=[];
 if(L<=mn(U,H))candidates.push(mn(U,H));
 if(s<=U){
   candidates.push(s);
   const gs=g(x,s,P,F,Q);
   const d=ce(2n*Q*x-F*P*P-Q*P*P*(gs-1n),Q*P);
   if(d>s&&d<=mn(U,s+P-1n))candidates.push(d);
 }
 return candidates.reduce((v,a)=>v===null?j(x,a,P,R,F,Q):mn(v,j(x,a,P,R,F,Q)),null);
}
let seed=41891;const rand=m=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return BigInt(seed%m)};
let cases=0,empty=0,large=0,strict=0;
for(let i=0;i<15000;i++){
 const P=1n+rand(399),Q=1n+rand(13000),R=(rand(280)-160n)*Q+rand(Number(Q)),F=rand(Number(Q));
 const base=i%9===0?5n**100n:0n,x=base+rand(200000), L=base+rand(150), U=L+rand(650)-5n;
 let direct=null;for(let a=L;a<=U;a++){let v=j(x,a,P,R,F,Q);direct=direct===null?v:mn(v,direct);}
 if(fast(x,P,L,U,R,F,Q)!==direct)throw Error(`mismatch ${i}`);
 if(direct===null)empty++;else if(direct<mn(j(x,L,P,R,F,Q),j(x,U,P,R,F,Q)))strict++;if(base)large++;cases++;
}
return {cases,empty,large,strict};
}
console.log(replay());
```
