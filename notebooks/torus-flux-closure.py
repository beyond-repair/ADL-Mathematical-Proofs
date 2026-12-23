#!/usr/bin/env python3
"""Exact flux checks on a flat 3-torus chart.

The model space is a closed flat 3-torus with positive periods L1, L2, L3.
A field on that torus is represented on the fundamental domain
[0, L1] x [0, L2] x [0, L3] by components that agree on opposite faces.

These checks are identities of that chart. They do not assign units to
chi_vac or Psi_info, they do not identify the flux field with T_eff, and
they are not a force or propulsion result. The Ware pins 0.08 and 0.23
are not inputs.
"""

from __future__ import annotations

import sympy as sp

L1, L2, L3 = sp.symbols("L1 L2 L3", positive=True)
X1, X2, X3 = sp.symbols("x1 x2 x3", real=True)
COORDS = (X1, X2, X3)
PERIODS = (L1, L2, L3)


def _integrate_domain(expr: sp.Expr) -> sp.Expr:
    return sp.simplify(
        sp.integrate(
            sp.integrate(
                sp.integrate(expr, (X1, 0, L1)),
                (X2, 0, L2),
            ),
            (X3, 0, L3),
        )
    )


def _face_integral(expr: sp.Expr, axis: int, at: sp.Expr) -> sp.Expr:
    """Integral of expr over the two coordinates other than `axis`, at one face."""
    substituted = expr.subs(COORDS[axis], at)
    others = [i for i in range(3) if i != axis]
    return sp.simplify(
        sp.integrate(
            sp.integrate(substituted, (COORDS[others[0]], 0, PERIODS[others[0]])),
            (COORDS[others[1]], 0, PERIODS[others[1]]),
        )
    )


def divergence(field: tuple[sp.Expr, sp.Expr, sp.Expr]) -> sp.Expr:
    return sp.simplify(sum(sp.diff(field[i], COORDS[i]) for i in range(3)))


def outward_face_flux(field: tuple[sp.Expr, sp.Expr, sp.Expr]) -> sp.Expr:
    """Sum of outward fluxes through the six faces of the fundamental domain."""
    total = 0
    for axis in range(3):
        high = _face_integral(field[axis], axis, PERIODS[axis])
        low = _face_integral(field[axis], axis, 0)
        total += high - low
    return sp.simplify(total)


def opposite_face_mismatch(field: tuple[sp.Expr, sp.Expr, sp.Expr]) -> sp.Expr:
    """How far opposite faces are from carrying the same outward-cancelling flux.

    For a periodic field each difference high - low is zero, so the sum is zero.
    """
    total = 0
    for axis in range(3):
        high = _face_integral(field[axis], axis, PERIODS[axis])
        low = _face_integral(field[axis], axis, 0)
        total += high - low
    return sp.simplify(total)


def periodic_witness() -> tuple[sp.Expr, sp.Expr, sp.Expr]:
    """A C^infty field that agrees on opposite faces. Divergence is not identically zero."""
    return (
        sp.sin(2 * sp.pi * X1 / L1),
        sp.sin(2 * sp.pi * X2 / L2),
        sp.sin(2 * sp.pi * X3 / L3),
    )


def nonperiodic_witness() -> tuple[sp.Expr, sp.Expr, sp.Expr]:
    """Fails to agree on the faces x1 = 0 and x1 = L1 when L1 > 0."""
    return (X1, sp.Integer(0), sp.Integer(0))


def divergence_free_witness() -> tuple[sp.Expr, sp.Expr, sp.Expr]:
    """Periodic and divergence-free. A single interior face can still carry flux."""
    return (sp.sin(2 * sp.pi * X2 / L2), sp.Integer(0), sp.Integer(0))


def check_periodic_global_flux_vanishes() -> dict:
    field = periodic_witness()
    volume = _integrate_domain(divergence(field))
    surface = outward_face_flux(field)
    mismatch = opposite_face_mismatch(field)
    if volume != 0 or surface != 0 or mismatch != 0:
        raise AssertionError((volume, surface, mismatch))
    # The same chart identity: volume integral equals the face-flux sum.
    if sp.simplify(volume - surface) != 0:
        raise AssertionError("divergence theorem residual")
    return {"volume": volume, "surface": surface, "mismatch": mismatch}


def check_nonperiodic_faces_do_not_cancel() -> dict:
    field = nonperiodic_witness()
    volume = _integrate_domain(divergence(field))
    surface = outward_face_flux(field)
    expected = sp.simplify(L1 * L2 * L3)
    if sp.simplify(volume - expected) != 0:
        raise AssertionError(volume)
    if sp.simplify(surface - expected) != 0:
        raise AssertionError(surface)
    if surface == 0:
        raise AssertionError("nonperiodic flux cancelled")
    # Periodicity fails: the two x1 faces do not match.
    high = field[0].subs(X1, L1)
    low = field[0].subs(X1, 0)
    if sp.simplify(high - low) == 0:
        raise AssertionError("witness was periodic")
    return {"volume": volume, "surface": surface, "face_gap": sp.simplify(high - low)}


def _slab_face_flux(
    component: sp.Expr,
    axis: int,
    at: sp.Expr,
    x1_lo: sp.Expr,
    x1_hi: sp.Expr,
) -> sp.Expr:
    """Integral of one component over a face of the slab [x1_lo, x1_hi] x [0, L2] x [0, L3]."""
    substituted = component.subs(COORDS[axis], at)
    ranges = {
        0: ((X2, 0, L2), (X3, 0, L3)),
        1: ((X1, x1_lo, x1_hi), (X3, 0, L3)),
        2: ((X1, x1_lo, x1_hi), (X2, 0, L2)),
    }
    first, second = ranges[axis]
    return sp.simplify(sp.integrate(sp.integrate(substituted, first), second))


def slab_outward_flux(
    field: tuple[sp.Expr, sp.Expr, sp.Expr],
    x1_lo: sp.Expr,
    x1_hi: sp.Expr,
) -> sp.Expr:
    """Outward flux through all six faces of [x1_lo, x1_hi] x [0, L2] x [0, L3]."""
    total = 0
    total += _slab_face_flux(field[0], 0, x1_hi, x1_lo, x1_hi)
    total -= _slab_face_flux(field[0], 0, x1_lo, x1_lo, x1_hi)
    total += _slab_face_flux(field[1], 1, L2, x1_lo, x1_hi)
    total -= _slab_face_flux(field[1], 1, 0, x1_lo, x1_hi)
    total += _slab_face_flux(field[2], 2, L3, x1_lo, x1_hi)
    total -= _slab_face_flux(field[2], 2, 0, x1_lo, x1_hi)
    return sp.simplify(total)


def _subbox_volume(field: tuple[sp.Expr, sp.Expr, sp.Expr], x_lo: sp.Expr, x_hi: sp.Expr) -> sp.Expr:
    return sp.simplify(
        sp.integrate(
            sp.integrate(
                sp.integrate(divergence(field), (X1, x_lo, x_hi)),
                (X2, 0, L2),
            ),
            (X3, 0, L3),
        )
    )


def check_local_flux_balanced_by_complement() -> dict:
    """On the quarter slab, local net flux equals the complement with the opposite sign."""
    field = periodic_witness()
    cut = L1 / 4
    local_volume = _subbox_volume(field, 0, cut)
    local_flux = slab_outward_flux(field, 0, cut)
    complement_volume = _subbox_volume(field, cut, L1)
    # Complement outward flux is computed from its own six faces. The cut face
    # is oriented opposite the local slab. The face x1 = L1 is a face of the
    # fundamental domain, identified with x1 = 0.
    complement_flux = slab_outward_flux(field, cut, L1)
    if sp.simplify(local_volume - local_flux) != 0:
        raise AssertionError((local_volume, local_flux))
    if sp.simplify(complement_volume - complement_flux) != 0:
        raise AssertionError((complement_volume, complement_flux))
    if sp.simplify(local_flux + complement_flux) != 0:
        raise AssertionError("complement did not cancel the local flux")
    if local_flux == 0:
        raise AssertionError("local flux vanished, so the balance was not tested")
    expected = sp.simplify(L2 * L3)
    if sp.simplify(local_flux - expected) != 0:
        raise AssertionError(local_flux)
    # Dropping the complement leaves a nonzero number. That incomplete sum is
    # not the global integral, which is zero.
    if sp.simplify(local_flux) == 0:
        raise AssertionError("incomplete surface looked closed")
    return {
        "local_flux": local_flux,
        "complement_flux": complement_flux,
        "sum": sp.simplify(local_flux + complement_flux),
        "global": _integrate_domain(divergence(field)),
    }


def check_divergence_free_face_is_not_a_net_flux() -> dict:
    field = divergence_free_witness()
    div = divergence(field)
    if div != 0:
        raise AssertionError(div)
    # Interior face x1 = L1/4, integrated over the full transverse periods.
    # The component depends on x2, so the face integral is not the issue:
    # integrate sin over a full period.
    face = sp.simplify(
        sp.integrate(
            sp.integrate(field[0], (X2, 0, L2)),
            (X3, 0, L3),
        )
    )
    if face != 0:
        raise AssertionError(face)
    # A partial transverse window does carry flux. That partial flux is not
    # the closed-surface integral of the slab.
    partial = sp.simplify(
        sp.integrate(
            sp.integrate(field[0], (X2, 0, L2 / 2)),
            (X3, 0, L3),
        )
    )
    expected_partial = sp.simplify(L2 * L3 / sp.pi)
    if sp.simplify(partial - expected_partial) != 0:
        raise AssertionError(partial)
    if partial == 0:
        raise AssertionError("partial face flux vanished")
    closed = outward_face_flux(field)
    if closed != 0:
        raise AssertionError(closed)
    return {"divergence": div, "full_face": face, "partial_face": partial, "closed_flux": closed}


def check_period_limits() -> dict:
    """Positive periods are required. A vanishing period collapses the slab flux."""
    local_flux = check_local_flux_balanced_by_complement()["local_flux"]
    collapsed_l2 = sp.simplify(sp.limit(local_flux, L2, 0))
    collapsed_l3 = sp.simplify(sp.limit(local_flux, L3, 0))
    if collapsed_l2 != 0 or collapsed_l3 != 0:
        raise AssertionError((collapsed_l2, collapsed_l3))
    # The nonperiodic face gap is L1. It vanishes only in the excluded limit L1 -> 0.
    gap = check_nonperiodic_faces_do_not_cancel()["face_gap"]
    collapsed_gap = sp.simplify(sp.limit(gap, L1, 0))
    if collapsed_gap != 0:
        raise AssertionError(collapsed_gap)
    if gap == 0:
        raise AssertionError("gap vanished at positive periods")
    return {
        "local_flux_L2_to_0": collapsed_l2,
        "local_flux_L3_to_0": collapsed_l3,
        "nonperiodic_gap_L1_to_0": collapsed_gap,
    }


def check_pins_are_absent() -> None:
    """The residuals are functions of the periods only. The Ware pins are not inputs."""
    blob = " ".join(
        str(value)
        for value in (
            check_periodic_global_flux_vanishes(),
            check_nonperiodic_faces_do_not_cancel(),
            check_local_flux_balanced_by_complement(),
            check_divergence_free_face_is_not_a_net_flux(),
        )
    )
    for banned in ("0.08", "0.23", "2/25", "23/100"):
        if banned in blob:
            raise AssertionError(banned)


def run_checks() -> dict:
    results = {
        "periodic": check_periodic_global_flux_vanishes(),
        "nonperiodic": check_nonperiodic_faces_do_not_cancel(),
        "complement": check_local_flux_balanced_by_complement(),
        "divergence_free": check_divergence_free_face_is_not_a_net_flux(),
        "limits": check_period_limits(),
    }
    check_pins_are_absent()
    return results


def main() -> None:
    results = run_checks()
    print("Torus flux-closure checks")
    print("status: chart identities only; not a force result; W = 0.08 is a research convention")
    periodic = results["periodic"]
    print(f"periodic volume integral of divergence = {periodic['volume']}")
    print(f"periodic outward face-flux sum = {periodic['surface']}")
    print(f"periodic opposite-face mismatch = {periodic['mismatch']}")
    nonperiodic = results["nonperiodic"]
    print(f"nonperiodic volume integral of divergence = {nonperiodic['volume']}")
    print(f"nonperiodic outward face-flux sum = {nonperiodic['surface']}")
    print(f"nonperiodic face gap at x1 = L1 versus x1 = 0 = {nonperiodic['face_gap']}")
    complement = results["complement"]
    print(f"quarter-slab outward flux = {complement['local_flux']}")
    print(f"complement outward flux = {complement['complement_flux']}")
    print(f"local plus complement = {complement['sum']}")
    print(f"global divergence integral on the same field = {complement['global']}")
    divfree = results["divergence_free"]
    print(f"divergence-free witness divergence = {divfree['divergence']}")
    print(f"divergence-free full-period face flux = {divfree['full_face']}")
    print(f"divergence-free half-period face flux = {divfree['partial_face']}")
    print(f"divergence-free closed face-flux sum = {divfree['closed_flux']}")
    limits = results["limits"]
    print(f"limit L2 -> 0 of quarter-slab flux = {limits['local_flux_L2_to_0']}")
    print(f"limit L3 -> 0 of quarter-slab flux = {limits['local_flux_L3_to_0']}")
    print(f"limit L1 -> 0 of nonperiodic face gap = {limits['nonperiodic_gap_L1_to_0']}")
    print("Ware pins are not inputs to these residuals")
    print("coupling units remain TBD; T_eff is not the flux field of this check")
    print("all checks passed")


if __name__ == "__main__":
    main()
