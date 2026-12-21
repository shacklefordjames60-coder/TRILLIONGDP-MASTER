# JShackleford–Miles checkpoint: prune Weyl Fock entries by factorial valuations

Status: source-grounded arithmetic lemma and exact model replay only. No genuine principal-level pairing, measured native speedup, new Hecke bound, or independent RH proof.

Source at pinned ref: [Basic.lean, lines 85–119](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/GLn/SchurModule/Basic.lean#L85-L119) defines Fock monomial factorial weights and products of minors on the first h columns. [GramMatrix.lean, lines 156–185](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/GLn/SchurModule/GramMatrix.lean#L156-L185) identifies Q H = hk I for the integral Weyl Gram Q and Fock H. This checkpoint uses that upstream result rather than re-proving it.

At one place, for equal row-content signatures, every matching exponent matrix A has fixed row totals m_i and column totals n_j. The latter come from shape alone: column j occurs once in each determinant of height > j (zero-based j). Every variable in a common monomial lies in the intersection S of the two unions of variable positions in their minors; this is a safe superset, not a claim of exact polynomial support.

For a rational prime p and q=p^e, put K_ij(q)=min(m_i,n_j,q-1) on S and zero off S. Since the remainder of A_ij modulo q is at most K_ij(q), the total of floor(A_ij/q) along row i is at least max(0, ceil((m_i-sum_j K_ij(q))/q)). The column statement exchanges i and j. Let r_q and c_q be the corresponding sums of nonnegative lower bounds. The row and column sums bound the same quantity, so take max(r_q,c_q), never their sum. Summing these maxima over q and using Legendre's factorial identity gives B <= v_p(product_ij A_ij!). Only q up to the total degree are needed.

Each integer coefficient product preserves this divisibility, and summation cannot remove it. Therefore p^B divides the local Fock pairing even if cancellation prevents an exact value. Disjoint place variables allow summing these local exponents for the product pairing; hk contributes its own valuation to R=hk H. If the resulting bound reaches cap C, that entry of R may be set to zero modulo p^C without expanding the minors. This does not mean exact zero or prove any total operator estimate. If only H is being reduced, do not add the hook valuation. No native margins, matching class representatives, or contraction coverage are asserted.

Replay: 125,000 exact term checks and 13,500 exact integer pairings of small minor products. In 2,992 of those pairings the combined test improves the row-only bound; 8,425 certify zero modulo p^4 and match direct arithmetic. In 540 term fixtures, taking the maximum at each scale beats choosing the better aggregate row or column bound. Counts are fixture counts, not performance estimates for the mathematical target.

Paste into a JavaScript runtime to replay (wrap this body in a function):

```js
function lower(rows, cols, support, p) {
  const D=rows.reduce((a,b)=>a+b,0);
  let R=0,C=0,B=0;
  for(let q=p;q<=D;q*=p){
    let r=0,c=0;
    const caps=rows.map((m,i)=>cols.map((n,j)=>support[i][j]?Math.min(m,n,q-1):0));
    for(let i=0;i<rows.length;i++)r+=Math.max(0,Math.ceil((rows[i]-caps[i].reduce((a,b)=>a+b,0))/q));
    for(let j=0;j<cols.length;j++)c+=Math.max(0,Math.ceil((cols[j]-caps.reduce((a,row)=>a+row[j],0))/q));
    R+=r; C+=c; B+=Math.max(r,c);
  }
  return {R,C,B};
}
function vp(n,p){p=BigInt(p);let v=0;while(n%p===0n){n/=p;v++;}return v;}
function fact(n){let f=1n;for(let i=2;i<=n;i++)f*=BigInt(i);return f;}
const all=[[true,true],[true,true]], ps=[2,3,5,7];
let matrices=0, polys=0, strict=0, zeroAt4=0, mixed=0, sharpExample=null;
for(let n=0;n<15625;n++){
  let t=n;
  const xs=Array.from({length:6},()=>{const x=t%5;t=Math.floor(t/5);return x;});
  const rows=[xs[0]+xs[1]+xs[2],xs[3]+xs[4]+xs[5]],cols=[xs[0]+xs[3],xs[1]+xs[4],xs[2]+xs[5]];
  for(const p of ps){
    const exact=vp(xs.reduce((a,x)=>a*fact(x),1n),p);
    for(const mask of [[[true,true,true],[true,true,true]],[xs.slice(0,3).map(Boolean),xs.slice(3).map(Boolean)]]){
      const {B,R,C}=lower(rows,cols,mask,p);if(B>exact)throw Error("term");
      if(B>Math.max(R,C))mixed++;
      matrices++;
    }
  }
}
for(let n=0;n<=14;n++)for(let a=0;a<=14;a++)for(let b=0;b<=14;b++){
  // f=x11^a x21^b (x11*x22-x12*x21)^n, paired with itself.
  let H=0n;
  for(let j=0;j<=n;j++){
    const bin=fact(n)/(fact(j)*fact(n-j));
    H+=bin*bin*fact(a+n-j)*fact(j)*fact(b+j)*fact(n-j);
  }
  for(const p of ps){
    const {B,R,C}=lower([a+n,b+n],[a+b+n,n],all,p);
    const v=vp(H,p);if(B>v)throw Error("Fock");
    if(B>R)strict++;
    if(B>=4){if(H%(BigInt(p)**4n)!==0n)throw Error("cap");zeroAt4++;}
    if(n===2&&a===4&&b===4&&p===2)sharpExample={R,C,B,v};
    polys++;
  }
}
return {matrices,polys,strict,zeroAt4,mixed,sharpExample};
```
