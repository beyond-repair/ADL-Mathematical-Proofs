/-
  UNPROVED SKELETON. Cycle 1, 2026-12-12.

  Every theorem below ends in `sorry`. `sorry` is not a proof.
  This file was not compiled in cycle 1: no Lean toolchain was run.
  Do not import these declarations as lemmas. Do not cite them as evidence.
  A future cycle may replace each `sorry` with a real proof of the algebraic
  statement named in the docstring, and only that statement.

  The statements are conditional on the provisional ansatz
    W(n) = W * exp(ξ * (n - n₀))
  with research pins W = 0.08, ξ = 0.23, n₀ = 3.
  Those pins are not theorems. W = 0.08 is not a physical constant.
  Nothing here is a propulsion statement or a momentum-closure proof.

  Human-readable arguments live in
    proofs/ware-constant-recursion-derivation.md
  and are checked, at the level of computer algebra, by
    notebooks/ware-constant-symbolic.py.
-/

namespace ADL.WareRecursion

/-- Carrier left abstract so this skeleton imports nothing.
    UNPROVED PLACEHOLDER. Not a construction of the real exponential. -/
opaque Carrier : Type

/-- UNPROVED PLACEHOLDER. Not the real exponential. -/
opaque exp : Carrier → Carrier

/-- Research-convention pin. UNPROVED PLACEHOLDER. Not a derived constant. -/
opaque wPin : Carrier

/-- Unvalidated exponent parameter. UNPROVED PLACEHOLDER. -/
opaque xi : Carrier

/-- Normalization index. UNPROVED PLACEHOLDER. -/
opaque n0 : Carrier

/-- The ansatz as a function symbol. UNPROVED PLACEHOLDER.
    The equation that should define it is not proved in this file. -/
opaque W : Carrier → Carrier

/-- UNPROVED PLACEHOLDER. Intended statement: W(n₀) = wPin,
    by exp(0) = 1, which is normalization rather than validation. -/
theorem normalization_placeholder : W n0 = wPin := sorry

/-- UNPROVED PLACEHOLDER. Intended statement: W(n+1) / W(n) = exp(ξ)
    whenever W(n) ≠ 0. `Carrier` has no addition or division yet, so the
    type below is only an obligation marker. A proof of `True` would not
    be that ratio. -/
theorem step_ratio_placeholder : True := sorry

/-- UNPROVED PLACEHOLDER. Intended statement: dW/dn = ξ * W(n).
    No derivative is defined on `Carrier` yet, so the type above is not even
    the intended statement. The name records the obligation. Replacing `sorry`
    without changing the type would not discharge it. -/
theorem derivative_placeholder : True := sorry

/-- UNPROVED PLACEHOLDER. Intended statement: if wPin > 0 and ξ > 0 then
    n ↦ W(n) is strictly increasing. Order is not defined on `Carrier` yet. -/
theorem monotonicity_placeholder : True := sorry

/-- UNPROVED PLACEHOLDER. Intended statement: ln W(n) = ln(wPin) + ξ*(n-n₀). -/
theorem log_linearity_placeholder : True := sorry

/-- UNPROVED PLACEHOLDER. Intended statement: the (n-1) indexing is not the
    same function as W. -/
theorem deprecated_index_placeholder : True := sorry

/-- UNPROVED PLACEHOLDER. Intended statement: wPin ≠ 1/(4π).
    This file does not identify wPin with a real number, so it cannot host
    that inequality yet. -/
theorem distinct_from_wstar_placeholder : True := sorry

/-- UNPROVED PLACEHOLDER. Intended statement: a dimensionful index together
    with a pure-number ξ makes the exponent ill-typed. -/
theorem dimensional_consistency_placeholder : True := sorry

/-- Kept false until a toolchain has accepted this file with no `sorry`.
    Rewriting the flag without removing every `sorry` is a false report. -/
def machineChecked : Bool := false

end ADL.WareRecursion
