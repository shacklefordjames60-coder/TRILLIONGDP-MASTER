# JShackleford–Miles checkpoint: count marked-place labels without orbit traversal

Use the pinned [induced-place and full-mark lemmas](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L208-L299). Let g be the place named by −p, O its full order, and o0 its odd order modulo q0. Start at any a-place τ (class 1 modulo q0). In the full orbit g^i τ, the a-place labels are exactly the i divisible by o0, because their reductions must be 1. Since o0 divides O, these give O/o0 distinct labels. The source shows even powers induce the same prime and odd powers its conjugate; the conjugate is distinct. As o0 is odd and O even, exactly half the labels induce each prime.

Thus a single conjugate pair that occurs in the a-place image has O/(2o0) labels on each side. The source's equivalence of pairs and g-orbits says no other g-orbit supplies that same pair. Every full mark has exactly one prime per such pair (by its cover and disjointness rules, with no other primes admitted). Therefore, in this setting,

    number of full-mark primes = (# a-places) · o0 / O.

For a local witness, the two representatives τ and g^o0 τ suffice to *name both sides* with one modular exponentiation. They do not determine which side an independently fixed mark picked: export a side selection or use the pinned ordering rule and verify it. This avoids constructing the full orbit or the full mark just to label one pair. The [prior projected order floor](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/4595e634f7fd47a44cae788f79d349fa7b82546a/SCI-NETv2/JMS-GRH-17000000/JS-EXCEPTIONAL-PRIME-TWO-ADIC-ORDER-FLOOR.md) applies to O, not o0.

Exact replay against explicit enumeration: 1694 reduced-size modular orbit fixtures, 8316 a-place labels. The test verifies counts and parity in arithmetic models, not the automorphic representation, and the source implications were not replayed in Lean here. No concrete native parameter record, Hecke edge coefficient, or independent proof was obtained. Benchmark remains 1,048.27 vs. 2.

```js
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a;};
const order=(g,q)=>{let x=1,i=0;do{x=x*g%q;i++;if(i>q)throw Error('not unit');}while(x!==1);return i;};
let cases=0,labels=0;
for(const q0 of [3,5,7,9,11,13,15,17,19,21,23,25,27,29,31]){
 for(const m of [8,16,32]){
 const q=q0*m;for(let g=3;g<q;g+=2){
 if(gcd(g,q)!==1||g%m===1||g%m===m-1)continue;
 const d=order(g,q0);if(d%2!==1)continue;
 const O=order(g,q);if(O%d||O%2)throw Error('period');
 let x=1,E=0,F=0;const distinct=new Set();
 for(let i=0;i<O;i++){
  if(x%q0===1){if(i%d)throw Error('membership');distinct.add(x);if(i%2)F++;else E++;}
  x=x*g%q;
 }
 if(E!==O/(2*d)||F!==E||distinct.size!==O/d)throw Error('orbit size');
 cases++;labels+=distinct.size;
 }}}
return {cases,labels};
```
