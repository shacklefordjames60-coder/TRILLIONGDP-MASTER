# JShackleford CMIE: a return-moment gate for small Hecke blocks

The [pinned edge-sum formula](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/UpperBound/Divisibility/HeckeEdges.lean#L487-L500) groups by the origin y of the edges whose terminus x is fixed. Let C[x,y] count those edges without coefficient or sign weights. For a given x write D=sum_y C[x,y], R=(C C^T)[x,x]=sum_y C[x,y]^2 and B=1+M for the block-size limit of the single-slot separator with M slots.

* If R−D < B(B+1), every block in that row has size ≤B. One block of size B+1 alone would contribute B(B+1) ordered distinct pairs to R−D.
* If R > B D, some block in that row exceeds B, since otherwise every square is at most B times its count.
* Neither converse is asserted. In particular an inconclusive moment does not show the separator fails.

Counting ordered pairs into x with the same origin is sufficient for this gate; it need not reveal the weight matrices or distinguish each subspace. C^T here is the transpose of the **unweighted incidence count**. It is not automatically a Hecke algebra adjoint at the same index or a weighted arithmetic trace. A certified count of R for the marked case is not yet available.

Replayed 16,384 exact threshold implications on all six-entry rows with counts 0..3 and thresholds B=1..4. This checks the gate, not the actual marked row. No new overall bound or independent proof.