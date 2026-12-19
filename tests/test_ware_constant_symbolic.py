"""Pytest wrapper around notebooks/ware-constant-symbolic.py.

The notebook path uses a hyphen, so it is loaded by file path. The assertions
re-check the identities; they do not treat printed decimals as evidence.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "notebooks" / "ware-constant-symbolic.py"


def load_module():
    spec = importlib.util.spec_from_file_location("ware_constant_symbolic", MODULE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {MODULE_PATH}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_module_file_exists():
    assert MODULE_PATH.is_file()


def test_normalization_is_identity_not_a_float_match():
    mod = load_module()
    assert mod.check_normalization() == 0
    assert sp.simplify(mod.W(3) - mod.W_PIN) == 0
    # The pin is the value because the exponent vanishes, not because a
    # measurement returned 0.08.
    assert sp.exp(0) == 1


def test_step_ratio_is_constant_exp_xi():
    mod = load_module()
    n = sp.symbols("n", real=True)
    assert mod.check_step_ratio() == sp.exp(mod.XI)
    assert sp.simplify(mod.W(n + 1) / mod.W(n)) == sp.exp(mod.XI)


def test_derivative_and_log_linearity():
    mod = load_module()
    assert mod.check_derivative() == 0
    assert mod.check_log_linearity() == 0
    n = sp.symbols("n", real=True)
    assert sp.diff(sp.log(mod.W(n)), n, 2) == 0


def test_monotonicity_hypotheses_hold_for_the_pins():
    mod = load_module()
    mod.check_monotonicity_hypotheses()
    assert mod.W_PIN > 0
    assert mod.XI > 0


def test_sensitivity_vanishes_in_xi_at_the_pin():
    mod = load_module()
    sens = mod.check_parameter_sensitivity()
    assert sens["dW_dxi_at_n0"] == 0


def test_limits():
    mod = load_module()
    limits = mod.check_limits()
    assert limits["n_to_pos_inf"] == sp.oo
    assert limits["n_to_neg_inf"] == 0
    assert sp.simplify(limits["xi_to_0"] - mod.W_PIN) == 0
    assert limits["Wpin_to_0"] == 0


def test_deprecated_indexing_is_a_different_function():
    mod = load_module()
    factor = mod.check_distinct_from_deprecated()
    assert factor == sp.exp(2 * mod.XI)
    assert sp.simplify(factor - 1) != 0


def test_w_pin_is_not_w_star():
    mod = load_module()
    difference = mod.check_distinct_from_w_star()
    assert sp.simplify(difference - (8 * sp.pi - 25) / (100 * sp.pi)) == 0
    assert sp.simplify(difference) != 0


def test_quoted_ghost_bound_integer_samples_by_series():
    mod = load_module()
    quoted = mod.check_quoted_ghost_bound()
    assert quoted["ratio"] == sp.Rational(25, 16)
    crossing = quoted["crossing"]
    expected = mod.N0 + sp.log(sp.Rational(25, 16)) / mod.XI
    assert sp.simplify(crossing - expected) == 0
    # Rational Taylor bounds, not decimal comparison.
    mod.assert_exp_lt(mod.XI, sp.Rational(25, 16))
    mod.assert_exp_gt(2 * mod.XI, sp.Rational(25, 16))


def test_dimensional_inconsistency_is_flagged():
    mod = load_module()
    rows = {row["case"]: row["verdict"] for row in mod.dimensional_analysis()}
    assert rows["registry_reading"] == "CONSISTENT"
    assert rows["dimensionful_index_pure_xi"] == "INCONSISTENT"
    assert rows["dimensionful_index_with_inverse_unit"] == "NOT_THE_WRITTEN_ANSATZ"
    assert rows["W_versus_W_star"] == "SAME_DIMENSION_NOT_SAME_QUANTITY"


def test_structural_falsifier_does_not_target_the_pins():
    mod = load_module()
    result = mod.check_structural_falsifier()
    assert result["ansatz_residual"] == 0
    assert result["quadratic_rho"] == sp.exp(2)
    assert sp.simplify(result["pinned_quadratic_residual"]) != 0


def test_run_checks_and_main(capsys):
    mod = load_module()
    results = mod.run_checks()
    assert results["normalization_residual"] == 0
    mod.main()
    captured = capsys.readouterr()
    assert "all checks passed" in captured.out
    assert "INCONSISTENT" in captured.out
    assert "research convention" in captured.out
