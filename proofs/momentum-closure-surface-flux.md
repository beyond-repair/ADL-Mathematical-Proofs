# Surface-flux identity (momentum-closure lemma)

**Status**: Mathematical identity under stated hypotheses. Not applied to \(T_{\rm eff}\). Not a force result.
**Cycle**: 2 (2026-12-13)
**Symbols**: No new symbol. The recursion index \(n\) is not reused as a normal vector. The outward unit normal is described in words. The vector field in the identity is described as the flux field of the lemma, and it is not identified with a row of \(T_{\rm eff}\).

This note does not claim that momentum fails to close, and it does not claim a propulsion effect. Closure, in the sense proved here, means that a net volume integral equals the flux through the entire boundary.

## Lemma

Let \(\Omega \subset \mathbb{R}^3\) be a bounded region whose boundary \(\partial\Omega\) is piecewise \(C^1\), oriented with the outward unit normal. Let the flux field be a \(C^1\) map from an open set containing the closure of \(\Omega\) into \(\mathbb{R}^3\). Then

\[
\int_{\Omega} (\nabla \cdot \text{flux field})\, dV
=
\int_{\partial\Omega} (\text{flux field}) \cdot (\text{outward unit normal})\, dA.
\]

This is the classical divergence theorem under the regularity stated above. Those hypotheses are sufficient. This note does not claim they are the weakest possible. The identity is not re-derived from measure theory in this repository, and it is not machine-checked in `formalizations/WareConstantRecursion.lean`. `machineChecked` in that file does not cover this lemma.

## Hypotheses, explicitly

1. \(\Omega\) is bounded and \(\partial\Omega\) is piecewise \(C^1\).
2. The flux field is \(C^1\) on an open neighborhood of the closure of \(\Omega\).
3. The surface integral is over the whole boundary. A flux through a proper subset of \(\partial\Omega\) is not the right-hand side.
4. The lemma does not choose the flux field. It does not set the field equal to any component of \(T_{\rm eff}\).
5. Neither side is asserted to be nonzero. A zero identity is a valid instance.
6. No laboratory, device, or material is named.

## What the identity says about a source-free field

If the divergence vanishes throughout \(\Omega\), the integral over the entire boundary is \(0\). A nonzero flux through one portion of the boundary is then balanced by the complementary portion. Dropping the complementary portion does not produce a net source. It produces an incomplete surface integral, which is not the left-hand side.

## Why the lemma is not applied

`proofs/coherence-drive-dimensional-audit.md` finds that

\[
T_{\rm eff} = T_{\rm EM} + W(n)\,\chi_{\rm vac}(\nabla \Psi_{\rm info})
\]

is not dimensionally closed. The second term has no determined dimension. \(T_{\rm eff}\) is therefore not available as a \(C^1\) tensor field on a region. Hypotheses 2 and 4 are not met for that symbol. The surface integral written in `docs/M1-source-reconciliation.md` remains a theoretical model.

## What is not concluded

- No net force, thrust, or acceleration.
- No reactionless propulsion.
- No statement that momentum fails to close. The identity is the closure relation for fields that meet the hypotheses. The Coherence Drive fields do not meet them in this repository.
- No identification of \(W(n)\) with a stress.

A later cycle can apply the lemma only after a unit assignment has survived the audit's falsifier and a specific \(C^1\) field on a specific region has been defined, with the full boundary retained.

## Cycle 3 pointer (2026-12-20)
A1-SP-01 models the ambient space as a closed flat 3-torus, which has empty boundary. The requirement on that chart is in `proofs/torus-momentum-closure-requirement.md`. The lemma above remains unapplied to \(T_{\rm eff}\). The torus note uses a separate flux field \(\mathbf{v}\) and does not identify it with \(T_{\rm eff}\).
