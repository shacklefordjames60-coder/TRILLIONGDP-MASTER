# JShackleford CMIE — determinant valuation does not certify integrality in an exact U(2) example

Use the [standalone three-class Hecke block](RALLIS-SPLIT-EXPLICIT-U2-CLOSED-BLOCK.md) at the split place above 5. Specialize the two-weight split spherical series at U=V=1/25 (ambient weight parameter M=4 and unit phase in the two-weight normalization). This is an exact specialization of the local weighted series on an explicit principal-level group; it need not come from the marked global theta-lift data.

On this block T_1=2J_3 and the central T_2=I. Put E(U)=I−UT_1+5U²I. By the [split norm formula](RALLIS-SPLIT-ONE-POLYNOMIAL-NORM.md) the series acts by (1−UV)(1−5UV) divided by E(U)E(V) on the two eigenspaces. At U=V=1/25, E has eigenvalues 96/125 on constants and 126/125 on the sum-zero subspace. The weighted series therefore has eigenvalues 403/240 and 6448/6615, with multiplicities 1 and 2. Its determinant is 1047213232/656373375.

At the coefficient prime 2 the two eigenvalue valuations are −4 and +4, and the determinant valuation is +4. Both projectors J_3/3 and I−J_3/3 are integral over Z_2, so the class-coordinate lattice decomposes as the constant and sum-zero lattices. Hence the invariant-factor valuations are exactly (−4,+4,+4). The series does not preserve that lattice despite its determinant having positive valuation. This exhibits an actual split spherical case where a determinant-only condition cannot replace the full integrality test. It does not establish a defect in the project's marked operator.

## Independent coefficient comparison

For the rank-two lattice tree, vertices at relative distance d are the radial Cartan shell for the diagonal powers with difference d, since the center is trivial on this block. Write its operator as A_d. Multiplication by the distance-one shell gives A_0=I, A_1=T_1, A_2=T_1²−(q+1)I, and A_d=T_1 A_(d−1)−q A_(d−2) for d≥3: at positive distance there is one edge toward the base and q away, and there are q+1 initial edges at distance zero. This computes the shell values independently of the rational formula.

Directly enumerate pairs of Cartan powers a≥b contributing to separate positive and negative degrees U,V, applying the shell recurrence at the eigenvalues 6 and 0. After multiplying by the proposed two denominator polynomials, all 578 coefficients through bidegree (16,16) matched the numerator. The finite check cross-checks the normalization; the exact evaluation follows from the proven rational expression. The actual Riemann target pairing, benchmark bound, and independent-proof status have not changed.

```js
console.log((() => {
const q=5n,N=16;
const mul=(a,b)=>{const z=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]+=a[i]*b[j];return z;};
let checks=0;
for(const t of [6n,0n]){
 const A=[1n,t,t*t-(q+1n)];
 for(let d=3;d<=2*N;d++)A[d]=t*A[d-1]-q*A[d-2];
 const C=Array.from({length:N+1},()=>Array(N+1).fill(0n));
 for(let i=-N;i<=N;i++)for(let j=-N;j<=i;j++){
  const k=Math.max(i,0)+Math.max(j,0),l=Math.max(-i,0)+Math.max(-j,0);
  if(k<=N&&l<=N)C[k][l]+=A[i-j];
 }
 const E=[1n,-t,q],P=mul([1n,-1n],[1n,-q]);
 for(let k=0;k<=N;k++)for(let l=0;l<=N;l++){
  let z=0n;
  for(let i=0;i<=Math.min(2,k);i++)for(let j=0;j<=Math.min(2,l);j++)z+=E[i]*E[j]*C[k-i][l-j];
  if(z!==(k===l&&k<P.length?P[k]:0n))throw Error('coefficient mismatch');
  checks++;
 }
}
const gcd=(a,b)=>b?gcd(b,a%b):a;
function simp(a,b){let g=gcd(a,b);return [a/g,b/g];}
const f=simp(624n*124n,5n*96n**2n),g=simp(624n*124n,5n*126n**2n);
const d=simp(f[0]*g[0]**2n,f[1]*g[1]**2n);
const v=a=>{let k=0;while(a%2n===0n){a/=2n;k++;}return k;};
const val=([n,d])=>v(n)-v(d);
return {checks,eigenvalues:[f,g].map(a=>a.map(String).join('/')),det:d.map(String).join('/'),vals:[val(f),val(g),val(d)]};
})());
```
