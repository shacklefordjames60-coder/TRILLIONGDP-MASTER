import Mathlib
namespace CMIE

/-- A third multiplication by the coordinate in the Hermite recurrence.
    h is the value of He_k, and the neighboring values are abstract inputs. -/
theorem hermite_three_step (x k a b c h d e f : ℝ)
    (h1 : x*h = d+k*c)
    (h2 : x*d = e+(k+1)*h)
    (h3 : x*c = h+(k-1)*b)
    (h4 : x*e = f+(k+2)*d)
    (h5 : x*b = c+(k-2)*a) :
    x^3*h = f+3*(k+1)*d+3*k^2*c+k*(k-1)*(k-2)*a := by
  have hx2 : x^2*h = e+(2*k+1)*h+k*(k-1)*b := by
    calc
      x^2*h = x*(x*h) := by ring
      _ = x*(d+k*c) := by rw [h1]
      _ = x*d+k*(x*c) := by ring
      _ = _ := by rw [h2,h3]; ring
  calc
    x^3*h = x*(x^2*h) := by ring
    _ = x*(e+(2*k+1)*h+k*(k-1)*b) := by rw [hx2]
    _ = x*e+(2*k+1)*(x*h)+k*(k-1)*(x*b) := by ring
    _ = _ := by rw [h4,h1,h5]; ring

/-- If variance is nonnegative, a trigamma upper bound controls
    the negative second derivative. The analytic identity is a hypothesis. -/
theorem negative_curvature_cap (g v p cap : ℝ)
    (hg : g = 4*v-p) (hv : 0 ≤ v) (hp : p ≤ cap) :
    -g ≤ cap := by linarith

/-- The elementary exponential tangent bound implies the deficit estimate.
    The tangent inequality is an explicit input. -/
theorem quadratic_deficit_cap (ell expneg cap : ℝ)
    (hexp : 1-ell ≤ expneg) (hcap : ell ≤ cap) :
    1-expneg ≤ cap := by linarith

#print axioms hermite_three_step
#print axioms negative_curvature_cap
#print axioms quadratic_deficit_cap
end CMIE
