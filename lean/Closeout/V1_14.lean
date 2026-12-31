import Mathlib.Data.Real.Basic
import Mathlib.Tactic.NormNum

theorem life_agency_offset
    (theta_life k_local k_geo : ℝ)
    (h_def : theta_life = k_local - k_geo)
    (h_local : k_local = 5.29)
    (h_geo : k_geo = 5.09) :
    theta_life = 0.20 := by
  rw [h_def, h_local, h_geo]
  norm_num
