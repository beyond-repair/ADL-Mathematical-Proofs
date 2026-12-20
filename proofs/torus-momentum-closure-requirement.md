# Momentum-closure requirement on a closed flat 3-torus

**Status**: Chart identities under stated hypotheses. Not applied to \(T_{\rm eff}\). Not a force result.
**Cycle**: 3 (2026-12-20)
**Symbols**: `assumptions/canonical-symbol-registry.md` version 1.3. New symbols: \(\mathbb{T}^3\), \(L_1, L_2, L_3\), \(x_1, x_2, x_3\), and the flux field \(\mathbf{v}\). The sequence symbol \(y\) is not reused as a coordinate. The recursion index \(n\) is not reused as a normal.
**Premises**: A1-SP-01. The cycle-2 surface-flux lemma, used only as the local divergence theorem on a rectangular slab. \(W = 0.08\) stays a research convention and is not an input.

This note does not assign units to \(\chi_{\rm vac}\) or \(\Psi_{\rm info}\). It does not identify \(\mathbf{v}\) with a row of \(T_{\rm eff}\). It does not claim a net force, a thrust, or a failure of momentum conservation.

## 1. Model space

A1-SP-01 stipulates that momentum bookkeeping in this repository is done on a closed, finite, flat 3-torus \(\mathbb{T}^3\). The periods \(L_1, L_2, L_3\) are positive and carry units of length. No numerical period is adopted. The stipulation is a scope choice. It is not an observation, and it is not derived from the Ware ansatz.

A field on \(\mathbb{T}^3\) is represented on the fundamental domain

\[
Q = [0, L_1] \times [0, L_2] \times [0, L_3]
\]

by components that agree on opposite faces:

\[
v_i(x + L_k e_k) = v_i(x)
\]

for each coordinate direction. That agreement is the chart form of a single-valued field on the torus. A field that fails it is a field on the rectangle \(Q\), not a field on \(\mathbb{T}^3\).

The closed torus has empty boundary. A surface integral "over the boundary of space" is therefore undefined on this model. Any surface integral used for momentum bookkeeping has to name a local closed surface inside the torus.

## 2. Global identity

Let \(\mathbf{v}\) be \(C^1\) on a neighborhood of \(Q\) and periodic in the sense above. The divergence theorem on the rectangle gives

\[
\int_Q (\nabla \cdot \mathbf{v})\, dV
=
\sum_{\text{six faces}} \text{outward flux}.
\]

On each pair of opposite faces the outward normals point in opposite directions, and periodicity makes the two face integrands equal. The six fluxes cancel in pairs. Hence

\[
\int_Q (\nabla \cdot \mathbf{v})\, dV = 0.
\]

This is the flat-torus chart form of the statement that the integral of a divergence over a closed manifold vanishes. The cycle-2 lemma is the same divergence theorem on a bounded region with boundary. Here the boundary terms cancel because the faces are identified, not because a complementary laboratory wall was omitted.

### Witness

The periodic field

\[
\mathbf{v} = \bigl(\sin(2\pi x_1/L_1),\, \sin(2\pi x_2/L_2),\, \sin(2\pi x_3/L_3)\bigr)
\]

has volume integral of divergence \(0\) and outward face-flux sum \(0\). The residuals are recorded in `notebooks/torus-flux-closure.py`.

## 3. Periodicity is necessary for that cancellation

The field \(\mathbf{v} = (x_1, 0, 0)\) is \(C^1\) on \(Q\) and is not periodic: the face values at \(x_1 = L_1\) and \(x_1 = 0\) differ by \(L_1\). Its outward face-flux sum is \(L_1 L_2 L_3\), which is not zero for positive periods. The divergence theorem on the rectangle still holds. The cancellation that used periodicity does not.

So the global vanishing is a property of fields on the torus. It is not a property of every field written on a rectangle.

## 4. Local slab and complementary flux

Let the local slab be

\[
B = [0, L_1/4] \times [0, L_2] \times [0, L_3],
\]

and let the complement in the chart be the slab from \(L_1/4\) to \(L_1\). The cut face is shared, with opposite outward orientations. For a \(C^1\) field on \(Q\),

\[
\int_B (\nabla \cdot \mathbf{v})\, dV
=
\int_{\partial B} \mathbf{v} \cdot \mathbf{n}_{\rm out}\, dA,
\]

and likewise for the complement. Adding the two identities cancels the shared cut and leaves the global face-flux sum. For a periodic field that global sum is \(0\), so

\[
F_B + F_{\rm complement} = 0,
\]

where each \(F\) denotes the outward flux of \(\mathbf{v}\) through the boundary of that slab.

On the witness of §2, the quarter-slab flux is \(L_2 L_3\) and the complement flux is \(-L_2 L_3\). The sum is \(0\). The global divergence integral is \(0\).

Dropping the complement leaves \(L_2 L_3 \neq 0\). That incomplete surface integral is not the global integral. It is not a net source on the closed torus.

### What a nonzero local flux does and does not say

The quarter-slab flux \(L_2 L_3\) is nonzero. It equals the integrated divergence inside the slab. The complement carries the opposite integrated divergence. A nonzero flux through a named local surface is compatible with the global identity. It is not, by itself, a force on the torus, and it is not evidence that momentum fails to close.

## 5. A flux through part of a face is not a closed-surface flux

The periodic field \(\mathbf{v} = \bigl(\sin(2\pi x_2/L_2),\, 0,\, 0\bigr)\) is divergence-free. Its closed face-flux sum on \(Q\) is \(0\). The integral of \(v_1\) over a full period in \(x_2\) is \(0\). The integral over the half-period window \(0 \le x_2 \le L_2/2\) is \(L_2 L_3 / \pi \neq 0\).

A nonzero integral over part of a face can coexist with a vanishing closed-surface flux. Reading the partial integral as a net source skips the rest of the closed surface.

## 6. Dimensions, limits, sensitivity

- Coordinates and periods have units of length. If \(\mathbf{v}\) is a momentum flux, with units of force per area, both sides of the slab identity have units of force. The chart check is written on the displayed witnesses and does not need a numerical unit.
- The identities use \(L_i > 0\). The limit \(L_2 \to 0\) or \(L_3 \to 0\) sends the quarter-slab flux \(L_2 L_3\) to \(0\), which is the collapsed face, not a physical period. The nonperiodic face gap \(L_1\) vanishes only in the excluded limit \(L_1 \to 0\).
- The limit \(L_i \to +\infty\) leaves the finite-period identification. The cancellation in §2 uses that identification. It is not a theorem about a field on unbounded \(\mathbb{R}^3\).
- The residuals do not contain \(0.08\), \(0.23\), or \(n_0\). Changing those pins cannot create a boundary on a closed torus and cannot cancel a missing unit in the coupling.

## 7. Coupling units, re-read and left open

The cycle-2 audit left \([\chi_{\rm vac}]\) and \([\Psi_{\rm info}]\) TBD. A re-read on 2026-12-20 of coherence-drive `docs/MATH_THEORY_CLOSURE.md` finds the indexed form

\[
T_{\rm eff}^{ij} = T_{\rm EM}^{ij} + W(n)\,\chi_{\rm vac}\,(\nabla\Psi_{\rm info})^{ij}.
\]

That file states that numerical values of \(\chi_{\rm vac}\) and of the surface quantity \(\mathcal{G}\) are not established. It lists C5, \(\chi_{\rm vac} = \kappa\,|\nabla\Psi_{\rm info}|\), and C6, \(\Psi_{\rm info} = A_0\), as proposed constitutive laws, not as derivations. Neither proposal is a unit assignment, and neither is adopted here.

The local M1 display writes \(\chi_{\rm vac}(\nabla\Psi_{\rm info})\) without the index pair. The two displays are recorded as different written forms. This cycle does not rewrite the M1 equation.

momentum-closure `COMPATIBLE_CLOSURE.md` cites coherence-drive `PHYSICS_COMPATIBLE_CLOSURE.md` and states \(F_d + F_X = 0\). The cited path `docs/PHYSICS_COMPATIBLE_CLOSURE.md` was not present in the coherence-drive `docs/` listing on 2026-12-20. The citation is not treated as a file this repository has checked.

Until a unit assignment survives the cycle-2 falsifier, \(T_{\rm eff}\) is not a \(C^1\) tensor field, and \(\mathbf{v}\) is not set equal to any row of it.

## 8. What is not concluded

- No net force, thrust, or acceleration.
- No reactionless propulsion.
- No statement that momentum fails to close. For a periodic \(C^1\) field the local flux and the complementary flux sum to zero.
- No application of these identities to \(T_{\rm eff}\).
- No numerical value for \(L_1, L_2, L_3\).
- No identification of the Ware pin with a period, a flux, or a force.

A later cycle can apply the requirement to a coupling only after the coupling is dimensionally closed and a specific \(C^1\) field on \(\mathbb{T}^3\) has been defined, with every local surface paired to its complement.
