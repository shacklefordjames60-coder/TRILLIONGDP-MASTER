# JShackleford CMIE — Gram-free denominator test using complementary Hecke operators

The [Smith threshold test](RALLIS-SPLIT-SMITH-THRESHOLD-CERTIFICATE.md) uses the full operator, not only its determinant. It appeared to require a Gram matrix to take the adjoint in an arbitrary basis. For the split spherical factor the complementary Hecke identity removes that requirement, subject to a common block and lattice basis.

Let T_i be the pinned split Hecke generators for i=0,…,r (T_0=I). Let Z=T_r, the action of the central uniformizer. On a unitary spherical block, the adjoint is the indicator of the inverse double coset, and the pinned [complementary Hecke identity](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/Weil/Unramified/HeckeGL.lean#L525-L552) gives T_i†=Z⁻¹ T_(r−i). This can compute the true adjoint's matrix even in a nonorthonormal basis. Write

    E = Σ_i (−τ)^i q^(i(i−1)/2) T_i,
    B = Σ_i (−conjugate(τ))^i q^(i(i−1)/2) T_(r−i).

Then E†=Z⁻¹ B directly. Equivalently B=(−conjugate(τ))^r q^(r(r−1)/2) E(q^(1−r)/conjugate(τ)), using E as a polynomial. No coefficient division or inversion of Z is necessary to form B from the first expression. With the [split unitary norm formula](RALLIS-SPLIT-ONE-POLYNOMIAL-NORM.md) on the same block,

    F = C(E†E)^−1 = C(BE)^−1 Z.

Thus the denominator test can use the matrices of T_i and both phases in the lattice basis. It does not require individual eigenvectors or Petersson Gram values. The common invariant block, valid normalization, both phase precisions, and actual lattice basis still have to be established. This concerns the split local factor, not the whole global operator.

If Z is an integral lattice automorphism, the earlier scalar Smith threshold applies directly to BE. If that is not known, do not silently drop Z. Choose s so A=π^s BE is integral and ask whether the matrix equation A X=π^s C Z has an integral solution column by column. If the scaled right side is not integral, no such solution exists. Otherwise the reduction modulo π^N is enough to decide whenever N is at least the largest Smith exponent of A: necessity is immediate, and sufficiency holds because π^N times the lattice is contained in the image of A. Lifting a modular solution leaves an error in that image, which can be corrected integrally. Without the exponent bound, modular failure still rules out integrality, but modular success need not certify it. None of these claims allows replacing complex conjugation by an identity at primes it exchanges.

For the explicit three-class example Z=I and E†=E, so this gives exactly the previous full integrality result without knowing a Gram matrix. The script checks the image-lifting criterion on 864 right-hand sides at primes 2, 3 and 5, including 224 positive and 640 negative decisions, against an independent exact diagonal criterion. It is not a replay of the source proof or a test on the marked project pairing. The project bound and independent-proof status remain unchanged.

```js
console.log((() => {
const m=(x,p)=>((x%p)+p)%p;let checks=0,positive=0,negative=0;
for(const p of [2,3,5])for(let e=0;e<3;e++)for(let f=0;f<24;f++){
 const d=[p**e,p**((f+e)%3)],N=Math.max(e,(f+e)%3)+1,M=p**N,u=f%5-2,v=(3*f)%7-3;
 const A=[[d[0],d[0]*v],[u*d[0],u*d[0]*v+d[1]]];
 const image=new Set;
 for(let a=0;a<M;a++)for(let b=0;b<M;b++)image.add(m(A[0][0]*a+A[0][1]*b,M)+":"+m(A[1][0]*a+A[1][1]*b,M));
 for(let j=0;j<4;j++){
  const y0=(f+j)*(j+1),y1=(7*f+3*j)*j+1;
  const b0=y0+M*(j-2),b1=u*y0+y1-M*f;
  const want=(b0%d[0]===0)&&(b1-u*b0)%d[1]===0;
  const got=image.has(m(b0,M)+":"+m(b1,M));
  if(want!==got)throw Error('lift check mismatch');
  checks++;if(want)positive++;else negative++;
 }
}
return {checks,positive,negative};
})());
```
