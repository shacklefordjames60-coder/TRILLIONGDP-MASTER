import { readFileSync } from "node:fs";

// JShackleford CMIE. Adds the rank-two-compatible edge-witness constructor
// at the averaging/counting seam of the pinned ElementaryDivisorTheorem.lean.
// Usage: node JS-HECKE-EDGE-WITNESS-CANDIDATE.mjs < source.lean > candidate.lean
// Can run on the pinned source or the output of JS-HECKE-LOCAL-COLENGTH-CANDIDATE.mjs.
// STATUS: static generator replayed; Lean typechecking and concrete count proof pending.
function candidate(input) {
  const start = "theorem exists_isEdgeCondition ";
  const end = "/-! ### The operator and its factorization -/";
  const i=input.indexOf(start), j=input.indexOf(end,i);
  if(i<0 || j<0 || input.includes("theorem exists_isEdgeCondition_of_residue_count ")) throw Error("Unexpected source");
  const header=`(hk : 2 ≤ k) (hr_pos : 0 < r) (hr_le : 2 * r ≤ k)
    (h_average : ∀ ell : ℕ, ell + ell = N → N * k * (ell + 2) * n + n + k < T.P ^ ell)
    (h_count : ∀ a R : Fin k, (R : ℕ) = r → (a : ℕ) + 1 = R.val →
      ((parahoric W (twoBlock k R)).index * finrank (ResidueField O)
        ((T.map (residue O)).defectConditions n a R ⊥
          (3 * defectThreshold k (T.congruencePrecision k))) : ℝ) ≤
        (1 + θ) * Fintype.card (Exponents N k n))`;
  let body=input.slice(i,j).trimEnd();
  const edits=[
    [start,"theorem exists_isEdgeCondition_of_residue_count "],
    ["(h_large : T.IsLargeDegree k n r θ)",header],
    ["  have hr_pos : 0 < r := h_large.block_pos\n",""],
    ["T.two_le_mul_multinomialExponent h_large.two_le_rank","T.two_le_mul_multinomialExponent hk"],
    ["lift r to Fin k using by linarith [h_large.two_mul_block_le]","lift r to Fin k using by linarith [hr_le]"],
    ["(h_large.mul_degree_add_lt_P_pow T.card_isEven_add_self) hb c","(h_average _ T.card_isEven_add_self) hb c"]
  ];
  for(const [from,to] of edits){
    const pos=body.indexOf(from);
    if(pos<0||body.indexOf(from,pos+from.length)>=0) throw Error("Unexpected anchor: "+from);
    body=body.replace(from,()=>to);
  }
  const p=body.indexOf(" := by\n    have h_rank :"), endProof=body.indexOf("\n  exact ⟨C, S, Av,",p);
  if(p<0 || endProof<0) throw Error("Unexpected count proof");
  body=body.slice(0,p)+" := by\n    simpa [S, c] using h_count a r rfl ha"+body.slice(endProof);
  if(/h_large|\bsorry\b/.test(body)) throw Error("Old dependency or placeholder left in candidate");
  return input.slice(0,j)+body+"\n\n"+input.slice(j);
}

process.stdout.write(candidate(readFileSync(0,"utf8")));
