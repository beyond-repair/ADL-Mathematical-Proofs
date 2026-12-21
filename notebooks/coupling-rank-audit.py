#!/usr/bin/env python3
"""Rank and factoring checks for the written Coherence Drive coupling.

The checks do not assign units to chi_vac or Psi_info. They do not adopt
C5 or C6. They do not identify any integral with a force. W = 0.08 stays
a research convention: the factoring residual of a spatially constant
W(n) is an identity of that constancy, not a validation of the pin.
"""

from __future__ import annotations

import sympy as sp

W_PIN = sp.Rational(2, 25)
L1, L2, L3 = sp.symbols("L1 L2 L3", positive=True)
X2 = sp.symbols("x2", real=True)


def scalar_gradient_shape() -> tuple[int, ...]:
    """A spatial gradient of a scalar has one index."""
    return (3,)


def stress_shape() -> tuple[int, ...]:
    """A spatial stress tensor has two indices."""
    return (3, 3)


def check_vector_cannot_be_added_to_stress() -> dict:
    grad = scalar_gradient_shape()
    stress = stress_shape()
    if grad == stress:
        raise AssertionError("shapes were treated as equal")
    # SymPy refuses the sum of a length-3 vector and a 3x3 matrix.
    vector = sp.Matrix([1, 0, 0])
    tensor = sp.eye(3)
    refused = False
    try:
        vector + tensor
    except (TypeError, ValueError):
        refused = True
    if not refused:
        raise AssertionError("vector and tensor were added")
    return {"gradient_shape": grad, "stress_shape": stress, "sum_refused": refused}


def face_integral(expr: sp.Expr) -> sp.Expr:
    return sp.simplify(sp.integrate(sp.integrate(expr, (X2, 0, L2)), (sp.symbols("x3", real=True), 0, L3)))


def check_constant_weight_factors() -> dict:
    """W(n) at fixed n does not depend on the chart coordinates, so it factors."""
    density = sp.Integer(1)
    inside = face_integral(W_PIN * density)
    outside = sp.simplify(W_PIN * face_integral(density))
    residual = sp.simplify(inside - outside)
    if residual != 0:
        raise AssertionError(residual)
    if sp.simplify(face_integral(density) - L2 * L3) != 0:
        raise AssertionError("face area")
    return {"residual": residual, "factored": outside}


def check_varying_chi_does_not_factor() -> dict:
    """A coefficient that varies on the face cannot be pulled out as one number.

    The witness is chi = 1 + x2/L2 on the face x1 = L1/4. The comparison
    value is chi at x2 = 0, which equals 1. Any other single sample is a
    different comparison; the point is that one number does not reproduce
    the integral.
    """
    chi = 1 + X2 / L2
    density = sp.Integer(1)
    integrated = face_integral(chi * density)
    pulled = sp.simplify(chi.subs(X2, 0) * face_integral(density))
    residual = sp.simplify(integrated - pulled)
    expected_integrated = sp.simplify(sp.Rational(3, 2) * L2 * L3)
    expected_residual = sp.simplify(L2 * L3 / 2)
    if sp.simplify(integrated - expected_integrated) != 0:
        raise AssertionError(integrated)
    if sp.simplify(residual - expected_residual) != 0:
        raise AssertionError(residual)
    if residual == 0:
        raise AssertionError("varying coefficient factored")
    # The same failure survives multiplication by the constant pin.
    weighted = sp.simplify(face_integral(W_PIN * chi * density) - W_PIN * pulled)
    if sp.simplify(weighted - W_PIN * expected_residual) != 0:
        raise AssertionError(weighted)
    if weighted == 0:
        raise AssertionError("pin removed the factoring failure")
    return {
        "integrated": integrated,
        "pulled_out": pulled,
        "residual": residual,
        "pin_weighted_residual": weighted,
    }


def check_limits() -> dict:
    residual = check_varying_chi_does_not_factor()["residual"]
    collapsed = sp.simplify(sp.limit(residual, L2, 0))
    if collapsed != 0:
        raise AssertionError(collapsed)
    return {"residual_L2_to_0": collapsed}


def run_checks() -> dict:
    return {
        "rank": check_vector_cannot_be_added_to_stress(),
        "constant_weight": check_constant_weight_factors(),
        "varying_chi": check_varying_chi_does_not_factor(),
        "limits": check_limits(),
    }


def main() -> None:
    results = run_checks()
    print("Coupling rank and factoring audit")
    print("status: written-form checks only; units stay TBD; not a force result")
    rank = results["rank"]
    print(f"scalar-gradient shape = {rank['gradient_shape']}")
    print(f"stress shape = {rank['stress_shape']}")
    print(f"vector plus stress refused = {rank['sum_refused']}")
    print(f"constant W factoring residual = {results['constant_weight']['residual']}")
    varying = results["varying_chi"]
    print(f"varying chi face integral = {varying['integrated']}")
    print(f"chi pulled out at x2 = 0 = {varying['pulled_out']}")
    print(f"factoring residual = {varying['residual']}")
    print(f"pin-weighted factoring residual = {varying['pin_weighted_residual']}")
    print(f"limit L2 -> 0 of factoring residual = {results['limits']['residual_L2_to_0']}")
    print("C5 and C6 are not adopted; chi_vac and Psi_info units stay TBD")
    print("all checks passed")


if __name__ == "__main__":
    main()
