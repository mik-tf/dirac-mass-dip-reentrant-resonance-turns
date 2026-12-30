import Mathlib

namespace DiracMassDip

/-- 1. Exact Hardy and large-d Riccati differential identities for W(t) = (1 - t^2)^{-1}. -/
theorem hardy_pair (t a b W : ℝ) (ht : t ^ 2 < 1) (hb : 2 * b = a - 1)
    (hWdef : W = (1 - t ^ 2)⁻¹) :
    (W + 2 * t ^ 2 * W ^ 2) - (t * W) ^ 2 = W ^ 2 ∧
      (2 * W + 4 * t ^ 2 * W ^ 2 - b) - (2 * t * W - b * t) ^ 2 =
        2 * a * W - 5 * b - b ^ 2 * t ^ 2 := by
  have hden : 1 - t ^ 2 ≠ 0 := by linarith
  have hW : (1 - t ^ 2) * W = 1 := by rw [hWdef]; exact mul_inv_cancel₀ hden
  have htsq : t ^ 2 * W = W - 1 := by
    calc
      t ^ 2 * W = (1 - (1 - t ^ 2)) * W := by ring
      _ = W - (1 - t ^ 2) * W := by ring
      _ = W - 1 := by rw [hW]
  have ha : a = 2 * b + 1 := by linarith
  constructor
  · calc
      (W + 2 * t ^ 2 * W ^ 2) - (t * W) ^ 2
          = W + (t ^ 2 * W) * W := by ring
      _ = W + (W - 1) * W := by rw [htsq]
      _ = W ^ 2 := by ring
  · calc
      (2 * W + 4 * t ^ 2 * W ^ 2 - b) - (2 * t * W - b * t) ^ 2
          = 2 * W - b + 4 * b * (t ^ 2 * W) - b ^ 2 * t ^ 2 := by ring
      _ = 2 * W - b + 4 * b * (W - 1) - b ^ 2 * t ^ 2 := by rw [htsq]
      _ = 2 * (2 * b + 1) * W - 5 * b - b ^ 2 * t ^ 2 := by ring
      _ = 2 * a * W - 5 * b - b ^ 2 * t ^ 2 := by rw [ha]

/-- 2. Rational witnesses separating birth (v = 2/5) and diving (v = 20/7) ground levels. -/
theorem birth_dive_separation (T A : ℝ) (hA : 1 ≤ A) (hT : A ^ 2 ≤ T)
    (hT_pi : (314 / 100 : ℝ) ^ 2 / 4 ≤ T) :
    (0 < T - 2 * (2 / 5 : ℝ) * A - (2 / 5) ^ 2) ∧
      ((5 / 2 : ℝ) - 2 * (7 / 5) * (5 / 4) + 1 - (2 / 5) ^ 2 = -(4 / 25 : ℝ)) ∧
      (0 < (8 : ℝ) ^ 2 - (2 / 5) ^ 2 - 5 * ((2 / 5 + 8 - 1) / 2) - ((2 / 5 + 8 - 1) / 2) ^ 2) ∧
      (0 < T + 2 * (20 / 7 : ℝ) * A - (20 / 7) ^ 2) ∧
      ((5 / 2 : ℝ) + 2 * (20 / 7 - 1) * (5 / 4) + 1 - (20 / 7) ^ 2 = -(1 / 49 : ℝ)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · nlinarith
  · norm_num
  · norm_num
  · linarith
  · norm_num

/-- 3. Strict monotonicity of the divided diving form D(d, d+r)/r. -/
theorem dive_strict_order (r s T : ℝ) (hr : 0 < r) (hrs : r < s) (hT : 0 < T) :
    T / r - r - (T / s - s) = (s - r) * (1 + T / (r * s)) ∧
      s - r < T / r - r - (T / s - s) := by
  have hs : 0 < s := lt_trans hr hrs
  have hr0 : r ≠ 0 := ne_of_gt hr
  have hs0 : s ≠ 0 := ne_of_gt hs
  have hrs0 : r * s ≠ 0 := mul_ne_zero hr0 hs0
  have hid : T / r - r - (T / s - s) = (s - r) * (1 + T / (r * s)) := by
    field_simp
    ring
  refine ⟨hid, ?_⟩
  rw [hid]
  have hpos : 0 < T / (r * s) := div_pos hT (mul_pos hr hs)
  have hdiff : 0 < s - r := sub_pos.mpr hrs
  nlinarith

/-- 4. Sub-soluble positivity identity excluding D(d, v) zero modes on 0 <= v <= d. -/
theorem dive_subsoluble_positivity (W d v : ℝ) (hv : 0 ≤ v) (hvd : v ≤ d) :
    W ^ 2 - 2 * (d - v) * W + d ^ 2 - v ^ 2 = (W - (d - v)) ^ 2 + 2 * v * (d - v) ∧
      0 ≤ (W - (d - v)) ^ 2 + 2 * v * (d - v) := by
  constructor
  · ring
  · have h1 : 0 ≤ (W - (d - v)) ^ 2 := sq_nonneg _
    have h2 : 0 ≤ d - v := sub_nonneg.mpr hvd
    nlinarith

/-- 5. Half-line Volterra determinant slope signs at E = +1 (birth) and E = -1 (diving). -/
theorem threshold_orientation
    (w0 dk_u dv_u u0 dk_w dv_w I_plus I_minus dkappa_birth dkappa_dive : ℝ)
    (hIp : 0 < I_plus) (hIm : 0 < I_minus)
    (hkb : -w0 * dk_u = -(1 / 2 : ℝ)) (hvb : -w0 * dv_u = I_plus)
    (hfb : dv_u + dk_u * dkappa_birth = 0)
    (hkd : u0 * dk_w = 1 / 2) (hvd : u0 * dv_w = I_minus)
    (hfd : dv_w + dk_w * dkappa_dive = 0) :
    dkappa_birth = 2 * I_plus ∧ 0 < dkappa_birth ∧
      dkappa_dive = -(2 * I_minus) ∧ dkappa_dive < 0 := by
  have hb_eq : dkappa_birth = 2 * I_plus := by
    have hmul : -w0 * (dv_u + dk_u * dkappa_birth) = 0 := by rw [hfb, mul_zero]
    have hlin : -w0 * dv_u + (-w0 * dk_u) * dkappa_birth = 0 := by linarith
    rw [hvb, hkb] at hlin
    linarith
  have hd_eq : dkappa_dive = -(2 * I_minus) := by
    have hmul : u0 * (dv_w + dk_w * dkappa_dive) = 0 := by rw [hfd, mul_zero]
    have hlin : u0 * dv_w + (u0 * dk_w) * dkappa_dive = 0 := by linarith
    rw [hvd, hkd] at hlin
    linarith
  refine ⟨hb_eq, ?_, hd_eq, ?_⟩
  · linarith
  · linarith

/-- 6. Continuous-curve IVT double crossing and non-monotonicity from U-shaped witnesses. -/
theorem reentrant_double_crossing (v : ℝ → ℝ) (a b c y : ℝ)
    (hab : a < b) (hbc : b < c) (hcont : ContinuousOn v (Set.Icc a c))
    (hva : y < v a) (hvb : v b < y) (hvc : y < v c) :
    (∃ x1 ∈ Set.Ioo a b, v x1 = y) ∧
      (∃ x2 ∈ Set.Ioo b c, v x2 = y) ∧
      ¬ MonotoneOn v (Set.Icc a c) ∧
      ¬ AntitoneOn v (Set.Icc a c) := by
  have hac : a ≤ c := le_of_lt (lt_trans hab hbc)
  have ha_mem : a ∈ Set.Icc a c := ⟨le_rfl, hac⟩
  have hb_mem : b ∈ Set.Icc a c := ⟨le_of_lt hab, le_of_lt hbc⟩
  have hc_mem : c ∈ Set.Icc a c := ⟨hac, le_rfl⟩
  have hcont_ab : ContinuousOn v (Set.Icc a b) :=
    hcont.mono (Set.Icc_subset_Icc_right (le_of_lt hbc))
  have hcont_bc : ContinuousOn v (Set.Icc b c) :=
    hcont.mono (Set.Icc_subset_Icc_left (le_of_lt hab))
  have hx1 : ∃ x1 ∈ Set.Ioo a b, v x1 = y := by
    have hy : y ∈ Set.Ioo (v b) (v a) := ⟨hvb, hva⟩
    exact intermediate_value_Ioo' (le_of_lt hab) hcont_ab hy
  have hx2 : ∃ x2 ∈ Set.Ioo b c, v x2 = y := by
    have hy : y ∈ Set.Ioo (v b) (v c) := ⟨hvb, hvc⟩
    exact intermediate_value_Ioo (le_of_lt hbc) hcont_bc hy
  refine ⟨hx1, hx2, ?_, ?_⟩
  · intro hmono
    have hle := hmono ha_mem hb_mem (le_of_lt hab)
    linarith
  · intro hanti
    have hle := hanti hb_mem hc_mem (le_of_lt hbc)
    linarith

end DiracMassDip
