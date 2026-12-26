# Match the greedy translate count to the original source dimension

Pinned upstream lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207. Continue JS-SOURCE-UNPADDED-GLUING-HEIGHT.md. This is source-dependent symbolic propagation, not an independent proof or new Lean replay.

Let D_X=dim SourceForm, d=targetDim. In [ShortAndEnough.lean L417–422](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L417-L422), before two separate paddings, the greedy theorem supplies the actual translate set t with
|t| D_X <= (5/2)(1+log(b²/2)) d <= (5B+5/2)d,
B=log b. In L423–441 the *same* t spans >=(1-4/b²)d after restriction to the ramified source. Retain both original count and final rank property; no new spreading estimate is needed.

In [ShortAndEnough.lean L342–368](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L342-L368), the clearing witness e_l is originally dimension D_X times the local error bound. Under the separate-colength refinement this is D_X*C_l. Thus the per-translate index is <=D_X*E_col. The same grouping argument in L373–379 adds these over t, giving total index <= |t| D_X E_col <= d*(5B+5/2) E_col. Do not first replace D_X by 2 dim(ramified), and then replace the count by the looser 5 log(1+2b²). This avoids two compensating padding steps without claiming determinant sharing between distinct translates or dropping an index charge.

Using the active-place level envelope E_col<=fa[120B/phi(q0)+14B^(1/3)] and the ordinary doubled index in MainInequality.lean L120–139, the replacement is
2I<=fa[(1200/phi(q0))B²+(600/phi(q0))B+140B^(4/3)+70B^(1/3)].
The former quadratic index coefficient was 4800/phi(q0), so this removes exactly a factor of four at leading order.

With q0=18480, phi(q0)=3840, the new total conditional remainder after retaining the earlier unpadded gluing-height and conservative gauge allowances is
m*rem <= faB² * [0.3125+(838170754+41000+0.15625)/B+140/B^(2/3)+70/B^(5/3)+15/B²]/(1-4/B²)
<=0.31334faB² for B>=10^12. The bracket decreases on this domain; four exact rational comparisons at cube roots 10^4,10^5,10^10,2^140 passed. In particular, the left endpoint already gives a strict bound. This is 74.95% below the preceding conditional ceiling 1.251; it does not change the separate reconstructed numerical benchmark 1048.26974 vs 2. The underlying operator, actual weighted principal-level pairing, and fresh formal propagation remain unresolved.

Next examine the precise greedy decay lemma and whether the remaining quadratic term can be eliminated by an independent index estimate on the chosen family, without assuming shared determinant constraints. Alternatively return to the actual exceptional Hecke pairing.
