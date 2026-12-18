# JShackleford CMIE: two representatives for a predecessor bin

Fix the receiving state (in particular R and F in the [joint predecessor penalty](JS-HECKE-RANK-THREE-JOINT-PENALTY-MINIMUM.md)) and an integer predecessor interval [X,Y], 0≤X≤Y. This note concerns the relaxed predecessor box: 0≤a≤K, t,e≥0, t+Pe≤n, x=t+Pa. The previous note gives an exact minimum of the joint penalty at fixed x. The minimum over this entire bin is the lesser of the fixed-x minima at X and at the first multiple of P at or after X, if the latter belongs to the bin. Ignore empty fibers; the bin is empty if both candidates are empty.

Proof. Within a block with constant floor(x/P), any tuple at a later coordinate maps to the earlier coordinate by holding a,e fixed and reducing t. Nonnegativity of t holds since a≤floor(x/P) is unchanged, and the upper constraint on t+Pe is preserved. This keeps u=2a+e unchanged and decreases z=2t+Pa+2Pe. So the joint cost cannot rise. For a point with x≥P, map from x to x−P by reducing a by one if a≥1 and otherwise reducing t by P. This stays in the relaxed box. In the first case u falls by two and z falls by P; in the second u is unchanged and z falls by 2P. Floors and ceilings in the joint penalty preserve those monotone comparisons. Apply the within-block reduction to the block start (or X in the first partial block), then apply the second reduction repeatedly to reach the first in-range multiple. Thus every admissible tuple maps to one of the two candidates at no greater cost. The candidates themselves belong to the original bin, which gives equality.

Combining this with the fixed-x calculation requires at most 4P candidate evaluations, independent of the bin width. Replacing the true predecessor set by the relaxed box can only lower its minimum, so subtracting this relaxed penalty remains safe for the receiver. Do not use this formula as equality for subclasses that constrain a, e, u or z without checking that the reductions preserve those restrictions. Also do not treat R or F as constant across receiving states; the claim only fixes one receiver at a time.

Replayed 20496 exact comparisons against direct tuple enumeration, including 4632 empty bins. Using X alone would fail in 3198 nonempty cases (either larger penalty or empty first fiber). This establishes the bin-minimization shortcut, not a new full Hecke certificate. The small-prime full bound remains 4310.57 vs 2. Next mode of attack: apply this penalty to a block transfer with receiving-state rounding justified independently and compare on the same grid. No independent RH proof or fresh Lean replay.

```js
function verify(){
 const fl=(a,b)=>a/b-(a%b<0n?1n:0n), ce=(a,b)=>-fl(-a,b), min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
 function cost(P,R,F,x,a,e){return ce(2n*x-P*a+2n*P*e-F,P*P)+max(0n,ce(R+P*(2n*a+e),P*P));}
 function fixed(P,n,K,R,F,x){
 const L=max(0n,ce(x-n,P)),U=min(K,fl(x,P));
 let v=null;
 for(let a=L;a<=min(U,L+P-1n);a++){
 const hi=fl(U-a,P), mid=fl(-R-2n*P*a,2n*P*P);
 for(let j of [mid,mid+1n]){j=max(0n,min(hi,j));const d=cost(P,R,F,x,a+P*j,0n);v=v===null?d:min(v,d);}
 }
 return v;
 }
 function fast(P,n,K,R,F,X,Y){
 let m=ce(X,P)*P, v=fixed(P,n,K,R,F,X);
 if(m>X&&m<=Y){let w=fixed(P,n,K,R,F,m);if(w!==null)v=v===null?w:min(v,w);}
 return v;
 }
 let cases=0,firstFails=0,empty=0;
 for(const P of [2n,3n,5n,7n,11n])for(const n of [0n,3n,16n])for(const K of [0n,3n,11n])for(const R of [-24n,-1n,31n])for(const F of [0n,P*P-1n])for(let X=0n;X<=n+P*K+4n;X+=2n)for(const w of [0n,1n,P-1n,2n*P+1n]){
 let Y=X+w,v=null;
 for(let x=X;x<=Y;x++)for(let a=0n;a<=K;a++)for(let e=0n;e<=n/P;e++){let t=x-P*a;if(t<0n||t+P*e>n)continue;let z=cost(P,R,F,x,a,e);v=v===null?z:min(v,z);}
 if(fast(P,n,K,R,F,X,Y)!==v)throw Error("bin discrepancy");
 const first=fixed(P,n,K,R,F,X);if(v!==null&&(first===null||first>v))firstFails++;if(v===null)empty++;cases++;
 }
 return {cases,firstFails,empty};
}
console.log(verify());
```
