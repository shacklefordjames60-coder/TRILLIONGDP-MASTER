# JShackleford CMIE — split denominator work only across integrally separated blocks

The [saturated probe fallback](RALLIS-SPLIT-SATURATED-MULTIPROBE.md) can work on smaller blocks without paying a hidden denominator cost **if the split is already integral**. Here is a checkable condition at a coefficient prime.

Let T preserve a DVR lattice L; suppose monic f,g have integral coefficients, f(T)g(T)=0, and their reductions are coprime. The resultant is a unit, so there are integral polynomials a,b with af+bg=1 (for example solve the bounded Bézout system with unit Sylvester determinant). Put P=b(T)g(T). Then

    P²=P,   f(T)P=0,   g(T)(I−P)=0,
    L = ker(f(T)|_L) ⊕ ker(g(T)|_L).

The polynomial identities prove idempotency and containment, and the Bézout relation proves P acts as identity on the first kernel and zero on the second. Both maps are integral. The same argument iterates on any pairwise coprime set of reduced cluster factors, and allows repeated roots **within** a cluster. A factorization of the reduced characteristic polynomial into coprime clusters may be lifted over a complete DVR and applied to the lifted characteristic polynomial, provided the actual reduced operator and factors are known.

Every F commuting with T preserves the two summands. Choose a basis of each summand; concatenating them gives an integral basis of L. The minimum entry valuation of F on L is therefore the minimum of its valuations on the nonzero blocks, with no extra loss at the boundary. This covers operators in a commuting Hecke algebra even if one generator does not generate the entire algebra.

If the reductions are not coprime, this argument gives **no** integral splitting. Such a cluster must be kept together or separated with a different verified generator. A finite residue factorization alone is not proof of an exact infinite-precision split unless the lifting/annihilation conditions are justified; polynomial checks modulo the required precision can instead certify the truncated calculation.

In the standalone block, J_3 has distinct reduced eigenvalues 0 and 3 when the coefficient prime is not 3, giving integral projections. At 3 its two eigenvalues reduce to the same root and the standard constant/sum-zero projections are indeed nonintegral. This is exactly the case where separate eigenvalue calculations missed the extra denominator.

The script checks 480 finite prime-power factor pairs (including repeated roots within both clusters), totaling 1,920 independent congruence and projector assertions. This does not supply the marked reduced Hecke matrix or its cluster factors. No new Riemann bound or independent proof.

```js
console.log((() => {
const m=(x,q)=>((x%q)+q)%q;
function mul(a,b,q){const z=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]=m(z[i+j]+a[i]*b[j],q);return z;}
const poly=(xs,q)=>xs.reduce((a,x)=>mul(a,[m(-x,q),1],q),[1]);
function rem(a,h,q){const z=[...a];for(let i=z.length-1;i>=h.length-1;i--){const d=z[i];for(let j=0;j<h.length;j++)z[i-h.length+1+j]=m(z[i-h.length+1+j]-d*h[j],q);}
 return Array.from({length:h.length-1},(_,i)=>z[i]||0);}
function solve(A,p,q){let d=A.length;for(let i=0;i<d;i++){let k=i;while(k<d&&A[k][i]%p===0)k++;if(k===d)throw Error('nonunit Sylvester pivot');[A[k],A[i]]=[A[i],A[k]];
 let u=1;while(u*A[i][i]%q!==1)u++;
 for(let j=i;j<=d;j++)A[i][j]=m(A[i][j]*u,q);
 for(let k=0;k<d;k++)if(k!==i){const v=A[k][i];for(let j=i;j<=d;j++)A[k][j]=m(A[k][j]-v*A[i][j],q);}}
 return A.map(r=>r[d]);}
let checks=0,cases=0;
for(const p of [2,3,5])for(let n=1;n<=4;n++)for(let k=1;k<=4;k++)for(let f=0;f<10;f++){
 const q=p**(1+f%4), a=poly(Array.from({length:n},(_,i)=>p*(f+i*i)),q),b=poly(Array.from({length:k},(_,i)=>1+p*(f+i*i)),q);
 const c=solve(Array.from({length:n+k},(_,i)=>[...Array.from({length:k},(_,j)=>a[i-j]||0),...Array.from({length:n},(_,j)=>b[i-j]||0),+(i===0)]),p,q);
 const P=mul(c.slice(k),b,q),h=mul(a,b,q);
 const expect=Array.from({length:n+k},(_,i)=>P[i]||0);
 const assert=(a,b)=>{if(a.join()!==b.join())throw Error('CRT mismatch');checks++;};
 assert(rem(P,a,q),Array.from({length:n},(_,i)=>+(i===0)));
 assert(rem(P,b,q),Array(k).fill(0));
 assert(rem(mul(P,P,q),h,q),expect);
 assert(rem(mul(P,a,q),h,q),Array(n+k).fill(0));
 cases++;
}
return {checks,cases};
})());
```
