# JShackleford CMIE — complete neighbor row and second moment in the standalone U(2) case

Continue the [explicit Gaussian principal-level example](RALLIS-SPLIT-EXPLICIT-U2-HECKE-ENTRY.md), not the marked Riemann-project pairing. The six split neighbors fall into three global classes:

    {0,∞}   identity class
    {1,4}   another class
    {2,3}   a third class.

Thus the full outgoing Hecke row has weights (2,2,2) on its three destinations. This is one row, not a classification of all global classes. The second return moment is 12 in the same normalization.

## Exhaustive global equivalence check

For line of slope j over F_5 use the local lattice basis H_j=[[1,0],[j,5]], and for ∞ use H_∞=diag(5,1). This just chooses bases for the preimages of the six lines. Treat these as split-place lattice representatives, identity away from the two places above 5. A rational unitary transporter from j to i must take H_j O_w² onto H_i O_w² at w. Its entries have valuations at least −1 at both split places because the two lattices each lie between 5O² and O², and it is integral away from 5. Thus γ=A/5 as before, with A*A=25 I and A≡5I mod (3). Enumerate the global unitary candidates by the exact norm-column search.

At w, det(γ) must be a unit since both H_j and H_i have the same determinant valuation. Test v_w(det A)=2 modulo 125. Then H_i⁻¹(A/5)H_j is integral exactly when adj(H_i) A H_j≡0 mod 25 at w. With unit determinant it is automatically invertible integral. The conjugate split condition follows from unitarity; other places are integral and the level at 3 is checked. These are necessary and sufficient checks, not a heuristic clustering. There are 13 global candidates after the level check, seven with the needed unit determinant at w, and 12 successful ordered pairs in the 6×6 transition check. Each successful ordered pair has exactly one witness. The class (0,∞) was identified as identity in the preceding checkpoint.

## Exact second moment

All class stabilizers for this level are trivial: each stabilizer is finite by definiteness and finite local denominator bounds, and embeds at the place above 3 into the principal congruence subgroup I+3 Mat_2(O_3), which is torsion-free. For the latter, if g−I has minimum entry valuation a≥1, then g^3−I has minimum valuation a+1 by the binomial formula, while raising to a power prime to 3 preserves a. Thus a nonidentity element cannot have finite order.

Every class has equal weight in the inner product. The adjoint of the indicator Hecke operator is the inverse double coset. For rank two that is the original double coset shifted by the inverse local uniformizer scalar. This scalar acts trivially on the global class set: the central rational element (-4+3i)/5 has valuation one at w, inverse valuation at its conjugate, and is a unit at other places and I mod 3; it differs from the chosen local scalar idele by a central level element. Consequently the Hecke operator is self-adjoint here. Its second diagonal return is the norm square of the row in the unit-class-weight normalization, 2²+2²+2²=12. The first two moments show that the identity class vector is not an eigenvector. In particular 2 is not an eigenvalue inference from the single diagonal entry.

No marked class representative, project pairing, new Riemann benchmark bound, or independent proof is established.

```js
console.log((() => {
const m=(x,p)=>((x%p)+p)%p;
const add=([a,b],[c,d])=>[a+c,b+d], mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c], neg=([a,b])=>[-a,-b], bar=([a,b])=>[a,-b],n=([a,b])=>a*a+b*b;
let root=3;for(let p=5;p<625;p*=5){const a=Array.from({length:5},(_,i)=>root+p*i).filter(x=>m(x*x+1,5*p)===0);if(a.length!==1)throw Error('root');root=a[0];}
const ev=([a,b],p)=>m(a+root*b,p);
const es=[];for(let a=-5;a<=5;a++)for(let b=-5;b<=5;b++)if(a*a+b*b<=25)es.push([a,b]);
const cols=[];for(const a of es)for(const b of es)if(n(a)+n(b)===25)cols.push([a,b]);
const mod3=(z,a)=>m(z[0]-a,3)===0&&z[1]%3===0;
const H=Array.from({length:6},(_,j)=>j===5?[5,0,0,1]:[1,0,j,5]);
const M=(A,B)=>[A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3]];
const adj=([a,b,c,d])=>[d,-b,-c,a];
const found=Array.from({length:6},()=>Array.from({length:6},()=>[]));let inspected=0,detUnit=0;
for(const [a,c] of cols)for(const [b,d] of cols){
 if(add(mul(bar(a),b),mul(bar(c),d)).some(Boolean))continue;
 if(!mod3(a,5)||!mod3(d,5)||!mod3(b,0)||!mod3(c,0))continue;inspected++;
 const D=add(mul(a,d),neg(mul(b,c))),r=ev(D,125);
 if(!r||r%25)continue;
 detUnit++;
 const A=[a,b,c,d].map(z=>ev(z,25));
 for(let i=0;i<6;i++)for(let j=0;j<6;j++){
  if(M(M(adj(H[i]),A),H[j]).every(z=>z%25===0))found[i][j].push([a,b,c,d]);
 }
}
const nFound=found.map(r=>r.map(x=>x.length));const reps=[];for(let i=0;i<6;i++)if(!reps.some(j=>nFound[i][j]))reps.push(i);
return {inspected,detUnit,root,nFound,classes:reps.map(i=>Array.from({length:6},(_,j)=>j).filter(j=>nFound[i][j])),between:[found[0][5],found[1][4],found[2][3]]};
})());
```
