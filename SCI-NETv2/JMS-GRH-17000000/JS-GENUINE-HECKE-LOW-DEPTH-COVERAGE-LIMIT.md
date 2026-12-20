# JShackleford CMIE: how much can low-depth marked selectors cover?

For index one and a balanced N=2ℓ Frobenius cycle, this bounds the fraction of the full weight space that an argument using only edge directions of depth≤H could certify, even if it isolates them all. It is an upper bound on this strategy's coverage, not on the rank of the true weighted operator. It contextualizes the [padded leading-layer lift](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/commit/f965354d8e795607e37c346cb057dbda27715a63).

Set u=binom(a+k−1,k−1), s=ℓ(k−1), q=P^(2ℓ), D=(q^k−1)/(q−1). At one edge the complete monomial dimension is u^(2ℓ) times dim(H_outside). In the ℓ even letters the unique shallow coordinate is determined once the k−1 deep exponents are specified. Ignoring the per-letter upper cap a, joint even depth at most H therefore gives at most binom(H+s,s) assignments by stars and bars. Ignore all odd depth constraints to supply at most u^ℓ further choices. At each row there are only D incident edges; exterior weight multiplicity cancels when dividing by the full row dimension. Hence the fraction of global output directions covered by all low-depth edge images is at most
    min(1, D binom(H+s,s)/u^ℓ).
No assumption about overlap is needed; overlap can only lower the covered dimension. Including small p-adic weights would not increase the dimension count.

Using D<2q^(k−1)=2P^(2s), u≥(a/(k−1))^(k−1) and binom(H+s,s)≤(exp(1)(H+s)/s)^s, the bound is at most
    2 [exp(1) P² (H+s)/(ℓ a)]^s.
In particular, if H+s≤ℓ a/(2 exp(1)P²), even a perfect low-depth selector covers at most 2^(1−s) of the dimensions. At H=0 one can use the exact count instead: the per-edge numerator before summing over edges is binom(a+k−2,k−2)^ℓ. These estimates explain why proving the leading lift alone does not settle bulk colength. In the genuinely low-depth regime the right mode of attack is to cover much larger depth bands or use the source's weighted aggregate pairing; more leading-only selectors will not enlarge the certified fraction.

Validation: 27,936 exact cumulative-profile comparisons, k=2–9, degrees a=1–18 and ℓ=1–4, computed by convolution of both parity distributions. The cumulative count never exceeded the stated combinatorial bound and matched total dimension at full depth. No actual pairing, improved full-grid bound, or independent proof.
