# JShackleford–Miles checkpoint: keep the target stabilizer in transported pairing tests

The [previous transported-class checkpoint](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/34dd0cacf994ddccd71edbf4046edd135d527e20/research/jms-grh-checkpoints/3501-6000/FILLING-GLUING-TRANSPORT-CLASS-BUCKETS.md) combines terms over common target representatives. We checked a source-level trap: [GluingMaps.lean 202–210](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/OneLift/ComparisonOperator/GluingMaps.lean#L202-L210) says the FIRST-factor gluing level has trivial class stabilizers. The target descent level is not the same group. The source later uses divisibility of the TARGET stabilizer order by chosenGroupOrder, which does not assert triviality. Do not infer unique target transport from first-factor freeness.

Fix a target representative r and a certified stabilizer pair satisfying r=embFin(γ) r k. Let T be levelChar(k) times the weight representation of γ. A form evaluation φ(r) is fixed by T, by the covariance used in [TestedForms.lean 138–151](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/OneLift/TestedForms.lean#L138-L151). The same covariance gives gram(Tu,φ(r))=gram(u,φ(r)). Consequently differences (T-I)u pair to zero: a bucket test vector may be reduced modulo the span of these differences for any VERIFIED set of stabilizer elements. Two legitimate transport witnesses of the same class give the same scalar pairing, though the raw transported coordinates need not agree. A zero bucket in this quotient contributes zero; no averaging or division by the stabilizer order is required. For an integral implementation, use certified integral relations and confirm the representation/lattice and any p-adic precision before a modular cancellation; a rational simplification with denominators is not automatically integral.

11,979 exact model checks for an order-two signed permutation, including quotient concentration in one coordinate. This is a proof of a conditional algebraic reduction and a model replay, not computation of a genuine target stabilizer or representatives. Actual class witnesses and pairing entries are still missing. The benchmark and independent-proof status are unchanged.

```js
function dot(a,b){return a.reduce((s,x,i)=>s+x*b[i],0);}
let cases=0;for(let x=-5;x<=5;x++)for(let y=-5;y<=5;y++)for(let z=-5;z<=5;z++)for(let t=-4;t<=4;t++){
 const v=[x,y,z],w=[y,x,-z],f=[t,t,0],sum=[x+y,0,0];
 if(dot(v,f)!==dot(w,f)||dot(v,f)!==dot(sum,f))throw Error("quotient equality");
 cases++;
}
return cases;
```
