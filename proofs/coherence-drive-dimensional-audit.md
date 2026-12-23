# Dimensional audit of the Coherence Drive coupling

**Status**: Audit of a written equation. Not a coupling theorem. Not a force statement.
**Cycle**: 2 (2026-12-13)
**Symbols**: `assumptions/canonical-symbol-registry.md` version 1.2. This note adds no symbol. \(W(n)\) stays dimensionless in the adopted reading (A4-WC-04). \(\chi_{\rm vac}\), \(\Psi_{\rm info}\), and \(T_{\rm eff}\) keep the units already registered. Those units are not completed here.
**Premises**: The displayed equation is the theoretical model copied in `docs/M1-source-reconciliation.md`. Class A4. \(T_{\rm EM}\) is the established electromagnetic stress-energy tensor (registry: energy per volume, or an equivalent stress unit). \(W(n)\) is the provisional ansatz, dimensionless.

## The equation under audit

\[
T_{\rm eff} = T_{\rm EM} + W(n)\,\chi_{\rm vac}(\nabla \Psi_{\rm info}).
\]

The surface integral written next to it in the M1 note is not audited as a force. See `proofs/momentum-closure-surface-flux.md`. No term is given a unit in order to make the sum close.

## Homogeneity

A sum is dimensionally admissible only if every term has the dimension of the sum. So a necessary condition, if the written sum is a sum of tensors of one type, is

\[
[T_{\rm eff}] = [T_{\rm EM}] = \bigl[W(n)\,\chi_{\rm vac}(\nabla \Psi_{\rm info})\bigr].
\]

A4-WC-04 fixes \([W(n)] = 1\). The condition collapses to

\[
\bigl[\chi_{\rm vac}(\nabla \Psi_{\rm info})\bigr] = [T_{\rm EM}].
\]

The registry does not define the operator \(\nabla\) on \(\Psi_{\rm info}\), and it does not define \([\chi_{\rm vac}]\) or \([\Psi_{\rm info}]\). Both remain TBD. The product on the left is therefore not a quantity with a determined dimension. The necessary condition cannot be checked, and it is not satisfied by any assignment this repository has made.

## What is not fixed by choosing a reading of \(\nabla\)

The ordinary spatial gradient is an extra stipulation, and this cycle leaves it unadopted. Under that stipulation \(\nabla\) would contribute \(\mathrm{L}^{-1}\), and the necessary condition would become

\[
[\chi_{\rm vac}]\,[\Psi_{\rm info}]\,\mathrm{L}^{-1} = [T_{\rm EM}].
\]

Any factorization of the right-hand side into a pair \(([\chi_{\rm vac}], [\Psi_{\rm info}])\) meets that one equation. Examples of distinct factorizations, none of them selected:

- \([\Psi_{\rm info}] = 1\) and \([\chi_{\rm vac}] = [T_{\rm EM}]\,\mathrm{L}\);
- \([\chi_{\rm vac}] = 1\) and \([\Psi_{\rm info}] = [T_{\rm EM}]\,\mathrm{L}\);
- \([\Psi_{\rm info}] = \mathrm{L}\) and \([\chi_{\rm vac}] = [T_{\rm EM}]\).

A necessary condition with more than one solution is not a unit assignment. Adopting one factorization would be a new A4 premise. It is not introduced.

If \(\nabla\) is not a spatial derivative, the symbol does not contribute \(\mathrm{L}^{-1}\) either. There is then no unit to move.

## Boundary, limit, sensitivity

- If \(W(n) = 0\), the second term is zero in any unit system in which the product is defined, and \(T_{\rm eff} = T_{\rm EM}\). That limit is dimensionally the electromagnetic tensor alone. It does not assign units to the second term, which is the term the model adds.
- \(\xi \to 0\) sends \(W(n)\) to the pin \(W\) and leaves the product \(\chi_{\rm vac}(\nabla \Psi_{\rm info})\) untouched. The limit does not close the units.
- \(\partial W / \partial \xi = 0\) at \(n = n_0\). Changing the numeral \(0.23\), or replacing \(0.08\) by another dimensionless scale, multiplies the second term by a pure number. A pure number does not repair a missing dimension. The defect is insensitive to both pins.

## Conservation

Dimensional homogeneity is prior to a conservation statement. The momentum-closure lemma in `proofs/momentum-closure-surface-flux.md` is not applied to \(T_{\rm eff}\), because this audit does not produce a tensor field to which the lemma's regularity hypotheses could refer.

## Verdict

The coupling, as written, is not a dimensionally closed equation. No coupling theorem is stated. \(\chi_{\rm vac}\) and \(\Psi_{\rm info}\) stay TBD in the registry. \(T_{\rm eff}\) stays a theoretical symbol whose registered unit (energy per volume) is the unit it would need in order to be added to \(T_{\rm EM}\), not a unit that has been shown to match the second term.

## Cycle 3 pointer (2026-12-20)
A re-read of the sibling freeze still finds no units for \(\chi_{\rm vac}\) or \(\Psi_{\rm info}\). The proposed laws C5 and C6 are not adopted. The audit verdict is unchanged. The torus momentum requirement does not supply the missing units.

## Cycle 4 pointer (2026-12-21)
The rank audit in `proofs/coupling-rank-and-factoring-audit.md` finds a second obstruction, prior to units: a scalar gradient is not a stress. The unit verdict of this note is unchanged.

## Falsifier for a later unit assignment

A proposed assignment of \([\chi_{\rm vac}]\) and \([\Psi_{\rm info}]\) is rejected if the two sides of the sum then disagree, or if the assignment gives \(\xi\) a unit. Giving \(\xi\) a unit changes the written ansatz; that reading was already excluded in the cycle-1 derivation. Agreement of a numerical \(W(n)\) with \(0.08\) is not a unit check.
