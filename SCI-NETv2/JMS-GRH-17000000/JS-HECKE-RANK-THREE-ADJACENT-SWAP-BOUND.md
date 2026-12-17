# JShackleford CMIE: an adjacent-letter swap bound in rank three

This couples adjacent letters in the [sparse odd-probe bound](JS-HECKE-RANK-THREE-SPARSE-ODD-PROBES.md). At its fixed admissible example it improves the normalized upper bound by a factor greater than 2^19. The resulting upper bound is still far above the target.

Keep N=20, P=p=2^61−1, n=P^5, q=P^20, h=486000 and D=2P³−1. Write t_i=n−m_i for the outside degree. Let K=K'_e and O=K'_o be the sparse-probe cutoffs. On sectors with every odd outside degree positive, nonzero sectors have 1≤t_i≤O−1 at odd letters. Every unpivoted retained column has δ_s≥n−t_s−K+1 at each even s. Here retained means that the monomial and its block swap both pass the boundary-defect conditions, as required in the exact shear system.

## Use the swapped column at the next odd letter

At odd i=s+1, the swapped column's distinguished exponent is t_i. The largest cyclic weight belongs to s=i−1, at which the difference of selected and opposite exponents is δ_s−t_s after the swap. Put w=P^(N−1), V=q−1, and S=V/(P−1). At every other letter the difference is at least −n. Thus the swapped defect is at least

    t_i + (w(δ_s−t_s) − n(S−w))/V.

Since it must be at most h, substitution of the unpivoted condition gives the exact necessary bound

    V t_i ≤ hV + n(S−w) + w(2t_s−n+K−1).

This is a constraint on the remaining columns, not just an upper limit on the number of probe rows. All ten neighboring even-to-odd pairs are disjoint, so an upper count can factor over pairs after imposing this necessary restriction.

## A compact finite sum

Put a=2w, b=hV+n(S−w)+w(−n+K−1) and c=O−1. The upper count for one pair is

    K(n+1) sum_{t=0}^n max(0, min(c, floor((a t+b)/V))).

Indeed there are at most K unpivoted even exponents and n+1 odd exponents per degree pair. This deliberately overcounts, so it remains a valid bound. Raise the pair count to the tenth power and add the unchanged upper bound from the zero-outside sectors in the preceding checkpoint. After multiplying by q²+q+1 and dividing by binomial(n+2,2)^20, the new upper bound lies between 2^610 and 2^611; the preceding upper bound is greater than 2^19 times the new one.

Exact integer evaluation clips the sum at the first t whose floor reaches 1 and at the first t whose floor reaches c. The middle sum is an arithmetic floor sum evaluated by Euclidean division. 19,800 small floor sums were checked against direct summation before evaluating the large example.

**Proof boundary:** the swapped-column restriction couples one neighboring pair but does not remove the remaining power of P. Next investigate whether the other shear equations on the unpivoted corner can supply a further power gain. This bounds the fixed example only; no Lean certification or independent RH proof.
