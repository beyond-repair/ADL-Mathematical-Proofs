"""Pytest wrapper around notebooks/coupling-rank-audit.py.

The checks reject a vector-plus-stress sum and a factoring step that
pulls a spatially varying coefficient out of a face integral. They do
not assign coupling units and they do not treat an integral as a force.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "notebooks" / "coupling-rank-audit.py"


def load_module():
    spec = importlib.util.spec_from_file_location("coupling_rank_audit", MODULE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {MODULE_PATH}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_module_file_exists():
    assert MODULE_PATH.is_file()


def test_scalar_gradient_is_not_a_stress():
    mod = load_module()
    result = mod.check_vector_cannot_be_added_to_stress()
    assert result["gradient_shape"] == (3,)
    assert result["stress_shape"] == (3, 3)
    assert result["sum_refused"] is True


def test_constant_ware_weight_factors_out_of_the_face_integral():
    mod = load_module()
    result = mod.check_constant_weight_factors()
    assert result["residual"] == 0
    assert sp.simplify(result["factored"] - mod.W_PIN * mod.L2 * mod.L3) == 0


def test_varying_coefficient_does_not_factor():
    mod = load_module()
    result = mod.check_varying_chi_does_not_factor()
    assert sp.simplify(result["integrated"] - sp.Rational(3, 2) * mod.L2 * mod.L3) == 0
    assert sp.simplify(result["pulled_out"] - mod.L2 * mod.L3) == 0
    assert sp.simplify(result["residual"] - mod.L2 * mod.L3 / 2) == 0
    assert result["residual"] != 0
    assert sp.simplify(result["pin_weighted_residual"] - mod.L2 * mod.L3 / 25) == 0
    assert result["pin_weighted_residual"] != 0


def test_collapsed_face_limit_and_main(capsys):
    mod = load_module()
    limits = mod.check_limits()
    assert limits["residual_L2_to_0"] == 0
    mod.main()
    captured = capsys.readouterr()
    assert "all checks passed" in captured.out
    assert "units stay TBD" in captured.out
    assert "not a force result" in captured.out
