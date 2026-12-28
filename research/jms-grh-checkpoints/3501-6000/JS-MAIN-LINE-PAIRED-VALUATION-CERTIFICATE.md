# JShackleford CMIE — paired main-line denominator and the all-place test lattice

Dec 28, 11:30 ET. Continuation of ceea3c55b385bddc778e0091d80b538ca68dc70c. Source-derived reduction plus exact split-prime model; no genuine principal-level form values, no fresh Lean replay, and no independent RH proof. Reconstructed benchmark 1048.26974 versus 2 unchanged.

## 1. Actual source quantifiers and an important correction

Read pinned leanprover-community/riemann-hypothesis 7debf309b516d638efd26ab3da8f8975bae00ac5:
- src/New/OneLift/TestedForms.lean: IsTestForm, DenominatorLe.
- src/New/Determinant/Twist/FitTwists.lean: HasDenominatorsLe.mainPair.
- src/New/Congruences/FitTwistsExist.lean: denominatorLe_span_trivialLift and exists_mFoldTwist_hasDenominatorsLe.
- src/New/Congruences/FirstOrder/DenominatorBound.lean: denominatorLe_clearingBound.

IsTestForm requires integrality at EVERY PadicPlace above the rational prime l, plus orthogonality to false lifts. It is not merely integrality at the one chosen embedding. Thus a finite conjugation-stable coefficient field K and the semilocal ring R of elements integral at every place over l is the appropriate conditional input for the main-line calculation. The earlier concern about freely multiplying test inputs by scalars unit at one split prime but arbitrarily nonintegral at the conjugate prime does not apply to the source's all-place condition. We must still prove a finite lattice presentation and compatibility with the source gauges; this has not been constructed.

The broader DenominatorLe includes a strong extra pairing condition against every all-place integral y', in addition to projection integrality and the determinant norm. The upstream argument uses denominatorLe_span_trivialLift, h_free (trivial class stabilizers at the chosen rank-one level), and norm_inner_starProjection_le. The upstream bound in exists_mFoldTwist_hasDenominatorsLe is clearingBound D l * log l + v_l(card StdClasses at chosenLevel) * log l. This is a specific dependency, not an independently replayed theorem.

## 2. Exact finite main-line test, conditional on source generators

Let z = trivialLift, z != 0, H=<z,z>, alpha_y=<z,y>/H (inner product conjugate-linear in first argument). Then P y = z alpha_y and
  <P x,P y> = conj(alpha_x) H alpha_y.
Take a verified finite all-place-integral test-form generating set y_1,...,y_n over R, with false-lift orthogonality preserved. In a conjugation-stable coefficient field with integer-normalized valuations v_w, let alpha_i=alpha_(y_i), and define m_w = min_i v_w(alpha_i), with v_w(0)=+infty. For all combinations over R, the valuation is at least the minimum by ultrametricity. Each nonzero minimum is attained by a generator. The two independently selected test inputs x and y give the sharp minimum
  min_(x,y) v_w(<P x,P y>) = v_w(H) + m_(conj w) + m_w.
(If all alpha_i vanish or z=0 the projected pairings are zero and the inequality is automatic.) At ramification degree e_w, a nonnegative sufficient and optimal per-place budget is
  beta_w = max(0, -v_w(H) - m_(conj w) - m_w) log(l)/e_w.
The budget for all places is the maximum, not their sum; the global source then sums prime budgets. Changes of line generator z -> c z shift H and the alpha profiles oppositely, leaving the pair valuation unchanged.

No need to enumerate n^2 projected pairs. Given all projection coefficient valuations, two linear scans and one H valuation replace n^2 products at one place (O(n) versus O(n^2), arithmetic-level operation counts, not a measured speedup). Testing only diagonal pairs can miss the true minimum at a split prime. Example m profiles (-3,0) and (0,-4) with H a unit: diagonal valuations -3,-4; mixed minimum -7. The two minima can occur in different generators. This is not a counterexample to the source theorem.

The source's strong pairing condition gives a second shortcut: on a nonzero one-dimensional Z, Lambda = lambda I. For admitted x and y, <x,Lambda P y> = lambda <P x,P y> by orthogonality of x-Px. Its integrality and v(lambda) bound give a one-factor estimate, not a two-factor square of a projection-only denominator. The source theorem has separate class-count terms; this simple scalar implication does not remove them from the actual global bound nor establish the full source witness. Projection-only clearing cannot be substituted for the stronger pairing condition.

## 3. Exact split-prime fixture

Q(i), 5=(2+i)(2-i), independent normalized valuations at the two conjugate factors. Integer Gaussian arithmetic: alpha=(2+i)^a(2-i)^b for a,b=-3,...,3; H=5^h for h=-2,...,2. For every ordered two-generator choice and h, build four actual Gaussian-rational products conj(alpha_i) H alpha_j and obtain their valuations via exact divisibility by (2+i) (numerator and denominator separately). 12,005 fixtures; 48,020 products checked; zero mismatches with the two-minimum formula; 4,410 fixtures have a strictly worse mixed-pair minimum than checking only diagonal pairings. These are not real theta-lift data.

## 4. Next smallest obligations

Obtain a verified finite generating family for the all-place-integral, false-lift-orthogonal main test forms or a certified upper lattice over the appropriate semilocal ring, and actual H and alpha values at both paired places. In parallel inspect the source point-form Gram pairing and class-stabilizer denominators for a directly computable bound on the all-place pairing, avoiding materialization of the full projected matrix. The finite theorem is reusable for split-prime lattice certification and Hermitian pairing denominator audits but application requires genuine input and is not a proof of RH. No change to reconstructed numerical benchmark.
