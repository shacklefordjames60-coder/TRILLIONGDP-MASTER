# JShackleford–Miles checkpoint: projected exceptional-prime order floor

This is a source-grounded exclusion of short enumerations in the exceptional-prime fallback, not a construction of a prime or edge. The [pinned MarkedPrimes.lean excerpt](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L146-L192) gives, under its exceptional-prime hypotheses, a projection of the place of −p to the units modulo 2^(towerExp+1), with m=2^r and towerExp=22r. It identifies the residue norm as p^O for O the full place order. The proof explicitly uses the exclusions p not congruent to +1 or −1 modulo m. An exceptional p is odd: the source uses that it does not divide the larger modulus, which is even.

Write k=22r+1 and s=v_2(p−1)+v_2(p+1). The exclusions give each valuation <r, and the smaller is exactly 1, so s≤r; the odd-prime exclusions have no solutions for r≤2. For j≥1, elementary 2-adic lifting gives v_2((−p)^(2^j)−1)=s+j−1: it holds at j=1 by factoring p²−1, and each subsequent squaring contributes exactly one because the prior even power is 1 modulo 8. The odd powers cannot be 1 modulo 2^k since v_2(−p−1)<r. The unit-group order modulo 2^k is a power of two, so the projected order is exactly 2^(k−s+1)≥2^(21r+2)=4m^21. This projected order divides O, in the source's setting. In particular the source's residue norm at the exceptional p is at least p^(4m^21), without any expansion of that integer.

Practical consequence: for a purported *full orbit*, accept an order certificate only if it includes that power of two, and prefer a symbolic orbit/order witness over traversing the full orbit or materializing its residue field. A deliberately partial path or quotient orbit is not a counterexample and is not ruled out by the size floor. The finer test does not imply small-modulus exceptionality, provide a marked place, or replace a genuine matrix entry. It is a symbolic consequence of the pinned facts; no fresh Lean build was run. Not a change to the aggregate benchmark 1,048.27 vs 2.

Verified the projected formula by repeated squaring at the candidate power of two and half that exponent on 4052 odd-integer fixtures, including 36 that attained the floor. Fixtures test the arithmetic, not native exceptionality.

```js
function v2(a){let n=0n;while(a%2n===0n){a/=2n;n++;}return n;}
function pow(a,n,q){a=(a%q+q)%q;let b=1n;while(n){if(n&1n)b=b*a%q;a=a*a%q;n>>=1n;}return b;}
let checks=0,sharp=0;
for(let r=3n;r<=11n;r++){const m=2n**r,k=22n*r+1n,Q=2n**k;
 for(let p=3n;p<2n*m;p+=2n){if((p-1n)%m===0n||(p+1n)%m===0n)continue;
 const s=v2(p-1n)+v2(p+1n),O=2n**(k-s+1n),floor=4n*m**21n;
 if(O<floor||pow(-p,O,Q)!==1n||pow(-p,O/2n,Q)===1n)throw Error("order");
 if(O===floor)sharp++;checks++;
 }}
return {checks,sharp};
```
