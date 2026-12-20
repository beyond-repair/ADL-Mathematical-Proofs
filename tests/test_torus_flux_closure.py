"""Pytest wrapper around notebooks/torus-flux-closure.py.

The checks are chart identities on a flat 3-torus. They do not treat a
nonzero face flux as a force, and they do not use the Ware pins.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "notebooks" / "torus-flux-closure.py"


def load_module():
    spec = importlib.util.spec_from_file_location("torus_flux_closure", MODULE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {MODULE_PATH}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_module_file_exists():
    assert MODULE_PATH.is_file()


def test_periodic_global_flux_vanishes():
    mod = load_module()
    result = mod.check_periodic_global_flux_vanishes()
    assert result["volume"] == 0
    assert result["surface"] == 0
    assert result["mismatch"] == 0


def test_nonperiodic_field_is_rejected_as_a_torus_field():
    mod = load_module()
    result = mod.check_nonperiodic_faces_do_not_cancel()
    expected = mod.L1 * mod.L2 * mod.L3
    assert sp.simplify(result["surface"] - expected) == 0
    assert result["surface"] != 0
    assert sp.simplify(result["face_gap"] - mod.L1) == 0


def test_local_flux_is_cancelled_by_the_complement():
    mod = load_module()
    result = mod.check_local_flux_balanced_by_complement()
    assert sp.simplify(result["local_flux"] - mod.L2 * mod.L3) == 0
    assert sp.simplify(result["complement_flux"] + mod.L2 * mod.L3) == 0
    assert result["sum"] == 0
    assert result["global"] == 0
    # The local slab flux alone is not the global integral.
    assert result["local_flux"] != 0


def test_partial_face_flux_is_not_a_closed_surface_flux():
    mod = load_module()
    result = mod.check_divergence_free_face_is_not_a_net_flux()
    assert result["divergence"] == 0
    assert result["full_face"] == 0
    assert sp.simplify(result["partial_face"] - mod.L2 * mod.L3 / sp.pi) == 0
    assert result["partial_face"] != 0
    assert result["closed_flux"] == 0


def test_period_limits_and_absent_pins():
    mod = load_module()
    limits = mod.check_period_limits()
    assert limits["local_flux_L2_to_0"] == 0
    assert limits["local_flux_L3_to_0"] == 0
    assert limits["nonperiodic_gap_L1_to_0"] == 0
    mod.check_pins_are_absent()


def test_run_checks_and_main(capsys):
    mod = load_module()
    results = mod.run_checks()
    assert results["periodic"]["volume"] == 0
    mod.main()
    captured = capsys.readouterr()
    assert "all checks passed" in captured.out
    assert "not a force result" in captured.out
    assert "research convention" in captured.out
    assert "coupling units remain TBD" in captured.out
