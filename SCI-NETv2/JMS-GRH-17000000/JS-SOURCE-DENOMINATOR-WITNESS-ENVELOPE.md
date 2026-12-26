# A sharper source denominator witness, before height propagation

Pinned [FitTwistsExist.lean L102–151,232–255](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L102-L255) gives the local-loss sum before padding as 4*10^6 f(m/k) times
Q=b log M + log((2b)!)+60 h^6 log(b+30 h³), with h=r^8 and b the natural weight. This is exactly the logarithmic upper expression at L111–114, with the four-f multiplier at L146–150.

Use [Magnitudes.lean L53–84,419–426,444–456,515–517](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean): log M<=22B, r<=3x^5, m<=2sqrt(x), k<=r, t=5r, B=log b>=10^12 log x, x>=2, B>=4. In particular b>=x^5000, and 120 h^6<=120*3^48*x^240<=x^5000<=b. Also 30h³<=b. Thus
log((2b)!)<=2b log(2b)<=2b(B+1),
60h^6 log(b+30h³)<= (b/2)(B+1),
Q<=b[22B+2(B+1)+(B+1)/2]<=26bB.
No factorial evaluation or spectrum enumeration is needed.

Retain all other terms from L248–254:
H' = 104*10^6 f(m/k)bB +(1+2t)x^999+x^4000+log chosenGroupOrder+x^30.
The known [LiftChains.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean) bound log_chosenGroupOrder_le gives log chosenGroupOrder<=x^32. The four negligible terms total <=34x^4000 since t<=15x^5 and x>=2. Multiply by mk<=6x^6 to get <=204x^4006<=x^5000<=b<=fa. The lead term multiplies to 104*10^6 f m² bB<=416*10^6 faB. Thus mk H'<=417*10^6 faB (B>=1). The denominator witness can be bounded by H_new=417*10^6 faB/(mk), whereas the original H=faB³/(mk); their ratio is 417*10^6/B². The source scale log B>=10^12 constantBound, constantBound>=64, implies in particular B>=10^12, so the envelope ratio is <=4.17e-16.

Seventeen exact integer checks tested the elementary polynomial and bracket inequalities at representative lower-bound scales. The symbolic inequalities cover all stated source scales; these checks are not actual instances of the full source Data. This is a source-linked reduction of the existing witness upper allowance, not a measurement of actual denominators and not an independent proof. The already-published source lemma's local witness and clearing operator are retained; the final sum bound is what is reduced. Do not globally replace denominatorBudget or errorUnit: IsDenominatorBound and the Hecke value height lemmas must be generalized and replayed using the same witness. No new star-envelope claim until that dependency is audited; the separate 1048.26974 versus 2 benchmark is unchanged.
