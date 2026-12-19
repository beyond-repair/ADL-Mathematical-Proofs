#!/usr/bin/env python3
"""Symbolic checks for the provisional Ware recursion ansatz.

The object under study is the definition

    W(n) = W * exp(ξ * (n - n_0))

with the written pins W = 0.08, ξ = 0.23, n_0 = 3. Those pins are encoded
exactly as the terminating decimals W = 2/25 and ξ = 23/100. The encoding
is arithmetic. It is not a derivation of either parameter.

Passing this module verifies identities of that definition. It does not
show that any physical quantity obeys the formula, and it does not promote
W = 0.08 from a research convention to a physical constant.

Sibling code names, recorded so this file does not invent a second symbol:
  W    <-> W0 in m2-renormalization-law
  ξ    <-> XI
  n_0  <-> N_PIN
W_star = 1/(4π) is a different quantity and is never substituted for W.
"""

from __future__ import annotations

import sympy as sp

# Written decimals, encoded exactly. Not derived rationals.
W_PIN = sp.Rational(2, 25)  # 0.08
XI = sp.Rational(23, 100)  # 0.23
N0 = sp.Integer(3)
# Quoted from m2-renormalization-law as GHOST_BOUND = 0.125.
# 0.125 = 1/8 exactly. Model-internal quote, not a theorem of this file.
GHOST_BOUND = sp.Rational(1, 8)
W_STAR = 1 / (4 * sp.pi)

N = sp.symbols("n", real=True)


def W(n):
    """Ansatz evaluated at n. n may be a number or a SymPy expression."""
    return W_PIN * sp.exp(XI * (n - N0))


def deprecated_W(n):
    """Indexing excluded from new work: W * exp(ξ * (n - 1))."""
    return W_PIN * sp.exp(XI * (n - 1))


def exp_series_bounds(x: sp.Rational, n_terms: int) -> tuple[sp.Rational, sp.Rational]:
    """Rational lower and upper bounds for exp(x) with 0 < x < 1.

    The partial sum of the Taylor series is a lower bound. The remainder
    after that sum is smaller than a geometric series of ratio x, which
    supplies the upper bound. Both bounds are exact rationals.
    """
    if not (sp.Integer(0) < x < sp.Integer(1)):
        raise ValueError(f"series bound requires 0 < x < 1, got {x}")
    if n_terms < 1:
        raise ValueError("n_terms must be positive")
    lower = sp.Integer(0)
    term = sp.Integer(1)
    for k in range(n_terms):
        lower += term
        term *= x / (k + 1)
    upper = lower + term / (1 - x)
    return sp.Rational(lower), sp.Rational(upper)


def assert_exp_lt(x: sp.Rational, bound: sp.Rational, n_terms: int = 12) -> None:
    _lower, upper = exp_series_bounds(x, n_terms)
    if not upper < bound:
        raise AssertionError(f"exp({x}) upper bound {upper} is not < {bound}")


def assert_exp_gt(x: sp.Rational, bound: sp.Rational, n_terms: int = 12) -> None:
    lower, _upper = exp_series_bounds(x, n_terms)
    if not lower > bound:
        raise AssertionError(f"exp({x}) lower bound {lower} is not > {bound}")


def check_normalization() -> sp.Expr:
    value = sp.simplify(W(N0) - W_PIN)
    if value != 0:
        raise AssertionError(f"normalization failed: W(n_0) - W = {value}")
    return value


def check_step_ratio() -> sp.Expr:
    ratio = sp.simplify(W(N + 1) / W(N))
    if ratio != sp.exp(XI):
        raise AssertionError(f"step ratio {ratio} != exp(ξ)")
    if sp.diff(ratio, N) != 0:
        raise AssertionError("step ratio depends on n")
    return ratio


def check_derivative() -> sp.Expr:
    residual = sp.simplify(sp.diff(W(N), N) - XI * W(N))
    if residual != 0:
        raise AssertionError(f"dW/dn - ξ W = {residual}")
    second = sp.simplify(sp.diff(W(N), N, 2) - XI**2 * W(N))
    if second != 0:
        raise AssertionError(f"d²W/dn² - ξ² W = {second}")
    return residual


def check_log_linearity() -> sp.Expr:
    log_w = sp.log(W(N))
    expected = sp.log(W_PIN) + XI * (N - N0)
    residual = sp.simplify(log_w - expected)
    if residual != 0:
        raise AssertionError(f"log residual {residual}")
    slope = sp.simplify(sp.diff(log_w, N) - XI)
    curvature = sp.diff(log_w, N, 2)
    if slope != 0 or curvature != 0:
        raise AssertionError(f"log slope {slope}, curvature {curvature}")
    return residual


def check_monotonicity_hypotheses() -> None:
    """Record the hypotheses the monotonicity identity needs. Both pins satisfy them."""
    if not W_PIN.is_positive:
        raise AssertionError("W pin is not positive")
    if not XI.is_positive:
        raise AssertionError("ξ is not positive")
    # W'(n) = ξ W(n). Sign is the sign of ξ when W(n) > 0,
    # and W(n) > 0 because W_PIN > 0 and exp > 0.
    if sp.simplify(W(N) / W_PIN - sp.exp(XI * (N - N0))) != 0:
        raise AssertionError("positivity factorization failed")


def check_parameter_sensitivity() -> dict[str, sp.Expr]:
    """Partials of the ansatz with respect to the pins, at symbolic n.

    W_pin and ξ are treated as symbols here so the partials are not
    accidentally taken after substitution.
    """
    w_pin, xi, n0, n = sp.symbols("W_pin xi n_0 n", real=True, positive=True)
    ansatz = w_pin * sp.exp(xi * (n - n0))
    d_w = sp.simplify(sp.diff(ansatz, w_pin) - sp.exp(xi * (n - n0)))
    d_xi = sp.simplify(sp.diff(ansatz, xi) - (n - n0) * ansatz)
    d_n0 = sp.simplify(sp.diff(ansatz, n0) + xi * ansatz)
    at_pin = sp.simplify(sp.diff(ansatz, xi).subs(n, n0))
    if d_w != 0 or d_xi != 0 or d_n0 != 0:
        raise AssertionError(f"sensitivity residuals {(d_w, d_xi, d_n0)}")
    if at_pin != 0:
        raise AssertionError(f"∂W/∂ξ at n_0 is {at_pin}, expected 0")
    return {
        "dW_dWpin": sp.exp(xi * (n - n0)),
        "dW_dxi": (n - n0) * ansatz,
        "dW_dn0": -xi * ansatz,
        "dW_dxi_at_n0": at_pin,
    }


def check_limits() -> dict[str, sp.Expr]:
    limits = {
        "n_to_pos_inf": sp.limit(W(N), N, sp.oo),
        "n_to_neg_inf": sp.limit(W(N), N, -sp.oo),
        "xi_to_0": sp.limit(W_PIN * sp.exp(sp.symbols("xi") * (N - N0)), sp.symbols("xi"), 0),
        "Wpin_to_0": sp.limit(
            sp.symbols("W_pin") * sp.exp(XI * (N - N0)), sp.symbols("W_pin"), 0
        ),
    }
    if limits["n_to_pos_inf"] != sp.oo:
        raise AssertionError(limits["n_to_pos_inf"])
    if limits["n_to_neg_inf"] != 0:
        raise AssertionError(limits["n_to_neg_inf"])
    if sp.simplify(limits["xi_to_0"] - W_PIN) != 0:
        raise AssertionError(limits["xi_to_0"])
    if limits["Wpin_to_0"] != 0:
        raise AssertionError(limits["Wpin_to_0"])
    return limits


def check_distinct_from_deprecated() -> sp.Expr:
    factor = sp.simplify(deprecated_W(N) / W(N))
    if factor != sp.exp(2 * XI):
        raise AssertionError(f"deprecated/canonical factor {factor}")
    if sp.simplify(factor - 1) == 0:
        raise AssertionError("deprecated indexing collapsed to the canonical ansatz")
    return factor


def check_distinct_from_w_star() -> sp.Expr:
    """W - 1/(4π) = (8π - 25) / (100π). Zero iff π = 25/8, which is rational."""
    difference = sp.together(W_PIN - W_STAR)
    expected = (8 * sp.pi - 25) / (100 * sp.pi)
    if sp.simplify(difference - expected) != 0:
        raise AssertionError(f"unexpected difference {difference}")
    if sp.simplify(difference) == 0:
        raise AssertionError("W and W_star were simplified to the same number")
    # π irrational => π ≠ 25/8 => difference ≠ 0. The rational comparison
    # 25/8 = 3.125 < 333/106 is not assumed; the test records the algebraic
    # form and rejects exact symbolic equality, which SymPy does not collapse.
    return difference


def check_quoted_ghost_bound() -> dict[str, sp.Expr]:
    """Arithmetic on the quoted model-internal bound 1/8. Not a no-ghost theorem.

    W(n) < 1/8 iff exp(ξ (n - n_0)) < (1/8) / W iff n is below the crossing
    when ξ > 0 and W > 0. Integer samples: W(4) < 1/8 < W(5), proved by
    rational Taylor bounds rather than by floating point.
    """
    crossing = sp.simplify(N0 + sp.log(GHOST_BOUND / W_PIN) / XI)
    # (1/8) / (2/25) = 25/16
    if sp.simplify(GHOST_BOUND / W_PIN - sp.Rational(25, 16)) != 0:
        raise AssertionError("ghost/W ratio is not 25/16")
    assert_exp_lt(XI, sp.Rational(25, 16))  # exp(ξ) < 25/16 => W(4) < 1/8
    assert_exp_gt(2 * XI, sp.Rational(25, 16))  # exp(2ξ) > 25/16 => W(5) > 1/8
    return {"crossing": crossing, "ratio": sp.Rational(25, 16)}


def successive_ratio_of_ratios(y, n) -> sp.Expr:
    """ρ(n) = [y(n+2)/y(n+1)] / [y(n+1)/y(n)].

    Under an exponential of an affine function this equals 1 for every scale
    and every coefficient. The acceptance value is 1. It is not 0.08 or 0.23.
    """
    return sp.simplify((y(n + 2) * y(n)) / (y(n + 1) ** 2))


def check_structural_falsifier() -> dict[str, sp.Expr]:
    """Algebraic teeth of the A4-WC-02 protocol. Not a dataset and not a confirmation.

    The ansatz gives ρ − 1 = 0 for arbitrary nonzero scale and arbitrary
    coefficient, so the pins are not what the test accepts. A quadratic
    exponent gives ρ = exp(2) ≠ 1. The same shape still fails when the
    written pins are inserted into it. Inserting 0.08 and 0.23 does not
    make a non-exponential pass.
    """
    w, xi, n0, n = sp.symbols("w xi n_0 n", real=True)

    def affine(k):
        return w * sp.exp(xi * (k - n0))

    residual = sp.simplify(successive_ratio_of_ratios(affine, n) - 1)
    if residual != 0:
        raise AssertionError(f"ansatz ρ - 1 = {residual}")

    def quadratic_exp(k):
        return sp.exp(k**2)

    rho_q = successive_ratio_of_ratios(quadratic_exp, n)
    if sp.simplify(rho_q - sp.exp(2)) != 0:
        raise AssertionError(f"exp(n^2) ρ = {rho_q}, expected exp(2)")
    if sp.simplify(rho_q - 1) == 0:
        raise AssertionError("quadratic exponent was not rejected")

    def pinned_quadratic(k):
        return W_PIN * sp.exp(XI * (k - N0) ** 2)

    pinned_residual = sp.simplify(successive_ratio_of_ratios(pinned_quadratic, n) - 1)
    if pinned_residual == 0:
        raise AssertionError("pin-carrying quadratic exponent was not rejected")
    return {
        "ansatz_residual": residual,
        "quadratic_rho": sp.simplify(rho_q),
        "pinned_quadratic_residual": pinned_residual,
    }


def dimensional_analysis() -> list[dict[str, str]]:
    """State the units the ansatz can carry, and flag inconsistent readings.

    The real exponential is defined for a dimensionless argument. No unit is
    attached to the written numeral 0.23 in the source ansatz.
    """
    rows = [
        {
            "case": "registry_reading",
            "n": "1 (dimensionless index)",
            "n_0": "1",
            "xi": "1 (pure number, per index step)",
            "W": "1 (registry: dimensionless in current usage)",
            "W(n)": "1",
            "verdict": "CONSISTENT",
            "note": (
                "Matches the symbol registry and the pure-number writing of "
                "ξ = 0.23. This is the only reading adopted here."
            ),
        },
        {
            "case": "dimensionful_index_pure_xi",
            "n": "L (or any non-trivial physical dimension)",
            "n_0": "L",
            "xi": "1 (numeral 0.23 as written, no unit declared)",
            "W": "1",
            "W(n)": "1",
            "verdict": "INCONSISTENT",
            "note": (
                "The exponent ξ(n - n_0) would carry dimension L. "
                "exp of a dimensionful quantity is undefined. "
                "The source ansatz does not supply a unit that could cancel L."
            ),
        },
        {
            "case": "dimensionful_index_with_inverse_unit",
            "n": "L",
            "n_0": "L",
            "xi": "L^{-1}",
            "W": "1",
            "W(n)": "1",
            "verdict": "NOT_THE_WRITTEN_ANSATZ",
            "note": (
                "Dimensionally repairable only by assigning ξ a unit the "
                "written numeral 0.23 does not have. That assignment is a "
                "different model. It is not adopted."
            ),
        },
        {
            "case": "W_versus_W_star",
            "n": "1",
            "n_0": "1",
            "xi": "1",
            "W": "1",
            "W(n)": "1",
            "verdict": "SAME_DIMENSION_NOT_SAME_QUANTITY",
            "note": (
                "W_star = 1/(4π) is dimensionless, like W. Shared dimension "
                "does not identify them. The difference (8π - 25)/(100π) is "
                "not the zero expression."
            ),
        },
    ]
    verdicts = {row["case"]: row["verdict"] for row in rows}
    expected = {
        "registry_reading": "CONSISTENT",
        "dimensionful_index_pure_xi": "INCONSISTENT",
        "dimensionful_index_with_inverse_unit": "NOT_THE_WRITTEN_ANSATZ",
        "W_versus_W_star": "SAME_DIMENSION_NOT_SAME_QUANTITY",
    }
    if verdicts != expected:
        raise AssertionError(verdicts)
    return rows


def run_checks() -> dict:
    """Run every algebraic check. Raise AssertionError on the first failure."""
    return {
        "normalization_residual": check_normalization(),
        "step_ratio": check_step_ratio(),
        "derivative_residual": check_derivative(),
        "log_residual": check_log_linearity(),
        "monotonicity": check_monotonicity_hypotheses() or "W>0 and xi>0",
        "sensitivity": check_parameter_sensitivity(),
        "limits": check_limits(),
        "deprecated_factor": check_distinct_from_deprecated(),
        "w_minus_w_star": check_distinct_from_w_star(),
        "ghost_bound_quote": check_quoted_ghost_bound(),
        "dimensions": dimensional_analysis(),
        "structural_falsifier": check_structural_falsifier(),
    }


def _fmt(expr: sp.Expr) -> str:
    return sp.sstr(expr)


def main() -> None:
    results = run_checks()
    print("Ware recursion symbolic checks")
    print("status: identities of the ansatz only; W = 0.08 is a research convention")
    print(f"W_pin = {_fmt(W_PIN)}")
    print(f"xi = {_fmt(XI)}")
    print(f"n_0 = {_fmt(N0)}")
    print(f"normalization residual W(n_0) - W_pin = {_fmt(results['normalization_residual'])}")
    print(f"W(n+1)/W(n) = {_fmt(results['step_ratio'])}")
    print(f"dW/dn - xi*W residual = {_fmt(results['derivative_residual'])}")
    print(f"log-linearity residual = {_fmt(results['log_residual'])}")
    print(f"monotonicity hypotheses: {results['monotonicity']}")
    sens = results["sensitivity"]
    print(f"dW/dW_pin = {_fmt(sens['dW_dWpin'])}")
    print(f"dW/dxi = {_fmt(sens['dW_dxi'])}")
    print(f"dW/dn_0 = {_fmt(sens['dW_dn0'])}")
    print(f"dW/dxi at n = n_0 = {_fmt(sens['dW_dxi_at_n0'])}")
    limits = results["limits"]
    print(f"limit n -> +oo = {_fmt(limits['n_to_pos_inf'])}")
    print(f"limit n -> -oo = {_fmt(limits['n_to_neg_inf'])}")
    print(f"limit xi -> 0 = {_fmt(limits['xi_to_0'])}")
    print(f"limit W_pin -> 0 = {_fmt(limits['Wpin_to_0'])}")
    print(f"deprecated/canonical = {_fmt(results['deprecated_factor'])}")
    print(f"W_pin - W_star = {_fmt(results['w_minus_w_star'])}")
    ghost = results["ghost_bound_quote"]
    print(f"quoted 1/8 crossing n = {_fmt(ghost['crossing'])}")
    print("quoted bound is model-internal; not a no-ghost theorem")
    for row in results["dimensions"]:
        print(f"dimension {row['case']}: {row['verdict']}")
    falsifier = results["structural_falsifier"]
    print(f"structural rho residual on ansatz = {_fmt(falsifier['ansatz_residual'])}")
    print(f"structural rho on exp(n**2) = {_fmt(falsifier['quadratic_rho'])}")
    print(
        "structural rho residual on pin-carrying quadratic = "
        f"{_fmt(falsifier['pinned_quadratic_residual'])}"
    )
    print("structural target is 1, not 0.08 or 0.23; no dataset")
    print("all checks passed")


if __name__ == "__main__":
    main()
