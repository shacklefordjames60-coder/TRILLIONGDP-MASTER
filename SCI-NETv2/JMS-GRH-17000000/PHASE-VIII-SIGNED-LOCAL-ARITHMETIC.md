# JMS-GRH-17000000: JShackleford Phase VIII arithmetic checkpoint

Parent: `3897230191e728d06339fe6263fedfe65f64f00b`.
Status: **LOCAL_ARITHMETIC_CHECKED / UNIFORM_THETA_BOUND_NOT_ESTABLISHED**.
No new prime-count endpoint, global RH proof, or Lean certification.

## JS-PVC-001 / JS-RVC-001: exact signed local terms

Let P be the terminal pairing matrix in the two **fixed** integral bases at one place, and normalize v(p)=1. Let s_1 <= ... <= s_r be its local elementary-divisor valuations. The minimum valuation of an n-minor is s_1+...+s_n (n <= r). Indeed, integral invertible row and column changes preserve the determinantal ideals by Cauchy–Binet applied in both directions. Over a discrete valuation ring the diagonal invariant factors generate these ideals. For rational entries one can also find the diagonal iteratively by choosing a nonzero entry of least valuation: the pivot divides every entry in the local ring, so clearing its row and column uses integral invertible operations. Scaling all entries to be integral first and subtracting the valuation of the clearing factor from each exponent gives the same answer. Rank below n must be rejected as missing evidence, not booked as zero cost.

In [Holtz, §5, eq. (12) and condition (A)](https://arxiv.org/html/2612.03144v1#S5), the logarithm of the largest p-adic n-minor is **minus** (s_1+...+s_n) log p. With the paper's conventions the signed term per column, before the place average, is

    log(p) * [ 2 sum_i e_(i,nu) - (s_1+...+s_n)/n ].

The e's are minus valuations of projected rank-one test pairings. They must come from the same twist as the terminal pairing. Finite-place signs cannot be removed without changing the target inequality; integral unimodular basis changes preserve the minor term, but arbitrary rescalings of the lattices do not.

## JS-CMD-001: exact quadratic trace-pairing fixture

Take the admissible d=9239 and K=Q(sqrt(-d)). Put w=(1+sqrt(-d))/2, so O_K=Z[w], and consider the order Z+f O_K. On the basis (1,f w), the pairing Tr(u conjugate(v)) has matrix

    [[2, f], [f, f^2 (1+d)/2]],  determinant d f^2.

For f=1 it is unimodular at every p != d. For odd p the first elementary valuation is zero (2 is a unit); the second is v_p(d)+2v_p(f). For p=2 and f odd both are zero. For p=2 and f even they are 1 and 2v_2(f)-1. This is an exact quadratic-order comparison. The conductor suborder is not the ambient saturated lattice when f>1, and its increased determinant does not establish gain for the actual theta lifts.

## JS-ILD-001: why separate successful twists are insufficient

For one integral list (a_g) on a finite abelian group of order prime to p, Fourier inversion over a local ring containing the character values shows that at least one twisted sum is a unit if at least one a_g is a unit. Otherwise all inverse Fourier coefficients would belong to the maximal ideal. That argument does not give a common good twist for two lists. On C2 at p=3, the lists (1,1) and (1,-1) transform to (2,0) and (0,2). Both have an individually good twist, and neither twist works for both. This is a counterexample to the inference, not to Holtz's proposed bound or to the published formal proof. [Rubinstein's outline, §14, items 5–6](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf#page=48) distinguishes the relative twisted L-value estimate from the separate control of projection denominators. Neither is supplied by this fixture.

## JS-GAB-004 / JS-RHP-002: exact remaining proof obligation

Phase VII's rounding and full-rank Gram bound are valid under their stated assumptions. They do not construct the arithmetic matrix. For example, X=c I and D=1 meet prescribed scalar divisibility exactly but merely put the requested bound back into the unknown determinant estimate: log det(X^T X)=2r log c. After saturation, the normalized Gram determinant is 1. No independent upper bound for the original prime statistic is gained.

For the signed route, use a choice of one list, twists and tests at each x=j^4 that does not depend on the terminal T. Positive rank gives a well-defined minor calculation; it does not give the rank needed by Rubinstein's separate Theorem C and does not prove the finite-place inequality. With F and the other parameters as in Holtz, a per-scale bound R_n <= C n F would suffice: F/(maB_0) is at most a constant times x^(-1/2+5 alpha), and multiplication by 4j^3 then gives O(j^(1+20 alpha)). Summation gives the required O(T^(2+20 alpha)). The signed average itself suffices and can be weaker than this pointwise condition. What is missing is a joint choice on **genuine** terminal lattices with the required denominator and signed pairing control across all scales, for the admissible-prime population in the cited criterion. A single CM field or complete residue-period calculation does not supply those quantifiers.

Next research gate: identify the actual projection/denominator and relative-L-value statements used in the compact Lean development, track their quantifiers and common subspace, and mark them as upstream inputs unless independently derived. A test at one good place cannot justify extending that result to exceptional places or all scales.

## Executed exact arithmetic

Output: `{"comparisons":1056,"invariance":288,"rankDeficientMinors":96,"orderTests":36,"sameTwistObstruction":true}`. Rank-deficient minors are included in the comparison count. These are rational synthetic tests and exact quadratic-order fixtures, not a run of the real theta tower. To replay, save the JavaScript block as `phase-viii.js` and run `node phase-viii.js`.

```javascript
"use strict";
// Phase VIII: exact rational local-minor tests. No theta-lift data.
function assert(x, message) { if (!x) throw new Error(message); }
function gcd(a,b) { a=a<0n?-a:a; b=b<0n?-b:b; while(b) [a,b]=[b,a%b]; return a; }
function q(a,b=1n) { assert(b!==0n,"zero denominator"); const g=gcd(a,b)*(b<0n?-1n:1n); return [a/g,b/g]; }
const sub=(x,y)=>q(x[0]*y[1]-y[0]*x[1],x[1]*y[1]);
const mul=(x,y)=>q(x[0]*y[0],x[1]*y[1]);
const div=(x,y)=>q(x[0]*y[1],x[1]*y[0]);
function v(x,p) { if(x===0n)return Infinity; let n=0; while(x%p===0n){x/=p;n++;} return n; }
const val=(x,p)=>v(x[0],p)-v(x[1],p);
function localExponents(A,p) {
  const a=A.map(row=>row.slice()), out=[];
  for(let k=0;k<Math.min(a.length,a[0].length);k++) {
    let z=Infinity,i0=k,j0=k;
    for(let i=k;i<a.length;i++) for(let j=k;j<a[0].length;j++) {
      const t=val(a[i][j],p); if(t<z){z=t;i0=i;j0=j;}
    }
    if(!Number.isFinite(z)) break;
    [a[k],a[i0]]=[a[i0],a[k]];
    for(const row of a) [row[k],row[j0]]=[row[j0],row[k]];
    out.push(z);
    for(let i=k+1;i<a.length;i++) for(let j=k+1;j<a[0].length;j++)
      a[i][j]=sub(a[i][j],mul(div(a[i][k],a[k][k]),a[k][j]));
  }
  return out;
}
function comb(n,k,i=0) {
  return k===0?[[]]:Array.from({length:Math.max(0,n-i-k+1)},(_,j)=>i+j)
    .flatMap(j=>comb(n,k-1,j+1).map(t=>[j,...t]));
}
function det(A) {
  if(!A.length)return q(1n);
  let s=q(0n);
  for(let j=0;j<A.length;j++){
    const t=mul(A[0][j],det(A.slice(1).map(r=>r.filter((_,i)=>i!==j))));
    s=sub(s,mul(q(j%2?1n:-1n),t));
  }
  return s;
}
const primes=[2n,3n,5n,7n,11n,9239n];
const minMinor=(A,p,n)=>Math.min(...comb(A.length,n).flatMap(I=>comb(A[0].length,n)
  .map(J=>val(det(I.map(i=>J.map(j=>A[i][j]))),p))));
let seed=19781, comparisons=0, invariance=0, rankRejections=0, orderTests=0;
const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0; return BigInt((seed>>>8)%31-15);};
for(let i=0;i<48;i++) {
  const A=Array.from({length:3+i%3},()=>Array.from({length:4},()=>q(rnd(),1n+BigInt(i%7))));
  if(i%6===0)A[0]=A[0].map(()=>q(0n));
  if(i%8===0)for(const row of A){row[2]=row[0];row[3]=row[1];}
  for(const p of primes) {
    const e=localExponents(A,p), B=A.map(r=>r.slice());
    B[1]=B[1].map((a,j)=>sub(a,mul(q(3n),B[0][j])));
    for(const row of B)row[2]=sub(row[2],mul(q(5n),row[0]));
    assert(JSON.stringify(e)===JSON.stringify(localExponents(B,p)),"basis invariance");
    invariance++;
    for(let n=1;n<=Math.min(A.length,4);n++) {
      const pred=n>e.length?Infinity:e.slice(0,n).reduce((a,b)=>a+b,0);
      assert(pred===minMinor(A,p,n),"exhaustive minor mismatch");
      if(pred===Infinity)rankRejections++;
      comparisons++;
    }
  }
}
// d=9239 is prime, and -d is a fundamental quadratic discriminant.
for(let i=2n;i*i<=9239n;i++)assert(9239n%i!==0n,"d composite");
assert(9239n%18480n===9239n && (-9239n-1n)%4n===0n,"bad d");
for(const f of [1n,2n,4n,6n,35n,9239n])for(const p of primes){
  const M=[[q(2n),q(f)],[q(f),q(f*f*4620n)]];
  const e=localExponents(M,p), first=p===2n&&f%2n===0n?1:0;
  assert(e[0]===first && e[0]+e[1]===v(9239n*f*f,p),"trace order mismatch");
  orderTests++;
}
// C2 character rows; no same twist is a unit for both lists at p=3.
const left=[1n,1n], right=[1n,-1n];
const transform=(a)=>[a[0]+a[1],a[0]-a[1]];
const L=transform(left), R=transform(right);
assert(L.some(x=>v(x,3n)===0) && R.some(x=>v(x,3n)===0) &&
  !L.some((x,i)=>v(x,3n)===0 && v(R[i],3n)===0),"same-twist counterexample");
console.log(JSON.stringify({comparisons,invariance,rankDeficientMinors:rankRejections,orderTests,sameTwistObstruction:true}));
```
