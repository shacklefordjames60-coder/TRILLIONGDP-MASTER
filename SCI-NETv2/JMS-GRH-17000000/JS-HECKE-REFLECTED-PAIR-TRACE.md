# JShackleford CMIE: reflected pair trace for the exact Hecke count

The [carry count](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/9393274b410502991f9be3eb5df18f7aeb88e568/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-CYCLIC-CARRY-COUNT.md) can be written using one parity kernel and no path flags. This exact identity identifies the paired operator to bound. It supplies no norm estimate.

## Eliminate carry flags by inclusion–exclusion

Each root chooses one of four tags, universally applied over the cycle:
- Z: zero digits, cutoff H, sign +.
- A: all digits allowed, cutoff H−1, sign +.
- Z′: zero digits, cutoff H−1, sign −.
- M′: maximal digits only, cutoff H−1, sign −.

For any closed digit path the signed weighting implements “accept the zero path at H; accept a mixed path at H−1; exclude the all-maximal path.” In detail the A contribution is canceled by Z′ on the all-zero path and by M′ on the all-maximal path. The two subtracted cases are disjoint because P≥2 and N≥2. Multiplying the choices across roots and summing expands exactly the product of those per-root indicators. The sign is assigned once per whole cycle, not once per letter. By carry uniqueness after excluding maximal paths, the signed sum counts each eligible exponent array once.

## Pair the parities by reflection

Let T(H,g) be the even transfer matrix on carry vectors at degree n with tag vector g, using source carries as rows and destination carries as columns. Let J reverse the order of root coordinates, and let rev reverse the root profile and tags. Reversing a letter's row vector changes the sign of each reversed adjacent difference. Replacing odd by even flips the sign a second time, and the distinguished entry in each defect becomes the right rather than the left entry. Thus the odd transfer is exactly J T(rev H,rev g) J, with identical multiplicities, admissible carries, digit classes and cutoff. For N even,
```
eligible_count = sum_g sign(g) *
  trace(( T(H,g) J T(rev H,rev g) J )^(N/2)).
```
This holds at fixed degree n in all letters; with different degrees use the corresponding kernel in each factor instead of a power. At symmetric H and g the summand reduces to trace((T(H,g)J)^N). In general one can reuse one even-kernel implementation but cannot replace the reflected data by the original or assume the paired matrix is symmetric. The [prefix-sum entry algorithm](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/dc8e44e9ae18a4a9bf3449939632cd7df42c1299/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-PREFIX-SUM-TRANSFER.md) applies to each entry.

**Verification scope.** Compared 19,719 direct odd transitions to reflected even transitions with exact integer arithmetic, varying rank, degree, cutoff, signed carries and digit restrictions. This tested the local reflection, not a symbolic bound on the powers or the actual Hecke matrix. The inclusion–exclusion follows from the path identity above.

**Next target.** Find a weighted comparison for the paired trace that respects the signed cancellations. Bounding all summands separately in absolute value may discard exactly the cancellation needed. The uniform combined Hecke bound and independent RH proof remain open.
