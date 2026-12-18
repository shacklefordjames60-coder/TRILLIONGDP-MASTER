# JShackleford CMIE: joint predecessor degree and depth classes

This adds a condition to the [depth-memory estimate](JS-HECKE-RANK-THREE-DEPTH-MEMORY-TRANSFER.md): retain the actual predecessor residual even degree class [A,B] together with its depth class [E,E1]. One must recompute the class minimum; simply applying the unrestricted predecessor minimum would lose the new information. This note proves that the minimum still needs at most six evaluations.

For x'=t'+Pa', restrict t'≥0, t'+Pe'≤n, A≤a'≤B and E≤e'≤E1. Fix the incoming numerator R and fractional outgoing numerator F with denominator P², as in the integer fixture below. Both summands of J increase with e', so E suffices. At a fixed x' the admissible a' interval is
```
max(A, ceil((x'+PE−n)/P)) ≤ a' ≤ min(B, floor(x'/P)).
```
Trim the x interval to start at X*=max(X,PA). As before remove all but X* and the first multiple of P in range. Within any block with constant floor(x'/P), reduce x' while holding a' fixed. For a full step x'→x'−P, when the smaller coordinate is still ≥PA, reduce a' by one if a'>A; otherwise keep a'=A and subtract P from t'. Feasibility is preserved. In the former case z decreases by P and u by 2; in the latter z decreases by 2P while u stays fixed. Reducing t within a block is also nonincreasing in cost. These reductions establish the two representatives even when the original interval begins below PA, which would otherwise invalidate the old a'=0 step. At each representative, the inactive and first-active-period argument uses at most three candidates after replacing e' by E and clipping to [A,B].

For the outgoing transfer, emit both the source a and e classes on the edge. Align a-class boundaries with source rectangles (or split those rectangles at each new boundary) and intersect the e ranges exactly. Thus each source tuple belongs to one emitted class, which must be the same class used on the next edge. No relaxed interval overlaps in the class tags. For the degree branch the incoming correction separately uses u≥2A+E (possibly sharper with the lower a bound from the lowest viable x). Do not charge the outgoing penalty twice. Before rounding and on fixed source bounds, collapsing the class restriction back to [0,K] can only weaken the penalty; do not assume independently rounded class weights preserve that comparison numerically.

**Evidence:** 8,192 exact brute-force comparisons: 5,203 empty classes and 1,119 feasible classes with strictly stronger penalty than the same-depth unrestricted-a domain. This is local, not a new full-grid numerical estimate. The best verified full-grid estimate remains 1072.677048–1072.677050 versus target 2. Next mode of attack: evaluate the coupled labels over the actual grid; preserve the old normalized control and compare against it with the same rounding. No independent RH proof or Lean replay.

```js
function fixture(){
const f=(x,d)=>x/d-(x%d<0n?1n:0n),c=(x,d)=>-f(-x,d),mx=(a,b)=>a>b?a:b,mn=(a,b)=>a<b?a:b;
let seed=18438, ncase=0,empty=0, improved=0;const random=(m)=>BigInt((seed=(Math.imul(seed,1664525)+1013904223)>>>0)%m);
const update=(x,y)=>x===null?y:y===null?x:mn(x,y);
for(let k=0;k<8192;k++){
 const P=2n+random(8), n=random(60), K=random(15), dlo=random(20),dhi=dlo+random(20),A=random(Number(K+1n)),B=A+random(Number(K-A+1n)),E=random(10),E1=E+random(8),D=P*P,F=random(Number(D)),R=(random(40)-20n)*P;
 const J=(x,a,e)=>c(2n*x-P*a+2n*P*e-F,D)+mx(0n,c(R+P*(2n*a+e),D));
 function fast(al,bl){
 const root=mx(dlo,P*al);if(root>dhi)return null;
 function at(x){
 const L=mx(al,c(x+P*E-n,P)),U=mn(bl,f(x,P));if(L>U)return null;
 const H=f(-R-P*E,2n*P),s=mx(L,H+1n),o=[];
 const i=mn(U,H);if(L<=i)o.push(i);
 if(s<=U){
 const G=c(2n*x-P*s+2n*P*E-F,D),v=c(2n*x+2n*P*E-F-(G-1n)*D,P);
 o.push(s);if(s<v&&v<=mn(U,s+P-1n))o.push(v);
 }
 return o.reduce((z,a)=>update(z,J(x,a,E)),null);
 }
 const other=c(root,P)*P;return update(at(root),other<=dhi&&other!==root?at(other):null);
 }
 let brute=null;for(let x=dlo;x<=dhi;x++)for(let a=A;a<=B;a++)for(let e=E;e<=E1;e++){const t=x-P*a;if(t>=0n&&t+P*e<=n)brute=update(brute,J(x,a,e));}
 const z=fast(A,B),base=fast(0n,K);
 if(z!==brute|| (z!==null&&(base===null||z<base)))throw Error(k);
 if(z===null)empty++;else if(z>base)improved++;ncase++;
}
return {ncase,empty,improved};}

console.log(fixture());
```
