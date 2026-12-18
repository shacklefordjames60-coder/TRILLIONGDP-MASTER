# JShackleford CMIE: closed-walk sensitivity and tag-deletion screen

This screens faster modes of attack on the existing [partial joint degree-depth grid](JS-HECKE-RANK-THREE-PARTIAL-JOINT-TAG-GRID.md), scheme 0. It is a diagnostic of the rounded transfer certificate, not an estimate from below of a genuine Hecke space. No independent RH proof, genuine exceptional-prime witness, or new upper bound follows.

## Exact identities

Let T be the nonnegative transfer, let m=200 and let C be its fixed positive normalization. Rooted closed walks give F=C tr(T^m). Partition the states by incoming tag. The tag's share of the diagonal of T^m is the weighted probability that a rooted walk starts there. By cyclic symmetry, the expected number of departures from that tag is m f, with f its share of F. Thus scaling all rows in that tag by 1−ε has derivative −m f F at ε=0; this is exact, but not a prediction of a finite change. More generally Jensen applied to the walk factor c^k gives F_new ≥ F c^(m f) for uniform row scaling by c∈(0,1], and also for a nonnegative replacement that entrywise dominates that scaled matrix.

A second, stronger screen is available without choosing c: if modifying only transitions incident to one tag, the principal submatrix deleting that tag remains unchanged. Nonnegativity ensures its normalized power trace is a lower bound on the resulting certificate. If that trace is above 2, even deleting every transition touching that tag cannot reach 2 on this fixed grid. A result below 2 is only inconclusive, not a claim that allowed legitimate constraints achieve it. The screen does not apply when the matrix, normalization or entries entirely outside the tag are changed.

## Full-grid replay

Tags are ordered as in the generator: 0 and 1 split the shallowest depth band by degree; tags 2, 3 and 4 are the three remaining depth bands. The nominal depth cuts are [0,1/8,1/4,1/2,1]. The full replay recovered `(1048273472, 1048273474)` in integer millionths.

| Tag | Normalized diagonal contribution | Share of weighted visits (approx.) | Normalized trace after deleting tag | Uniform incident-row reduction excluded through |
|---|---:|---:|---:|---:|
| 0, shallow/low degree | 237.261050–237.261051 | 22.63% | 0–0.000001 | 12% |
| 1, shallow/high degree | 47.780562–47.780563 | 4.56% | 0.101260–0.101261 | 46% |
| 2, second depth band | 230.446755–230.446756 | 21.98% | 0–0.000001 | 13% |
| 3, third depth band | 319.657767–319.657769 | 30.49% | 0–0.000001 | 9% |
| 4, deepest band | 213.127336–213.127338 | 20.33% | 0–0.000001 | 14% |

For the last column, use F_lo=1048273472 in millionths and a whole-number upper bound on m f, respectively (46,10,44,61,41), by dividing the corresponding upper diagonal contribution by F_lo. At a stated reduction j%, the exact-integer test is F_lo*(100-j)^K > 2000000*100^K; monotonicity excludes every smaller j as well under the same scope. This is a necessary condition on the row-scaling model, not an observed reduction. Complete tag deletion leaves less than 2 in all five cases, so no single-tag exclusion follows from the deletion screen. However, the high-degree half of the shallow band has far fewer visits than the third depth band, and tuning it alone by modest row reductions cannot reach target.

The next mode of attack is to target the third depth band (nominally 1/4 to 1/2) and its adjacent transitions first. It has the highest weighted exposure in this grid. Seek a new shared-loss bound rather than a modest refinement of shallow/high-degree states. The sensitivity identifies where a small permissible reduction can help; it does not replace a valid upper-bound derivation. The previous best upper certificate remains 1048.273472–1048.273474 versus target 2.

Reproduce with the prior grid script, `node grid.cjs 0 > grade0.json`. Save the prior trace script as `cmie_trace.py`, and run the code below with `OPENBLAS_NUM_THREADS=4 python diag.py grade0.json`. Row-tag exposures and principal traces use the same outward error enclosure and exact normalization as the prior checkpoint. Printed endpoints are integer millionths.

```python
import numpy as np, json,hashlib,sys
from cmie_trace import exact,power,interval
raw=open(sys.argv[1],'rb').read()
assert hashlib.sha256(raw).hexdigest()=='a9ca1d639bb56b4e49186493dc4124dcaba2f39214e22b4cce2b949548ef3de4'
M=np.array(json.loads(raw),dtype=np.float64)
n,s,n2,E=M.shape
assert (n,s,n2,E)==(96,40,96,5) and (M>=0).all() and M.max()<2**53
M/=2.**40
T=np.zeros((n*s,n*s))
for i in range(n):
 g=i//12
 for a in range(s):
  for u in range(E):
   T[n*a+i,n*(E*g+u):n*(E*g+u+1)]=M[i,a,:,u]
keep=(T!=0).any(axis=0)&(T!=0).any(axis=1)
idx=np.flatnonzero(keep)
R=T[np.ix_(keep,keep)]
tags=idx//n%E
result=power(exact(R),200)
print('full',len(idx),interval(result),flush=True)
for label in range(E):
 where=tags==label
 print('tag',label,interval(tuple(np.diag(x.diagonal()[where]) for x in result)),flush=True)
del result,T,M
for label in (4,3,2,1,0):
 where=tags!=label
 B=R[np.ix_(where,where)]
 print('omit',label,B.shape[0],interval(power(exact(B),200)),flush=True)
```
