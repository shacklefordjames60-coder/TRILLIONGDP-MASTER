# JMS-GRH-17000000 — Checkpoints 250001–750000
JShackleford project attribution | 2027-01-02 | NOT_CERTIFIED
The request "2501-750000" was interpreted as continuation from checkpoint 250000.

## Source-specific exact loss
Pinned upstream leanprover-community/riemann-hypothesis commit 7debf309b516d638efd26ab3da8f8975bae00ac5. Inspected LocalLoss/Basic.lean lines 130–140, FirstOrder/TraceRelations.lean (localDefectBound, denominatorError, clearingBound and add_denominatorError_le_mul_clearingBound), GaloisRepresentations/SelmerHypotheses.lean (twistError), and FirstOrder/TaylorWilesRootChains.lean lines 145–150 (liftValuationBound). These are within src/New/Congruences. No Lean replay.
Let H=h^3, A=max(b-5H,0), B=b+5H, w=B-A. The source crystallineLoss is v_l((2b)!)+H*(v_l(B!)-v_l(A!)). Legendre floor sums compute it exactly, or use (2b-s_l(2b)+H*(w+s_l(A)-s_l(B)))/(l-1), where s_l is base-l digit sum. For each j>=1, floor(B/l^j)-floor(A/l^j)-floor(w/l^j) equals the indicator ((A mod l^j)+(w mod l^j)>=l^j). Consequently v_l(B!/A!)=v_l(w!)+v_l(binomial(B,w)), with 0<=v_l(binomial(B,w))<=floor(log_l B) when B>=1 (zero when B=0). The residue carry sum computes this exactly. Thus the local loss is bounded above by v_l((2b)!)+H*(v_l(w!)+floor(log_l B)). These are classical identities, not new number theory claims.

## Exact source budget and sharper conditional rank-sensitive form
Write g=v_l(D.chosenGroupOrder), o=v_l(oddClassBound D), h=D.halfGap, t=D.t, f=D.f, r=D.r, k=D.k, m=D.m, b=D.natB, M=D.M.
loc=4*10^6*f*(m/k)*(b*v_l(M)+L_l(h,b)).
tw=(4f+3)*r*g+2^(-l).
err=t*o+[8*f*t+2+(4*t+1)*h^22+h]*g.
The source clearingBound beta=loc+(1+2t)*tw+err+g.
For actual descent rank r'>=1, gap 0<=t'<=t, and the same twist and Selmer allowances and source hypotheses, the intermediate determinant proof directly yields the per-rank sufficient bound beta_specific=loc+[(1+2t')*tw+err+g]/r'. This follows from the liftValuationBound definition, the eigenvalue valuation bound, and the same group-order scalar for pairing integrality. It is <= beta. At t'=t, beta-beta_specific=(1-1/r')*((1+2t)*tw+err+g). This is a conditional algebraic refinement of the sufficient bound, not a new source theorem checked by Lean. It does not imply improvement of a downstream argument requiring one uniform beta for all ranks (r'=1,t'=t yields the original beta). No numerical claim about the historical benchmark follows.

## Executed verification
500000 cases: 25 primes, h=0..19, 1000 b samples per h and prime. Exact prefix valuation oracle, independent floor and digit-sum identities, residue carry counts, carry upper bound and local-loss upper bound. 2500000 assertions for these cases; plus 600 symbolic budget fixtures with 4 checks each and 1 range assertion: 2502401 recorded assertions, all passed. 200000 truncated and 300000 nontruncated windows, 1754 zero losses, 419587 strict carry-bound improvements with h>0. Largest observed loss 470537238 (checkpoint 269999, ell=2,h=19,b=35789). The 600 additional fixtures use source-shaped powers r=3^j,h=r^8,t=5r,m=2^j and f=m^22, j=1..24, plus illustrative g,o,v_l(M); they are not source-admissible records. All 600 rank-sensitive bounds were strictly smaller, as expected for those r'>1 fixtures. No measured runtime improvement.
Cumulative recorded assertions 6273762+2502401=8776163; overlap earlier domains and are not proof-progress measures. Run node verify.cjs to regenerate the full group-level results, checksums and witness. The full results.json upload was blocked by the tool; summary.json is the compact executed summary, and the verifier is committed. No individually stored 500000 records; each case is reproducibly indexed from the deterministic loop. 

## Remaining obligations
Actual admissible D and authenticated input valuations, marked Hecke operator, all-place pairing certificate and rank distribution have not been recovered. The historical 1048.26974 vs 2 benchmark is unreproduced and unchanged. No independent RH/GRH proof, Lean replay, CI run, gate change, deployment or merge to main. Next target: derive a source-valid aggregate local-loss bound and identify which rank-sensitive budgets are actually needed downstream, including the odd-class term.
