# JShackleford CMIE: direct rank-two cube certificate

**Scope:** integer counting lemma for the rank-two diagonal residue model. The identification of this model with the actual residue-space dimension and the index/dimension normalizations is a separate formal proof obligation. No Lean build was run.

Let P≥2, N≥1, n,h≥0 be integers, q=P^N and S=(q−1)/(P−1). Let C count vectors y in {0,…,n}^N obeying, for every i,

    (q−1)y_i + 2 sum_s P^((s−i) mod N) y_s ≤ (n+h(P−1)) S.

The s=i term is 2y_i and all other summands are nonnegative. Thus each coordinate is at most M=floor((n+h(P−1))S/(q+1)), so the identity map injects the qualifying vectors into {0,…,min(n,M)}^N. In particular C≤(M+1)^N. For θ=u/v≥0 with v>0, the single exact integer comparison

    v(q+1)(M+1)^N ≤ (v+u)(n+1)^N

is sufficient for (q+1)C≤(1+θ)(n+1)^N. This avoids volume estimates and enumerating a single residue vector.

## A uniform sufficient condition in rank two

Set B=(h+1)(P−1)−1. Since S/(q+1)≤1/(P−1), we have M+1≤(n+1+B)/(P−1). Therefore the factor bounding (q+1)C/(n+1)^N is at most

    (1+1/q) (1−1/P)^(-N) (1+B/(n+1))^N.

Write a=N/P, b=NB/(n+1), c=1/(q+1). If a+b+c≤θ/(1+θ), then each is below 1. Bernoulli gives (1−1/P)^N≥1−a and (1+B/(n+1))^(-N)≥1−b; for the latter apply Bernoulli to 1−B/(n+1+B). The reciprocal of the displayed factor is at least (1−a)(1−b)(1−c)≥1−a−b−c≥1/(1+θ). This proves the sufficient condition without an asymptotic argument.

## Exact check at the prior averaging precision

For θ=1/10, f=1 and h=360fN², integer arithmetic gives:

| P | N | n | M | Cube test | Averaging size | n⁴≤q |
|--:|--:|--:|--:|:--:|:--:|:--:|
| 2147483647 | 4 | 519609437953493 | 247722 | pass | pass | fail |
| 2147483647 | 4 | 593839357661039 | 282287 | pass | pass | fail |
| 2305843009213693951 | 6 | 1882819968272377299014912 | 829503 | pass | pass | pass |
| 2305843009213693951 | 6 | 2151794249454145484588327 | 946151 | pass | pass | pass |

The second and fourth rows use n=12NB−1; these also satisfy the uniform sufficient condition. The first and third rows use the previous checkpoint's degrees and pass the sharper integer test. The averaging check is (2N(N/2+2)+1)n+2<P^(N/2); the separate original n⁴≤q condition is not relaxed by the counting lemma.

**Next shortest step:** establish the model-to-residue-space identification in the pinned Lean source and attach the injection at the edge-witness counting premise. This supplies neither the higher-rank count nor a global arithmetic estimate or independent RH proof.
