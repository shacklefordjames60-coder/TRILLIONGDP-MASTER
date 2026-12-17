// Source reference: lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207
// Source file: grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean
// Use within an upstream checkout and run its usual Lean build on the resulting candidate.
// STATUS: statically exercised transform; not typechecked. The caller supplies h_edge.
import { readFileSync } from "node:fs";

// JShackleford CMIE. Generate a local Lean refactor candidate from the pinned source.
// Invoke: node JS-HECKE-LOCAL-COLENGTH-CANDIDATE.mjs < upstream.lean > candidate.lean
// The output adds three declarations and leaves the original declarations intact.
function candidate(input) {
  const blocks = "(hr_pos : 0 < r) (hr_le : 2 * r ≤ k)";
  const edge = `(h_edge : ∀ {b b' : Exponents N k n → O}, T.IsEdgePairing b b' →
      ∃ (C : Submodule O (Exponents N k n → O))
        (S : Submodule (ResidueField O) (Exponents N k n → ResidueField O))
        (Av : Matrix (Exponents N k n) (Exponents N k n) O),
        T.IsEdgeCondition r (T.congruencePrecision k) θ b C S Av)`;
  const direct = `(hk : 2 ≤ k) ${blocks}
    (h_budget : (N * T.multinomialExponent k : ℝ) ≤ T.divisorConstant k n r)
    ${edge}`;
  function transplant(start, next, substitutions) {
    const i=input.indexOf(start), j=input.indexOf(next,i);
    if(i<0 || j<0 || input.indexOf(start,i+start.length)>=0) throw Error("Anchor changed: "+start);
    let clone=input.slice(i,j).trimEnd();
    for(const [a,b] of substitutions){
      const p=clone.indexOf(a);
      if(p<0 || clone.indexOf(a,p+a.length)>=0) throw Error("Unexpected source: "+a);
      clone=clone.replace(a,()=>b);
    }
    if(/h_large|\bsorry\b|\baxiom\b/.test(clone)) throw Error("Unexpected dependency remains");
    input=input.slice(0,j)+clone+"\n\n"+input.slice(j);
  }
  transplant("lemma IsLargeDegree.exists_basis_det_dvd ", "omit [IsDomain O] [ValuationRing O] [CharZero O] in\nvariable {T} in\n/-- The sums over the edges", [
    ["lemma IsLargeDegree.exists_basis_det_dvd {r : ℕ} {θ : ℝ} (h_large : T.IsLargeDegree k n r θ)", "lemma exists_basis_det_dvd_of_blocks {r : ℕ} "+blocks],
    ["h_large.block_pos h_large.two_mul_block_le", "hr_pos hr_le"]
  ]);
  transplant("lemma exists_colengthDvd_range_pairingMap_mul_edgeRestriction ", "/-! ### The theorem -/", [
    ["lemma exists_colengthDvd_range_pairingMap_mul_edgeRestriction ", "lemma exists_colengthDvd_range_pairingMap_mul_edgeRestriction_of_edge "],
    ["(h_large : T.IsLargeDegree k n r θ)", direct],
    ["T.exists_isEdgeCondition hp h_large hb", "h_edge hb"],
    ["h_large.exists_basis_det_dvd hp h_origin", "T.exists_basis_det_dvd_of_blocks hr_pos hr_le hp h_origin"],
    ["h_large.exists_basis_det_dvd hp h_dual", "T.exists_basis_det_dvd_of_blocks hr_pos hr_le hp h_dual"],
    ["hp h_large.two_le_rank hb", "hp hk hb"],
    ["    simpa [c₂] using h_large.mul_multinomialExponent_le_divisorConstant", "    dsimp only [c₂]\n    push_cast\n    exact mul_le_mul_of_nonneg_left h_budget (by norm_num)"]
  ]);
  transplant("theorem elementary_divisors ", "/-- The theorem on elementary divisors in terms of lengths.", [
    ["theorem elementary_divisors ", "theorem elementary_divisors_of_edge "],
    ["(h_large : T.IsLargeDegree k n r θ)", "(h_degree : n < T.q) "+direct],
    ["hp h_large.degree_lt_q", "hp h_degree"],
    ["T.exists_colengthDvd_range_pairingMap_mul_edgeRestriction hp h_large hb", "T.exists_colengthDvd_range_pairingMap_mul_edgeRestriction_of_edge hp hk hr_pos hr_le h_budget h_edge hb"]
  ]);
  return input;
}

process.stdout.write(candidate(readFileSync(0, "utf8")));
