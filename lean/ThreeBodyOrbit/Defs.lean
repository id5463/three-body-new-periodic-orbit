/-
Definitions for the Newtonian three-body problem with arbitrary positive masses.

These are the definitions used in the statement of the computer-assisted existence
theorem for the periodic orbit reported in this repository
(masses (1, 1, 11/10); initial data in ../orbit.json).
-/
import Mathlib.Analysis.Calculus.Deriv.Basic
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Calculus.ContDiff.Defs
import Mathlib.Analysis.Normed.Field.Basic

namespace ThreeBody

open Complex

/-- The masses of the three bodies: m₀ = 1, m₁ = 1, m₂ = 11/10. -/
noncomputable def mass : Fin 3 → ℝ := ![1, 1, (11 : ℝ) / 10]

/-- Newtonian acceleration of body `i` in the planar three-body problem, G = 1. -/
noncomputable def accel (q : Fin 3 → ℂ) (i : Fin 3) : ℂ :=
  ∑ j ∈ Finset.univ.erase i, ((mass j : ℝ) : ℂ) * (q j - q i) / ((‖q j - q i‖ ^ 3 : ℝ) : ℂ)

/-- `q` is a collision-free classical (C²) solution of Newton's equations for all times. -/
def IsSolution (q : ℝ → Fin 3 → ℂ) : Prop :=
  (∀ t, ∀ i j, i ≠ j → q t i ≠ q t j) ∧
  (∀ i, ContDiff ℝ 2 (fun t => q t i)) ∧
  (∀ t i, deriv (deriv fun s => q s i) t = accel (q t) i)

/-- A collision-free periodic solution of period `T > 0`. -/
def IsPeriodicSolution (q : ℝ → Fin 3 → ℂ) (T : ℝ) : Prop :=
  IsSolution q ∧ 0 < T ∧ ∀ t, q (t + T) = q t

end ThreeBody
