module

/-
  Cycle 2, 2026-12-13.

  Machine-checked identities of the provisional ansatz
    ansatz(w, ξ, n₀)(n) = w * exp(ξ * (n - n₀)).
  The proofs use Mathlib's real exponential. They are not a construction of
  a physical constant.

  The written pins are definitions, encoding the terminating decimals
  0.08 = 2/25 and 0.23 = 23/100, with n₀ = 3. They are not axioms.
  `W(3) = 2/25` is the normalization identity for that encoding.
  It does not validate the pin.

  Nothing in this file is a propulsion statement, a momentum-closure
  proof, or a unit assignment for χ_vac, Ψ_info, or T_eff.
-/

public import Mathlib.Analysis.Calculus.Deriv.MeanValue
public import Mathlib.Analysis.Real.Pi.Irrational
public import Mathlib.Analysis.SpecialFunctions.ExpDeriv
public import Mathlib.Analysis.SpecialFunctions.Log.Basic
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.NormNum
public import Mathlib.Tactic.Ring

noncomputable section
public section

namespace ADL.WareRecursion

/-- Provisional ansatz. `w`, `ξ`, and `n₀` are parameters, not derived constants. -/
def ansatz (w ξ n0 n : ℝ) : ℝ :=
  w * Real.exp (ξ * (n - n0))

/-! ### Identities for arbitrary parameters -/

theorem ansatz_normalization (w ξ n0 : ℝ) : ansatz w ξ n0 n0 = w := by
  unfold ansatz
  rw [sub_self, mul_zero, Real.exp_zero, mul_one]

theorem hasDerivAt_affine_exponent (ξ n0 n : ℝ) :
    HasDerivAt (fun n : ℝ => ξ * (n - n0)) ξ n := by
  simpa using ((hasDerivAt_id n).sub_const n0).const_mul ξ

theorem ansatz_step_mul (w ξ n0 n : ℝ) :
    ansatz w ξ n0 (n + 1) = Real.exp ξ * ansatz w ξ n0 n := by
  unfold ansatz
  have harg : ξ * ((n + 1) - n0) = ξ + ξ * (n - n0) := by ring
  rw [harg, Real.exp_add]
  ring

/-- The one-step ratio. Division needs `w ≠ 0`; the multiplicative form does not. -/
theorem ansatz_step_ratio (w ξ n0 n : ℝ) (hw : w ≠ 0) :
    ansatz w ξ n0 (n + 1) / ansatz w ξ n0 n = Real.exp ξ := by
  have hne : ansatz w ξ n0 n ≠ 0 := by
    unfold ansatz
    exact mul_ne_zero hw (Real.exp_ne_zero _)
  rw [ansatz_step_mul, mul_div_cancel_right₀ _ hne]

theorem hasDerivAt_ansatz (w ξ n0 n : ℝ) :
    HasDerivAt (ansatz w ξ n0) (ξ * ansatz w ξ n0 n) n := by
  unfold ansatz
  have hexp : HasDerivAt (fun n : ℝ => Real.exp (ξ * (n - n0)))
      (Real.exp (ξ * (n - n0)) * ξ) n :=
    (hasDerivAt_affine_exponent ξ n0 n).exp
  convert hexp.const_mul w using 1
  ring

theorem deriv_ansatz (w ξ n0 : ℝ) :
    deriv (ansatz w ξ n0) = fun n => ξ * ansatz w ξ n0 n :=
  funext fun n => (hasDerivAt_ansatz w ξ n0 n).deriv

theorem hasDerivAt_second (w ξ n0 n : ℝ) :
    HasDerivAt (fun n => ξ * ansatz w ξ n0 n) (ξ ^ 2 * ansatz w ξ n0 n) n := by
  convert (hasDerivAt_ansatz w ξ n0 n).const_mul ξ using 1
  ring

theorem second_deriv_ansatz (w ξ n0 : ℝ) :
    deriv (deriv (ansatz w ξ n0)) = fun n => ξ ^ 2 * ansatz w ξ n0 n := by
  funext n
  rw [deriv_ansatz]
  exact (hasDerivAt_second w ξ n0 n).deriv

theorem ansatz_pos (w ξ n0 n : ℝ) (hw : 0 < w) : 0 < ansatz w ξ n0 n := by
  unfold ansatz
  exact mul_pos hw (Real.exp_pos _)

/-- Log-linearity. The hypothesis `0 < w` keeps the identity off Mathlib's
    extension of `Real.log` through nonpositive junk values. -/
theorem ansatz_log_linear (w ξ n0 n : ℝ) (hw : 0 < w) :
    Real.log (ansatz w ξ n0 n) = Real.log w + ξ * (n - n0) := by
  unfold ansatz
  rw [Real.log_mul hw.ne' (Real.exp_ne_zero _), Real.log_exp]

theorem hasDerivAt_log_ansatz (w ξ n0 n : ℝ) (hw : 0 < w) :
    HasDerivAt (fun n => Real.log (ansatz w ξ n0 n)) ξ n := by
  have hfun :
      (fun n => Real.log (ansatz w ξ n0 n)) = fun n => Real.log w + ξ * (n - n0) :=
    funext fun n => ansatz_log_linear w ξ n0 n hw
  rw [hfun]
  convert (hasDerivAt_const n (Real.log w)).add (hasDerivAt_affine_exponent ξ n0 n) using 1
  ring

/-- Logarithmic derivative: `d/dn log(ansatz) = ξ` whenever `w > 0`. -/
theorem deriv_log_ansatz (w ξ n0 : ℝ) (hw : 0 < w) :
    deriv (fun n => Real.log (ansatz w ξ n0 n)) = fun _ => ξ :=
  funext fun n => (hasDerivAt_log_ansatz w ξ n0 n hw).deriv

/-- Monotonicity under the sign hypotheses, from `d(ansatz)/dn = ξ * ansatz > 0`. -/
theorem strictMono_ansatz (w ξ n0 : ℝ) (hw : 0 < w) (hξ : 0 < ξ) :
    StrictMono (ansatz w ξ n0) :=
  strictMono_of_hasDerivAt_pos (fun n => hasDerivAt_ansatz w ξ n0 n)
    fun n => mul_pos hξ (ansatz_pos w ξ n0 n hw)

/-- The sign hypothesis on `ξ` is necessary. A negative coefficient reverses the inequality. -/
theorem not_strictMono_of_neg_xi (w ξ n0 : ℝ) (hw : 0 < w) (hξ : ξ < 0) :
    ¬ StrictMono (ansatz w ξ n0) := by
  intro hmono
  have hlt : ansatz w ξ n0 0 < ansatz w ξ n0 1 := hmono (by norm_num : (0 : ℝ) < 1)
  have hexp : Real.exp ξ < 1 := by
    rw [← Real.exp_zero]
    exact Real.exp_strictMono hξ
  have hstep : ansatz w ξ n0 1 = Real.exp ξ * ansatz w ξ n0 0 := by
    simpa using ansatz_step_mul w ξ n0 0
  have hdown : ansatz w ξ n0 1 < ansatz w ξ n0 0 := by
    rw [hstep]
    have hmul := mul_lt_mul_of_pos_right hexp (ansatz_pos w ξ n0 0 hw)
    simpa [one_mul] using hmul
  exact lt_asymm hdown hlt

/-! ### Written pins

These definitions encode the decimals in A1-WC-01 and A4-WC-02.
They are not axioms of nature and not theorems. -/

/-- Research-convention encoding of the written decimal `0.08`. -/
def wPin : ℝ := 2 / 25

/-- Encoding of the written decimal `0.23`. Unvalidated parameter. -/
def xiPin : ℝ := 23 / 100

/-- Normalization index of the written ansatz. -/
def n0Pin : ℝ := 3

/-- The ansatz at the written pins. -/
def W (n : ℝ) : ℝ :=
  ansatz wPin xiPin n0Pin n

theorem wPin_pos : 0 < wPin := by
  norm_num [wPin]

theorem xiPin_pos : 0 < xiPin := by
  norm_num [xiPin]

theorem wPin_ne_zero : wPin ≠ 0 :=
  wPin_pos.ne'

theorem normalization_W : W n0Pin = wPin := by
  simpa [W] using ansatz_normalization wPin xiPin n0Pin

/-- `W(3) = 2/25`, the exact encoding of the normalization `W(3) = 0.08`. -/
theorem normalization_W_three : W 3 = 2 / 25 := by
  have hn : n0Pin = 3 := rfl
  simpa [W, wPin, hn] using ansatz_normalization wPin xiPin n0Pin

theorem step_ratio_W (n : ℝ) : W (n + 1) / W n = Real.exp xiPin := by
  simpa [W] using ansatz_step_ratio wPin xiPin n0Pin n wPin_ne_zero

theorem deriv_W : deriv W = fun n => xiPin * W n := by
  unfold W
  exact deriv_ansatz wPin xiPin n0Pin

theorem second_deriv_W : deriv (deriv W) = fun n => xiPin ^ 2 * W n := by
  unfold W
  exact second_deriv_ansatz wPin xiPin n0Pin

theorem log_linear_W (n : ℝ) :
    Real.log (W n) = Real.log wPin + xiPin * (n - n0Pin) :=
  ansatz_log_linear wPin xiPin n0Pin n wPin_pos

theorem log_deriv_W : deriv (fun n => Real.log (W n)) = fun _ => xiPin := by
  simpa [W] using deriv_log_ansatz wPin xiPin n0Pin wPin_pos

theorem strictMono_W : StrictMono W :=
  strictMono_ansatz wPin xiPin n0Pin wPin_pos xiPin_pos

theorem W_pos (n : ℝ) : 0 < W n :=
  ansatz_pos wPin xiPin n0Pin n wPin_pos

/-! ### Deprecated indexing and separation from `W⋆` -/

/-- The out-of-scope indexing `w * exp(ξ * (n - 1))`, at the written pins. -/
def Wdep (n : ℝ) : ℝ :=
  wPin * Real.exp (xiPin * (n - 1))

theorem deprecated_factor (n : ℝ) : Wdep n = Real.exp (2 * xiPin) * W n := by
  unfold Wdep W ansatz
  have harg : xiPin * (n - 1) = xiPin * (n - n0Pin) + 2 * xiPin := by
    simp only [n0Pin]
    ring
  rw [harg, Real.exp_add]
  ring

theorem exp_two_xiPin_ne_one : Real.exp (2 * xiPin) ≠ 1 := by
  intro h
  rw [← Real.exp_zero] at h
  have hzero : 2 * xiPin = 0 := Real.exp_injective h
  have : xiPin = 0 := by linarith
  exact ne_of_gt xiPin_pos this

theorem deprecated_ne (n : ℝ) : Wdep n ≠ W n := by
  intro h
  have hfac : Real.exp (2 * xiPin) * W n = W n := by
    simpa [deprecated_factor] using h
  have : Real.exp (2 * xiPin) = 1 := by
    have hW : W n ≠ 0 := (W_pos n).ne'
    exact mul_right_cancel₀ hW (by simpa [mul_comm] using hfac)
  exact exp_two_xiPin_ne_one this

/-- External symbol `1 / (4π)`. Not a pin of the ansatz. -/
def wStar : ℝ :=
  1 / (4 * Real.pi)

theorem wPin_sub_wStar : wPin - wStar = (8 * Real.pi - 25) / (100 * Real.pi) := by
  unfold wPin wStar
  field_simp
  ring

/-- `W ≠ W⋆`, because equality would force `π = 25/8`. -/
theorem wPin_ne_wStar : wPin ≠ wStar := by
  intro h
  have h0 : (8 * Real.pi - 25) / (100 * Real.pi) = 0 := by
    simpa [wPin_sub_wStar] using sub_eq_zero.mpr h
  have hnum : 8 * Real.pi - 25 = 0 := by
    field_simp at h0
    simpa using h0
  have hpi : Real.pi = (25 : ℤ) / 8 := by
    linarith
  exact irrational_pi.ne_rational 25 8 hpi

/--
True when this module has been accepted by a Lean toolchain with no `sorry`.
The flag is a report of that algebraic check. It is not a physical claim.
Rewriting it without a recorded compile is a false report.
-/
def machineChecked : Bool :=
  true

end ADL.WareRecursion

end
end
