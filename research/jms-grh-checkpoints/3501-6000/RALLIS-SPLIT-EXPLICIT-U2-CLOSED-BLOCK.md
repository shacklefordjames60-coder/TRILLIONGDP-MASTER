# JShackleford CMIE — close the three-class Hecke block in the standalone U(2) example

Continue the [standalone definite Gaussian example](RALLIS-SPLIT-EXPLICIT-U2-ROW-AND-MOMENT.md) at split place above 5 and principal level at 3. The three classes reached from the identity are a closed component for this split Hecke operator. No assertion is made that other components do not exist. This is not the marked principal-level block in the Riemann project.

## Exhaustive depth-two transport

Use representatives I, H_1 and H_2 for the three classes, with the local bases H_j defined in the preceding checkpoint. Since the form action uses right translation, the two additional rows have neighbor representatives H_1 H_j and H_2 H_j, six each, with j ranging over the six lines. Their lattice indices at w are 25. The local representative at the conjugate place is determined by unitary embedding, as before.

For any source/destination among these representatives with indices 5^k and 5^l, k,l≤2, a transporter has entries in (1/25) Z[i] by comparing the two lattices at w and their inverse-transpose lattices at the conjugate place. Write γ=A/25, check A*A=625I, and require A≡25I modulo (3). For target lattice basis X (index 5^k) and input Y (index 5^l), check that adj(X)AY is divisible by 25·5^k at w, and that v_w(det A)=4+k−l. These conditions say X⁻¹γY is integral with unit determinant. The test needs determinant residues modulo 5^7 and matrix residues modulo 5^4; the fixed Hensel root and bounds supply both. Away from 5, invertible integrality follows from the unitary equations, with the extra level condition already checked at 3.

The verifier found 6,248 norm columns, 401 level-compatible unitary matrices, and made 44,145 local transporter checks across the 15 representatives (three base and twelve new). Each representative had exactly one transporter to itself and each compatible ordered pair exactly one witness. The 15 representatives fall into the same three classes. Both new outgoing rows are (2,2,2), as is the previously verified identity row.

## Exact determinant on this component

On the trivial-weight three-class component T_1=2J_3, where J_3 is the matrix of all ones. T_2 is the central scalar shift and acts as the identity, as shown in the preceding checkpoint. The normalized Hecke evaluation is therefore

    E(U) = (1+5U²) I_3 − 2U J_3,
    det E(U) = (1−6U+5U²)(1+5U²)².

The first factor is the eigenvalue on constants; the squared factor is the contribution of the two-dimensional sum-zero subspace. Thus there is a complete concrete Hecke-polynomial determinant in this standalone example, not just a first-row or asymptotic test. The polynomial variable remains unspecialized: this does not supply the marked project phase or its true determinant. No new Riemann benchmark bound or independent proof.

```js
console.log((() => {
const m=(x,p)=>((x%p)+p)%p;
const add=([a,b],[c,d])=>[a+c,b+d], mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c], neg=([a,b])=>[-a,-b], bar=([a,b])=>[a,-b],n=([a,b])=>a*a+b*b;
let root=3;for(let p=5;p<78125;p*=5){const a=Array.from({length:5},(_,i)=>root+p*i).filter(x=>m(x*x+1,5*p)===0);if(a.length!==1)throw Error('root');root=a[0];}
const ev=([a,b],p)=>m(a+root*b,p);
const N=25;
const group=Array.from({length:N*N+1},()=>[]);for(let a=-N;a<=N;a++)for(let b=-N;b<=N;b++)if(a*a+b*b<=N*N)group[a*a+b*b].push([a,b]);
const cols=[];for(let a=0;a<=N*N;a++)for(const x of group[a])for(const y of group[N*N-a])cols.push([x,y]);
const mod3=(z,a)=>m(z[0]-a,3)===0&&z[1]%3===0;
const H=Array.from({length:6},(_,j)=>j===5?[5,0,0,1]:[1,0,j,5]);
const M=(A,B)=>[A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3]];
const adj=([a,b,c,d])=>[d,-b,-c,a];const rows=[H[1],H[2]];
const targets=[[1,0,0,1],...rows], ns=[0,1,1];
for(const A of rows)for(const B of H){targets.push(M(A,B));ns.push(2);}
const W=Array.from({length:targets.length},()=>Array(targets.length).fill(0));
let congruent=0,tests=0;
for(const [a,c] of cols){if(!mod3(a,N)||!mod3(c,0))continue;
for(const [b,d] of cols){
 if(!mod3(b,0)||!mod3(d,N)||add(mul(bar(a),b),mul(bar(c),d)).some(Boolean))continue;
 congruent++;const D=add(mul(a,d),neg(mul(b,c)));let r=ev(D,78125),s=0;while(r&&r%5===0){s++;r/=5;}if(!r)continue;
 const A=[a,b,c,d].map(z=>ev(z,625));
 for(let i=0;i<targets.length;i++)for(let j=0;j<targets.length;j++){
  if(s!==4+ns[i]-ns[j])continue;
  const k=N*5**ns[i];tests++;
  if(M(M(adj(targets[i]),A),targets[j]).every(z=>z%k===0))W[i][j]++;
 }
}}
for(let i=0;i<W.length;i++)for(let j=0;j<W.length;j++)if(W[i][j]!==W[j][i]||W[i][i]!==1||W[i][j]>1)throw Error('invalid transporter table');
const reps=[];for(let i=0;i<W.length;i++)if(!reps.some(j=>W[i][j]))reps.push(i);
const groups=reps.map(i=>W[i].flatMap((n,j)=>n?[j]:[]));
const row=(s)=>groups.map(g=>g.filter(i=>s<=i&&i<s+6).length);
const weights=[[2,2,2],row(3),row(9)];
if(weights.some(r=>r.some(x=>x!==2)))throw Error('unexpected row');
return {columns:cols.length,congruent,tests,groups,weights};
})());
```
