# JS-DESCENT-HOOK-RESIDUE-CERTIFICATE

2026-12-28 19:30 ET. Continues JS-ACTUAL-DESCENT-WEIGHT-BANDS (fa62667bd6dc5bb3866d56ec06fb62aa8ce903b3). Exact calculation of the source hook bound for arbitrary strip weights, not exact minimal Gram denominator in general, not independent RH proof.

Source: pinned 7debf309b516d638efd26ab3da8f8975bae00ac5, src/Lib/GLn/SchurModule/Basic.lean (highestPoly, hookNumber, Fock pairing), GramMatrix.lean (weylGram_mul_fockPairing), Dual.lean (integral dual isometry). Additional classical theorem: Kostant and Sahi, "The Capelli Identity, Tube Domains, and the Generalized Laplace Transform", Adv. Math. 87 (1991), eqs. (0.1)-(0.3), (5.3), https://sites.math.rutgers.edu/~sahi/Reprints/91Capelli1.pdf . This step depends on that classical identity; no new Lean replay.

For a single place let c_h be column multiplicities, lambda_i=sum_{h>=i} c_h (i=1..n). Define F_lambda=product_h det(X_{[h],[h]})^{c_h}. The source hook number is the Fock norm H(lambda)=<F_lambda,F_lambda>, with monomial norm alpha!. For lambda_n>0, F_lambda=det(X)F_{lambda-1^n}. The column polarization E_ij=sum_s X_si partial_sj kills F_lambda for i<j (replacing an included j-th column by earlier i repeats a column; otherwise derivative vanishes). E_ii acts by lambda_i. The standard Capelli identity det(X)det(partial)=column-det(E_ij+(n-i)delta_ij) acts by product_i(lambda_i+n-i) on F_lambda: each nondiagonal permutation term has its last nonfixed column j sent to i<j and therefore kills the highest vector after scalar diagonal factors to its right. Cancelling det(X) and using adjointness of det(X) and det(partial) for the Fock form gives
H(lambda)=product_i(lambda_i+n-i) H(lambda-1^n).
If lambda_n=0, drop the last row/column variables (F_lambda does not use them). Together with H(0)=1, the recurrence proves
H(lambda)= [product_i (a_i)!]/[product_{i<j}(a_i-a_j)], a_i=lambda_i+n-i.
Indeed subtracting one from each lambda_i keeps the denominator fixed and changes numerator by the required product; appending a zero row has a_n=0 and raises previous a_i by 1 so its new factorial factors cancel the new Vandermonde factors. This is the hook length product, in precisely the source's Fock normalization.

At prime p the numerator valuation is sum_s sum_i floor(a_i/p^s). A pair contributes one to the Vandermonde valuation for every s with a_i=a_j mod p^s. For counts N_s(r)=#{i:a_i mod p^s=r}, obtained via one pass through the strictly decreasing a_i:
v_p H = sum_{s>=1} [sum_i floor(a_i/p^s) - sum_r binom(N_s(r),2)].
Stop when p^s>max a_i. This is exact, avoiding construction of the huge integer H. Hash-map counting: O(n log_p(max a_i)) arithmetic visits, O(n) rolling storage (expected constant-time dictionary ops, bit complexity depends on integer sizes). This substitutes for quadratic pair enumeration or full polynomial expansion. The original and reflected weights can be evaluated separately, then use min per place for the sufficient Gram clearing bound from previous checkpoint. Exact H valuation does not imply minimal clearing in the general weight.

Validation: 96 distinct small partitions (up to rank 4, degree <=12) evaluated by direct exact determinant-polynomial expansion, 9,820 stored monomial terms in aggregate; norm and factorial/Vandermonde formulas agree. 384 valuations vs direct exact hook integers, 3,625 further histogram-vs-pair valuations (ranks 2..30), zero differences.

Illustrative large strip model, consistent with the earlier rank/gap formulas but NOT a certified target data instance: k=10002,m=10000,r=20001,t=100005,n=120006,j=5000,Hgap=500r^3,K=10^20. Original/dual hook valuations:
- p=2: 6200719994996442476542260 / 15401800149008343476752467. 16,080,804 total row visits across both orientations, observed about 6.0 s on evaluation host.
- p=535919: 11570277533123214971 / 28739098423654816188. 720,036 total row visits across both orientations, observed about 0.24 s. Direct Vandermonde enumeration would have 7,200,660,015 pairs per orientation; not actually run.
These are exact illustrative parameter evaluations, not the actual source K or actual principal-level measurements.

Next: exploit the five-run weight representation to aggregate residues of shifted row arithmetic progressions so even row enumeration is avoided for huge source ranks. Seek tighter clearings for general strips beyond hook bound when possible. Actual local K, operator, gauge and global certificate remain unresolved. Benchmark 1048.26974 versus target 2 unchanged. Potential reuse: exact hook-product valuation and denominator bounds for integral representation and combinatorial algebra.
