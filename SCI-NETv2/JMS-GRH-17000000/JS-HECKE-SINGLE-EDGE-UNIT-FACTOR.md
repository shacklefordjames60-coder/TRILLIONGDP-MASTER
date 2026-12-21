# JShackleford CMIE — remove the off-marked unit factor for a single-edge rank test

[Source: pinned HeckeEdges.lean, lines 800–845](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean#L800-L845).

The source separates the coefficient indices by J and factors the scaled contribution of a **specified edge** into the off-marked transition m and the marked letter-representation product B (with the marked indices transposed in the displayed convention). Importantly, h_off supplies m in GL H over the integral coefficient ring, not merely a matrix invertible over the fraction field.

For any reduction of that ring to a residue field for which the marked product is expressed integrally in the same coefficient ring, the contribution reduces, up to indexing order, to U ⊗ Bᵀ. Multiplying on the left by U⁻¹ ⊗ I gives I ⊗ Bᵀ. Thus its rank is |H| times the marked rank. Over a common DVR, the same equivalence says its elementary-divisor valuations are those of the marked factor repeated |H| times, by taking the marked Smith normal form and reordering blocks. This equivalence requires the full off-marked block; it does not determine a selected scalar entry or its valuation.

Executable finite check: enumerate all 81 two-by-two matrices over F₃ for each factor, restrict U to its 48 invertible matrices, and compare Gaussian-elimination rank of the four-by-four product against twice the marked rank. All 3,888 comparisons agreed. This supports the indexing/rank calculation only; no actual edge or Lean proof replay was performed.

A single-edge block test can therefore start with the marked matrices and avoids constructing the off-marked transition. Do not use this reduction on a row sum: the factors may differ between edges, and equal marked blocks with unit factors U and −U cancel. A scalar comparison or full operator bound still needs the genuine representative, coset, marked basis changes and the applicable transition or cross-edge relations. The project benchmark and independent-proof status are unchanged.
