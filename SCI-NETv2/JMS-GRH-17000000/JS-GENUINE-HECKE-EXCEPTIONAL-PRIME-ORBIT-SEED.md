# JShackleford CMIE: explicit exceptional-prime and orbit seed

**Result:** `q0=18480, d=9239, p=535919` gives a certified arithmetic seed for any admissible data with these base parameters, lift count `m=2^e` for `e≥5`, and `x1>p`. This does not export a concrete admissible data record or replay a Hecke edge. It is not the synthetic grid prime P=5, and the fixed-grid bound 1048.269733–1048.269736 is unchanged.

## Exceptional predicate

The two primes d and p pass exact trial division. We have `2(d+1)=q0`, `d+1=q0/2`, `p+1=29q0`, and `p^((d−1)/2) ≡ 9238 (mod d)`, so the quadratic character used in the construction is −1. Set `u=−p`. Then `h=ord_q0(u)=1`, which is odd and ≤ the least r with `m≤p^r` because m>1. Also `v2(p+1)=4` and `v2(p−1)=1`, so neither `p+1` nor `p−1` is a multiple of any m=2^e with e≥5. These are the actual arithmetic clauses of [IsExceptional](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean), plus the separate cutoff for marking. The search was confined to p≡−1 mod q0 to force the smallest possible odd order; it did not scan arbitrary primes or confuse primes in the weighted sum with exceptional primes.

## Entire orbit without enumerating places

The [tower definitions](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md#3-sizes) give `s=22e`, `l0` the least power of 3 above 27s, and `q1=q0*T` with `T=3*l0*2^s`. The subgroup of classes equal to 1 mod q0 has T elements. For j=2,3, `v_j(u−1)=v_j(q0)` because 29 is prime to 6; also u≡1 mod 4. Lifting valuations gives `v_j(u^k−1)=v_j(q0)+v_j(k)` for k≥1. At all other prime factors the modulus does not grow. Consequently `u^k≡1 (mod q1)` iff `T|k`: the tower order is exactly T, and u generates the whole subgroup of a-places.

Use the identity class as seed, choose its induced prime `w`, and take the singleton full mark `{w}`: by the [upstream orbit and conjugation lemmas](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L198-L300), even powers induce w and odd powers its distinct conjugate. The seed orbit exhausts all a-places, so there are T/2 at each; the scaling exponent of w is `a*T/2`. The [Frobenius-cycle construction](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkOperator.lean#L350-L392) uses block exponent h=1 and cycle length T; the residue norm is `p^T`. At e=5, `T=25549994766635253053091439812009787392` (125 bits), so a whole-orbit replay is not a practical shortcut. This e=5 example is a modulus check, not a claim those parameters already meet the global scale hypotheses.

**Next mode of attack:** extract the data needed for a single edge at the identity/conjugate pair. Keep residue-field sizes and scaling exponents symbolic; ask for one actual source class representative, parahoric coset and local basis changes rather than expanding the cycle or materializing p^T. The generation of global data and any transition coefficient remain open. Upstream sources above are used for the interpretations of arithmetic orbits as marked places and Frobenius cycles; no Lean build or independent RH proof.

```js
const q0=18480n,d=9239n,p=535919n;
function prime(n){if(n<2n)return false;for(let k=2n;k*k<=n;k++)if(n%k===0n)return false;return true;}
function pow(a,k,m){a=(a%m+m)%m;let b=1n;for(;k;k>>=1n,a=a*a%m)if(k&1n)b=b*a%m;return b;}
if(!prime(d)||!prime(p)||2n*(d+1n)!==q0||p+1n!==29n*q0||pow(p,(d-1n)/2n,d)!==d-1n)throw Error("seed");
for(const e of [5n,6n,8n,16n,32n,64n,128n]){
 const s=22n*e,m=1n<<e;let l=1n;while(l<27n*s)l*=3n;
 const T=3n*l*(1n<<s),Q=q0*T;
 if((p-1n)%m===0n||(p+1n)%m===0n||pow(-p,T,Q)!==1n||pow(-p,T/2n,Q)===1n||pow(-p,T/3n,Q)===1n)
   throw Error(String(e));
 console.log(String(e),T.toString(2).length);
}
```
