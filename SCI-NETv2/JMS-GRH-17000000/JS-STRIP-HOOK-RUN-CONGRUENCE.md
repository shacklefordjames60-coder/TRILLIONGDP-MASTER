# JS-STRIP-HOOK-RUN-CONGRUENCE

2026-12-28 20:00 ET. Extends JS-DESCENT-HOOK-RESIDUE-CERTIFICATE (e53bd9cb1fa6e4ce1464383120a6ad491e9b0f22) and JS-ACTUAL-DESCENT-WEIGHT-BANDS. Source-dependent hook-bound arithmetic only; no genuine Hecke operator, fresh Lean replay or independent proof.

Previous formula: with shifted row lengths a_i=lambda_i+n-i, for each M=p^s<=max a_i the contribution to v_p(Hook) is sum_i floor(a_i/M) minus the number of unordered pairs congruent mod M. Now eliminate enumeration of rows. On a constant column-count run c_i=c, shifted rows are an arithmetic progression of step c+1 in ascending order. With R the last row index (1-based) of this run and tail = sum_{h>R} c_h, the progression is x=(A,d,N) with A=tail+c+n-R, d=c+1 and N=run length. The actual descent-band formulas yield at most eight such runs before optional merging, independent of rank. Reflection reverses the heights 1..n-1; append c_n=0.

Write FS(N,M,d,A)=sum_{i=0}^{N-1} floor((A+d*i)/M). Euclidean floor-sum algorithm (nonnegative arguments):
1. Add (N-1)*N*floor(d/M)/2 + N*floor(A/M); replace d,A by their residues mod M.
2. y=d*N+A. If y<M stop; otherwise set N=floor(y/M), A=y mod M, swap M and d, and repeat.
Thus each numerator run is treated in logarithmic arithmetic rather than one row at a time.

Within a run the residue pattern repeats with period T=M/gcd(d,M). Write N=qT+r. Collisions = T*binom(q,2)+r*q.

Between x=(A,d,N) and y=(B,e,L), count pairs (i,j) with 0<=i<N,0<=j<L and A+d*i=B+e*j (mod M). Let g=gcd(e,M), h=gcd(d,g), delta=B-A. If h does not divide delta there are none. Otherwise necessary i satisfy i=i0+Q*u, Q=g/h, i0=(delta/h)*(d/h)^(-1) mod Q (residue 0 if Q=1). If i0>=N none; else U=1+floor((N-1-i0)/Q). Reduce the j congruence modulo T=M/g:
z=(e/g)^(-1)*(A-B+d*i0)/g mod T and step=(e/g)^(-1)*d*Q/g mod T, interpreting the multiplication after exact integer division (and inverse residue 0 if T=1). Then allowed j are j=z+step*u mod T. Write L=q*T+r. Each u contributes q plus one if its residue <r. Hence
cross(x,y,M)=U*q+U-[FS(U,T,step,z+T-r)-FS(U,T,step,z)].
When r=0 this simplifies to U*q. This is exact because the floor-sum difference counts residues >=r. The cross formula handles arbitrary step gcds and is not restricted to coprime progressions.

Combine per power: sum of run floor-sums minus internal collisions and all distinct-run cross counts. Work is O(R^2 log_p(max a_i)) Euclidean floor-sum/gcd/modular-inverse calls, each logarithmic in relevant integer modulus; O(R) stored runs, ignoring the bit complexity of big integers. No row, box, residue bucket or Gram-matrix enumeration. Min of original and reflected local hook valuations remains a sufficient bound for clearing; not necessarily the exact minimal denominator.

Validation:
- 51,072 direct floor-sum checks.
- 129,600 exact cross-run congruence cases, each also checked internal collisions by explicit pairs.
- 7,040 full strip hook evaluations (both orientations) against the prior row/residue method.
All matched.
The exact same illustrative rank-120006 case of the 19:30 checkpoint gives identical original and reflected exponents. p=2: 6200719994996442476542260 and 15401800149008343476752467; 134 combined modulus levels and 3,752 cross calls, observed 60 ms vs previous 6,013 ms. p=535919: 11570277533123214971 and 28739098423654816188; 6 modulus levels and 168 cross calls, observed 4 ms vs previous 242 ms. Host timing is informal, not a hardware/operator benchmark. A second illustrative input k=10^20+2,m=10^19,j=m/2,r=k+m-1,t=5r,H=500r^3,K=10^150 (not a certified admissible data instance) has rank 660000000000000000006. The original shape at p=535919 used 8 runs, 26 powers, 728 cross calls in 90 ms, exact hook valuation:
186595710537806156913930862557331532062740941711231942200112703809174272556622468362696927225806933150220722261614650002425743923477472299866766202009803130071508706
This extrapolation is an arithmetic exercise showing rank-independent run processing, not measured Hecke performance.

Next: identify actual admissible input data and constrain the exact local weight K and global valuation normalization. Seek a strictly smaller sufficient denominator bound (hook bound may be much larger than needed) rather than further optimizing this already compressed computation. The genuine pairing and global certificate remain missing; benchmark 1048.26974 versus 2 unchanged. Reuse: exact valuations of Vandermondes and factorial products of large arithmetic progression families.
