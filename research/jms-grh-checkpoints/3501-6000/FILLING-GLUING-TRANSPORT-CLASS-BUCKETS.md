# JShackleford–Miles checkpoint: bucket the native gluing pairing after transporting test vectors

Status: exact conditional reduction from pinned source plus model replay. No native class matches have been certified in this run; no improved bound or independent proof.

## Source and reduction

[inner_adjoint_glue](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/OneLift/ComparisonOperator/GluingMaps.lean#L370-L384) presents the paired sum as Gram pairings of a Cartan product v_t with the value of a form at a point g_t, scaled by a common power of M. Here the source index t includes the choice, second-factor class, and term of the first-factor class sum. [inner_classForm](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/OneLift/TestedForms.lean#L126-L151) uses the exact invariant pairing relation when moving one point from h to embFin(γ) h k.

Suppose a genuine double-coset match comes with a witness g_t = embFin(γ_t) r_j k_t for selected representative r_j. Put T_t = levelChar(k_t) · weightRep(γ_t). The cited invariant pairing implies gram(v_t, φ(g_t)) = gram(T_t^{-1}v_t, φ(r_j)). Do not aggregate the v_t before applying T_t^{-1}; equality of class labels does not identify the raw vectors. For real class-sum weights a_t, collect W_j = sum_t a_t T_t^{-1}v_t over the witnessed terms in bucket j. Then the native sum is the common M-factor times sum_j gram(W_j, φ(r_j)), with the original weights retained. Never replace weights by unweighted counts. For complex prefactors the first argument is conjugate-linear, so conjugate the coefficient when folding it into W; keep the common factor outside. No freeness assumption is used in this algebraic contraction beyond valid source conventions and verified witnesses. If a representative witness is nonunique, it suffices to pick one verified witness per term; the resulting pairings against evaluation values agree by the same invariant identity. Unmatched terms must remain explicit. An exact zero W_j may be skipped.

This moves the cost of repeated evaluation pairings from number of matched terms to number of distinct witnessed representatives when W is reused against multiple forms φ. It is not a shortcut for finding the representatives, their transports, or computing the first-factor values. The native class search should return (representative, rational multiplier, level multiplier), not a class label alone. This is a direct native-input task rather than another refinement of the model Fock screen.

## Exact replay

6,000 Gaussian-integer model comparisons using exact norm-preserving permutation/unit transports, with repeated classes and distinct transports. Direct contraction took 95,035 model Gram pairings and the compressed contraction 25,390, excluding bucket preparation. This is a count in deliberately repetitive models, not a native speedup or proof. Missing inputs still include the verified principal-level class representatives, their transport witnesses, and their genuine evaluation and Gram data.

Runnable JavaScript body (wrap in a function):
```js
const add=([a,b],[c,d])=>[a+c,b+d],scale=([a,b],w)=>[w*a,w*b];
const star=([a,b])=>[a,-b], mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c];
const unit=[[1,0],[0,1],[-1,0],[0,-1]];
const gram=(v,z)=>v.reduce((a,x,i)=>add(a,mul(star(x),z[i])),[0,0]);
let seed=79291;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n;};
const vec=n=>Array.from({length:n},()=>[rnd(15)-7,rnd(15)-7]);
function T(v,k,off){return v.map((_,j)=>mul(unit[k],v[(j+off)%v.length]));}
let cases=0, old=0, reduced=0, collisions=0;
for(let t=0;t<1200;t++){
 const d=2+rnd(7),n=2+rnd(7),m=2+rnd(30);
 const terms=Array.from({length:m},()=>({j:rnd(n),k:rnd(4),off:rnd(d),w:1+rnd(4),v:vec(d)}));
 const acc=new Map();
 for(const {j,k,off,w,v} of terms){
   const back=T(v,(4-k)%4,(d-off)%d);
   if(!acc.has(j))acc.set(j,Array.from({length:d},()=>[0,0]));
   acc.set(j,acc.get(j).map((z,i)=>add(z,scale(back[i],w))));
 }
 if(acc.size<m)collisions++;
 for(let q=0;q<5;q++){
  const values=Array.from({length:n},()=>vec(d));
  const a=terms.reduce((s,{j,k,off,w,v})=>add(s,scale(gram(v,T(values[j],k,off)),w)),[0,0]);
  const b=[...acc].reduce((s,[j,v])=>add(s,gram(v,values[j])),[0,0]);
  if(a.join()!==b.join())throw Error("transport equality");
  cases++;old+=m;reduced+=acc.size;
 }
}
return {cases,old,reduced,collisions};
```
