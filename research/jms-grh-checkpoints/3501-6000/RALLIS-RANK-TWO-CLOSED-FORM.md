# JShackleford CMIE — rank-two split Rallis factor in closed form

This sharpens the [bounded-numerator checkpoint](RALLIS-INTEGRAL-BOUNDED-NUMERATOR.md) when the split GL rank is exactly two. It is a formal identity in the calibrated Satake variables, not an evaluation of the project’s principal-level pairing.

Let the reciprocal roots be a,b, set S=a+b, P=ab, t=q⁻¹, and put x=U, y=qV/P. Then the formal split factor is

    F(U,V) = (1−qUV)(1−UV)
      / [(1−SU+PU²)(1−qSV/P+q²V²/P)].

Thus the two central degree-two geometric factors in the prior cone denominator cancel identically. Each surviving quadratic is determined by the two coefficients of the local Hecke polynomial; the individual roots are not required.

## Proof

Work first over the rational function field with a≠b, and write K_a=(a−tb)/(a−b), K_b=(b−ta)/(b−a). For the nonnegative Cartan cone, write (m,n)=(n+d,n). The d=0 ray contributes 1/(1−tP x²). Including d>0 multiplies this by 1+K_a ax/(1−ax)+K_b bx/(1−bx)=(1−tP x²)/[(1−ax)(1−bx)]. The negative cone, including zero, similarly gives 1/[(1−ay)(1−by)] by replacing the pair with (−n,−m) and moving the calibrated q factor into y. Both cones include (0,0) so subtract one.

The remaining pairs have m>0>n. Their two geometric sums give
Σ_{c∈{a,b}} K_c c²xy/[(1−cx)(1−cy)].
Over the common denominator X Y with X=1−Sx+Px² and Y=1−Sy+Py², the numerator is
X+Y−XY+xy Σ_{c} K_c c²(1−(P/c)x)(1−(P/c)y).
Use Σ K_c=1+t, Σ K_c c=S, and Σ K_c c²=S²−(1+t)P to obtain (1−Pxy)(1−tPxy). Substituting x and y proves the stated formula. Both sides have integral symmetric Laurent coefficients in the roots (with q inverted before specialization), so the identity holds for repeated nonzero roots as well, by polynomial coefficient comparison. Numerical or local-field specialization at a zero of the final denominator still requires an evaluation or cancellation argument.

For the pinned substitution U=τ and V=q^(−M)/τ the numerator is the scalar (1−q^(1−M))(1−q^(−M)), independent of the eigensystem. This does not give a local valuation without the actual Hecke coefficients and phase, nor does it establish that the intended case has GL rank two. No new bound or independent RH/GRH proof.

## Reproduction

The following tests independent coefficient enumeration over the field with 1009 elements for 128 parameter sets, including 32 repeated-root fixtures. It checks 10,368 coefficients (2,592 at repeated roots). These finite checks are a cross-check on the formal derivation, not a substitute for it.

```js
console.log((() => {
const p=1009, mod=x=>((x%p)+p)%p;
function pow(x,n){ if(n<0)return pow(pow(x,p-2),-n);let z=1;while(n){if(n%2)z=mod(z*x);x=mod(x*x);n=Math.floor(n/2)}return z}
let checks=0,repeated=0;
for(let f=0;f<128;f++){
 const a=1+17*f%1008,b=f%4===0?a:1+(29*f+67)%1008,q=2+13*f%1006,t=pow(q,-1),P=mod(a*b),S=mod(a+b);
 const C=Array.from({length:9},()=>Array(9).fill(0));
 for(let m=-8;m<=8;m++)for(let n=-8;n<=m;n++){
  const i=Math.max(m,0)+Math.max(n,0),j=Math.max(-m,0)+Math.max(-n,0);
  if(i>8||j>8)continue;
  const d=m-n;let h=1;
  if(d){h=mod(pow(a,d)+pow(b,d));for(let k=1;k<d;k++)h=mod(h+(1-t)*pow(a,d-k)*pow(b,k))}
  C[i][j]=mod(C[i][j]+h*pow(P,n)*pow(q,-n));
 }
 const A=[1,-S,P],B=[1,mod(-q*S*pow(P,-1)),mod(q*q*pow(P,-1))];
 for(let i=0;i<=8;i++)for(let j=0;j<=8;j++){
  let z=0;for(let k=0;k<=Math.min(2,i);k++)for(let l=0;l<=Math.min(2,j);l++)z=mod(z+A[k]*B[l]*C[i-k][j-l]);
  const expected=i===j?(i===0?1:i===1?mod(-q-1):i===2?q:0):0;
  if(z!==expected)throw Error(JSON.stringify({f,i,j,z,expected}));
  checks++;if(a===b)repeated++;
 }
}
return {checks,repeated,fixtures:128,field:1009};

})());
```
