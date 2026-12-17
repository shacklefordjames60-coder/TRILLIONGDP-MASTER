# JShackleford CMIE: exact powers of all second incidence factors in one sector

The [second incidence checkpoint](JS-HECKE-RANK-THREE-SECOND-INCIDENCE.md) forces one factor on the first contraction quotient. Here the same admissible sector forces a large power of **every** such cyclic factor. The remaining ambient dimension of this quotient is between 1/1025 and 1/1024 of its former bound.

Use the same uniform sector, with even internal degree A=floor(n/P²)+floor(n/(2P³)), odd internal degree b=n−1, and quotient binary degree D=PA+b. Fix the successive odd slots j=19,k=1 and the even target i=2. Let B be the integer lower bound on the defect numerator at the joint corner from the previous checkpoint (all other slots at their maximum exponents), V=q−1 and w=P^19. Then B>hV.

Write L=u_k v_j^(P²)−v_k u_j^(P²). At this even letter the two monomials of L change the defect numerator by exactly −w: the weights at the odd slots are P^17 and P^19, and P²·P^17=P^19. This is an exact homogeneity assertion for this one defect; it is not claimed at all letters. The formula uses the original affine constants −PA in W=E−PA throughout.

Suppose a compatible quotient polynomial already has L^d as a factor. The factor is a semi-invariant of the Levi, so every translate of its quotient has support satisfying the same defect numerator bound with allowance hV+d w. This follows from homogeneity and injective multiplication on every defect component. At the joint zero corner the lower bound is still B, because dividing by L changes the degree in only the two fixed slots. If B>hV+d w, the quotient is again missing the whole corner under every translate. The projective-orbit argument therefore forces another factor L. The degree guard remains valid, as the two-slot degree can only decrease. Consequently the original polynomial is divisible by
```
L^ceil((B−hV)/w).
```

The degree tuple and defect formula are invariant under shifting two letters. The same power is forced on the other nine cyclic neighboring odd slots. The factors are prime and distinct, so all these powers divide simultaneously. Writing d_* for this exponent, the remaining degree in each odd slot is D−(P²+1)d_*. Exact arithmetic verifies it is nonnegative at the sample prime. It also gives the strict ratio bound
```
1/1025 < [(D−(P²+1)d_*+1)/(D+1)]^10 < 1/1024.
```

**Next mode of attack:** make the margin B−hV a function of the sector degrees and estimate the combined contribution from sectors with positive margins. This checkpoint bounds the image in one simultaneous first quotient, not the kernels of the preceding quotient maps, not all sectors, and not RH.
