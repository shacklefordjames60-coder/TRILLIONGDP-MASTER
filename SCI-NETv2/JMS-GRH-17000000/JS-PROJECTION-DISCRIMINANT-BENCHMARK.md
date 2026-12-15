# JShackleford CMIE — exact local projection denominator

Status: **restricted lattice lemma proved; genuine theta-lift application unresolved.** This neither imports an RH-equivalent estimate nor establishes one. No prime scan was run.

## 1. Bézout bound and exact obstruction

Let R be a DVR with uniformizer π and fraction field K. Let T be an integral endomorphism of a finite free R-lattice L and F,G monic with F(T)G(T)=0 and coprime over K. Choose U,V in R[X] with UF+VG=c=Res(F,G), up to sign, by the Sylvester adjugate identity (with the sign adjusted). Then P=V(T)G(T)/c is the projection onto ker F(T) along ker G(T): on the first it is the identity by the identity, and on the second it is zero. Put M=L∩ker F(T), N=L∩ker G(T). The map l↦Pl mod M is surjective onto PL/M and has kernel M⊕N. The least e≥0 with π^e P(L)⊂L is the largest Smith exponent of L/(M⊕N), taken as 0 for a zero quotient. It is bounded by v(c), but not generally equal to v(c) or to the length of the quotient.

## 2. An exact formula from the projected Gram matrix

Suppose instead that P is orthogonal for a nondegenerate symmetric K-bilinear form, integral on L, with nondegenerate restriction to its image V. Set M=L∩V. Write L# and M# for the dual lattices within their respective K-spaces. Then P(L#)=M#: the map is restriction of integral functionals, which is surjective since M is saturated and hence an R-direct summand of L. Nondegeneracy of the forms identifies restriction with projection. Thus P(L)⊂M# and π^a M#⊂P(L) whenever π^a L#⊂L. If L is unimodular then PL=M#, and the exact projection denominator exponent is the largest Smith exponent of the Gram matrix of M. In general, if s is that largest exponent and a is the smallest exponent with π^a L#⊂L, then max(0,s−a)≤e≤s. The lower inequality follows from π^a M#⊂PL and π^e PL⊂M. The upper follows from PL⊂M# and π^s M#⊂M. This is a fixed-lattice identity, not a claim for an arbitrary nonorthogonal projection.

## 3. Exact fixtures

For the standard pairing on R² and a primitive vector v=(z,w), the projector is vvᵀ/(z²+w²), and its exact local exponent is v_π(z²+w²). With v=(7,4) over Z_(5), the exponent is one although the ambient Gram determinant is one. Enlarge to R³ and set T=(65·vvᵀ/65)⊕[5]=vvᵀ⊕[5], with F=X−65 and G=X(X−5). The resultant has 5-adic exponent two (65·60), while the projection to span(v,0) still has exponent one. In the replay below the comparison instead targets the zero eigenline of vvᵀ⊕[p(z²+w²)], with F=X; its projector has the same exact denominator as the complementary line in R².

Replay: 528 primitive-pair/prime combinations checked using exact integers, including 108 nonintegral projectors; resultant exponent strictly overestimated all 528 in this deliberately constructed family. These are test fixtures, not theta-lift data.

```js
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a;}
function vp(n,p){if(!n)throw Error("zero");let v=0;while(n%p===0n){n/=p;v++}return v}
let cases=0, strict=0, nontrivial=0;
for(const p of [2n,3n,5n])
  for(let z=-8n;z<=8n;z++)
    for(let w=-8n;w<=8n;w++) {
      if(gcd(z,w)!==1n) continue;
      // L = Z_(p)^2; P = vv^t/(v^tv) onto the primitive line.
      const q=z*z+w*w, n=[z*z,z*w,w*w], e=vp(q,p);
      const actual=Math.max(...[q-n[0],n[1],q-n[2]].filter(Boolean).map(t=>vp(q/gcd(q,t),p)));
      if(actual!==e)throw Error("discriminant mismatch");
      if(actual)nontrivial++;
      // T=qP is integral, with nonzero eigenvalue q. Add a second
      // nonzero eigenvalue c on an orthogonal line, keeping P unchanged.
      const c=p*q, resultant=q*c;
      if(vp(resultant,p)>actual)strict++;
      cases++;
    }
const v=7n, w=4n, q=v*v+w*w, c=5n, p=5n;
const example={gram:String(q),denominatorExponent:vp(q,p),resultantExponent:vp(q*(q-c),p)};
if(example.denominatorExponent!==1||example.resultantExponent!==2)throw Error("example mismatch");
return {cases,strict,nontrivial,example};
```

## 4. What still has to be proved

For [Holtz’s signed determinant condition](https://arxiv.org/html/2612.03144v1#S5), first identify the actual integral source and target, normalization and pairing, and check that the relevant projection is orthogonal in precisely that pairing. A bound on one projection exponent does not give the volume/index cost of simultaneous pullbacks across stages or a uniform signed sum over primes. None of those transfers is claimed here. The next useful mathematical check is to derive the simultaneous lattice cost from stacked congruences and see whether a single stage controls the rest, rather than treating the largest individual bound as the overall index.
