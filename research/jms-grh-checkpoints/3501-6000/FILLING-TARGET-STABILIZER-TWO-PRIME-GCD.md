# JShackleford–Miles checkpoint: intersect the two separate stabilizer-order bounds

**Status:** source-grounded conditional improvement to an auxiliary denominator allowance, not a native pairing evaluation. No verified change to the Hecke benchmark or independent RH proof.

## Separate reductions

The pinned [LiftChains.lean, lines 562–575](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/UpperBound/Objects/LiftChains.lean#L562-L575) proves triviality of stabilizers at the kernel of reduction at the entire chosen-place family for **each individual** i. The source's [joint reduction argument, lines 587–609](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/UpperBound/Objects/LiftChains.lean#L587-L609) obtains a common multiple from the product over both families and a larger rank. Do not assume the unreduced target stabilizer itself is trivial.

Under the latter theorem's rank and standard-level hypotheses, conjugate the target stabilizer by its representative into the standard level and reduce using only the chosen places over p_i. Any kernel element fixes that representative and is in the principal congruence group for this one family, so it is trivial by the former theorem. Thus the stabilizer injects into each residue-family group independently. It is therefore finite and its order divides both A_i = |GL_n(F_(p_i))|^f, where n is the actual rank and there are f chosen places of norm p_i in each family. For a class-sum argument using only this divisibility property, gcd(A_0,A_1) is a common multiple of all the relevant stabilizer orders under the same hypotheses. This gcd is a bound, not the stabilizer order. At a test prime l, its valuation is min(v_l(A_0),v_l(A_1)), not the sum. One local factor proven prime to l suffices to avoid loss from these class weights. A substitution elsewhere in the full proof still needs an audit of all uses of the original scalar. This deduction uses the pinned results; it was not independently Lean replayed.

A separate dimension screen can sometimes make the gcd unnecessary at l. The faithful underlying rational action has dimension n[E:Q]. If l divides the finite stabilizer order, Cauchy's theorem gives an element of order l. Its nontrivial rational action has a primitive l-th root eigenvalue, so its dimension is at least deg Φ_l = l−1. Hence l>n[E:Q]+1 rules out this contribution. This checkpoint does not assert that any particular native l satisfies that condition.

## Arithmetic model checks

12,705 exact gcd valuation comparisons for small residue primes, ranks and family sizes: 6,921 strictly below the product valuation, including 3,162 in which a positive product valuation dropped to zero. These illustrate the algebra only and do not test any native stabilizer. A lighter denominator allowance does not establish new pairing data.

Runnable JS body (wrap in a function):
```js
const gcd=(a,b)=>{while(b!==0n)[a,b]=[b,a%b];return a;};
const GL=(n,q)=>{q=BigInt(q);let a=1n;for(let i=0;i<n;i++)a*=q**BigInt(n)-q**BigInt(i);return a;};
function v(a,l){l=BigInt(l);let n=0;while(a%l===0n){a/=l;n++;}return n;}
const primes=[2,3,5,7,11,13,17,19,23,29,31];let total=0,strict=0,unit=0;
for(const p of primes)for(const q of primes)if(p<q)for(let n=1;n<=7;n++)for(let f=1;f<=3;f++){
 const a=GL(n,p)**BigInt(f),b=GL(n,q)**BigInt(f),g=gcd(a,b);
 for(const l of primes){const x=v(a,l),y=v(b,l),z=v(g,l);if(z!==Math.min(x,y)||z>x+y)throw Error("gcd");total++;if(z<x+y)strict++;if(z===0&&x+y>0)unit++;}
}
return {total,strict,unit};
```
