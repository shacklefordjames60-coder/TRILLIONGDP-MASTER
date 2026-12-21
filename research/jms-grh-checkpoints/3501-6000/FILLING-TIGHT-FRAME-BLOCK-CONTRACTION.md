# Contract the native tight frame block by block

The [source tight frame](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/OneLift/LiftVolumeHeight.lean#L333-L391) uses a vector supported in exactly one block b=(choice, second-factor class). At that block all fillings form a tight frame with constant hk², where hk is the hook number. The [source gluing map](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/OneLift/ComparisonOperator/GluingMaps.lean#L344-L368) is a sum of linear maps, one per such block. Let G_b denote that map including its common M-power; do not multiply by that power again.

The frame expansion of U can be contracted exactly before iterating over the fillings:
```
U = n_Aut hk² ∑_b G_b G_b^*.
```
Here G_b^* is the adjoint for the actual block metric, which the source identifies with gramForm; it is not the uncorrected transpose of a gluing matrix. To compute H U Y, for fixed evaluation map H and input generators Y=(y_j), choose a basis e_i for the block and define
```
Q_b[i,k] = <e_i,e_k>,   W_b[i,j] = <G_b e_i,y_j>,
E_b[:,i] = H(G_b e_i).
Solve Q_b Z_b = W_b.
H U Y = n_Aut hk² ∑_b E_b Z_b.
```
This contracts the full frame with no omitted-term assumption, works with paired embeddings in their actual bases, and allows the block solve to be reused for several output evaluations. Do not replace Q_b by the identity unless the chosen basis is certified orthonormal. At a p-adic cap, an integral invertible Q_b with v(det Q_b)=s can be handled via its adjugate: to determine Q_b^(-1)W_b modulo precision C, certify the numerator modulo C+s and the determinant to sufficient relative precision (or certify them exactly). Do not apply the previous product-pruning test across uncanceled denominators.

A synthetic diagonal block test with four frame replicas per coordinate gave identical results at 2,400 combinations of dimensions and weights: 415,800 coordinate products versus 1,663,200 when expanding the frame. This ratio is a feature of that model. It does not include the cost of solving a native non-diagonal metric, and does not establish a genuine speedup. Need the actual normalized block metrics, selected gluing evaluations, and input pairings. No new bound or independent proof.
