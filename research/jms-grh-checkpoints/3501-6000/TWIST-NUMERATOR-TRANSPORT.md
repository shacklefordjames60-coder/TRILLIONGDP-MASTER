# JShackleford CMIE — principal-level twist numerator transport

This is a source-audited continuation of checkpoints 3501–6000. The [comparison identity in the pinned source](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/OneLift/LiftVolumeHeight.lean#L141-L183) gives a smaller data request for comparing two twists at a chosen prime. It does not give the missing local integral bases or a genuine numerical example.

Fix j and pick one common source basis of the good forms, using injectivity of goodLift to transport it to each twist's image. Let H_theta be the Gram matrix of that transported basis and N_theta have entries <goodLift_theta(e_i), U_theta goodLift_theta(e_j)>. In the same transported matrix convention A_theta=H_theta^(-1)N_theta represents the orthogonally compressed operator. The comparison identity gives N_theta=rho_theta N_1, where rho_theta is the ratio of Hecke value products. This is a matrix identity, not just an equality of determinants. Over a common valued coefficient field and at a fixed embedding, when these determinants are nonzero,

    v(det A_theta)-v(det A_1)
      = d v(rho_theta) + v(det H_1)-v(det H_theta).

The pinned [norm determinant identity](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/OneLift/LiftVolumeHeight.lean#L626-L657) already gives the determinant relation in invariant form. Our source-side extraction reuses one numerator rather than recomputing its determinant for each twist. It does not certify integral-basis transport across twists. For a local clearing cost rather than the signed determinant, H_theta's Smith coordinates and the numerator residues from the actual integral lattice are still needed.

## Paired valuation, not a square of one p-adic modulus

The pinned expression is rho_theta = (c_1 conjugate(c_1))/(c_theta conjugate(c_theta)), with c the twist factor. To exploit it arithmetically one needs twist factors in an identified algebraic coefficient field and a specified embedding into a valued extension. Then

    v(rho_theta) = v(c_1)+v(conjugate(c_1))
                  -v(c_theta)-v(conjugate(c_theta)).

Here conjugation acts *before* applying the chosen p-adic embedding. At a split prime the two terms can differ. For c=2+i at p=5, choose the root of i^2=-1 with i≡2 mod 5. Then v(2+i)=0, v(2-i)=1, since their product is 5. Hence v(c conjugate(c))=1, not 0 (or 2 at the conjugate embedding). Only an extra invariance argument would justify doubling one valuation.

Tested 5,832 exact Gaussian-integer examples at six split primes using Hensel lifts. All satisfied the paired formula; doubling only the chosen valuation failed in 762 cases. These are local arithmetic fixtures, not genuine twist-factor values.

Next mode of attack: pin one concrete j, principal-level prime and admissible twist; export both conjugate valuations of each twist factor and the two Gram determinants in compatible bases. If finite residue clearing is required, export the integral-lattice comparison as a separate obligation. No new bound, Lean replay or independent RH/GRH proof.
