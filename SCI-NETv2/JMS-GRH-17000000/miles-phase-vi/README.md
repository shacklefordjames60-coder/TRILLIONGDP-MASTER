# JMS-GRH-17000000 — Phase VI
Research attribution: JShackleford. Project labels JS-SCA-001, JS-FKA-001, JS-DCA-001, JS-QCB-001, JS-SMO-001. Classical Euler summation and character orthogonality retain their established attribution.

## Scope
The independent global lower bound Q(j^4)>=-C*j^2 remains unproved. No external RH conclusion is assumed. Parent Phase V manifest 3/3 and verifier replay passed; Phase VI cancellation.py replay matched results.json byte-for-byte. The finite results are not new zeta zero exclusions.

## Signed cells and deterministic tail (JS-QCB-001)
For N=j^4, r=j^2, let q_k=L_k-M_k, where L_k sums log(p)*(k+1-N/p) for primes in (N/(k+1),N/k] and M_k=N*(1/k-log(1+1/k)). Then Q(N)=sum_{k=1}^{r-1}q_k. Each L_k>=0. For 2<=K<=r, log(1+v)>=v-v^2/2 gives sum_{k=K}^{r-1}M_k<=N/(2*(K-1)). Consequently Q(N)>=sum_{k<K}q_k-N/(2*(K-1)). Choosing K=ceil(r/2)+1 gives tail >=-r. Thus a uniform lower bound on the first K-1 signed cells suffices for RH through Phase V, without any bound on the remaining cells. This is a sufficient condition, not a claimed equivalence or proven bound on the first half.

## Spectral multiplier obstruction (JS-SMO-001)
For complex s with sigma=Re(s)>0, integer r>=2, set A_r(s)=sum_{k=1}^{r-1}k^(-s)-integral_1^r v^(-s)dv. On each cell the difference equals s*integral_k^{k+1}(k+1-v)*v^(-s-1)dv. The infinite sum of these differences converges locally uniformly to A_infty(s)=zeta(s)+1/(1-s), initially for Re(s)>1 and then by analytic continuation, with removable singularity at s=1. Split the cell weight into 1/2 plus 1/2-{v}. The latter has periodic primitive P(v)={v}*(1-{v})/2, vanishing at integers and bounded by 1/8. Integration by parts yields

A_infty(s)-A_r(s)=r^(-s)/2+s*(s+1)*integral_r^infty P(v)*v^(-s-2)dv.

Hence |A_infty(s)-A_r(s)-r^(-s)/2| <= |s*(s+1)|/(8*(sigma+1))*r^(-sigma-1).

If zeta(rho)=0 and Re(rho)>1/2, A_infty(rho)=1/(1-rho) !=0. For a single hypothetical error mode E_theta(t)=-t^rho/rho, its contribution to Q(N) is -N^rho*A_r(rho)/rho = -N^rho/[rho*(1-rho)]+O_rho(N^(Re(rho)/2)). Thus the quotient operator does not automatically cancel any such fixed spectral mode. A genuine infinite zero sum would require separate convergence/cancellation analysis; this is a mode-level obstruction, not a proof that an off-line zero exists. Reference: NIST DLMF https://dlmf.nist.gov/25.11 (Euler–Maclaurin summation).

## Fractional kernel and character projection
w=1-{N/p}=1/2+(1/2-{N/p}); the signed sawtooth correction must be retained. Four odd residue classes mod 8 admit an exact Walsh/real-character decomposition. Orthogonality gives an exact inversion, not a uniform bound on the principal or nonprincipal sums. No theta-lift or auxiliary-prime divisibility theorem has been proved here.

## Executed finite evidence
Two sieves agree on 82,025 primes through 1,048,576. 27 quartic points j=6..32, 11,358 quotient cells, 188 deterministic tail checks, 216 character projection checks. 3,961 positive and 7,397 negative cells, none uncertain. Every Q(j^4)>-0.7*j^2. Worst directed normalized lower bound -0.6868587628360918. At j=32, signed normalized lower/upper -0.5993026839887707 / -0.5993026839887579; absolute-cell-sum upper normalized 5.166582734912496. All decimal displays are approximate; acceptance uses integers/rationals. spectral_obstruction.py adds 630 rational Euler-remainder consistency tests (real integer s=2..6), 995 cutoff parameter checks and 54 result checks. These tests are not proof of the complex-variable lemma; its proof is above.

## Reproduction
python3 cancellation.py > replay.json
cmp replay.json results.json
python3 spectral_obstruction.py > spectral_replay.json
cmp spectral_replay.json spectral_results.json
sha256sum -c SHA256SUMS

## Open gate
Establish a fixed C such that sum_{k<ceil(j^2/2)+1}q_k >= -C*j^2 for all j>=6, or independently establish the full Q bound. Neither finite checks nor character inversion supplies it. RH/GRH independent proof unresolved. No Lean compilation performed.
