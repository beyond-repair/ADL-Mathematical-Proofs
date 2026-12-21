# Rank and factoring audit of the written coupling

**Status**: Audit of written forms. Not a coupling theorem. Not a force statement.
**Cycle**: 4 (2026-12-21)
**Symbols**: `assumptions/canonical-symbol-registry.md` version 1.4. The sibling notation \((\nabla\Psi_{\rm info})^{ij}\) is quoted and is not adopted as a definition of the gradient. \(\chi_{\rm vac}\) and \(\Psi_{\rm info}\) keep units TBD.
**Premises**: A4-WC-02 for the statement that \(W(n)\) depends on the recursion index and not on the chart coordinates. A4-WC-04 for \([W(n)] = 1\). A1-SP-01 supplies the chart used by the face integrals. C5 and C6 are quoted and not adopted.

This note does not rewrite the M1 display or the sibling freeze. It does not assign units. It does not apply the torus momentum requirement to \(T_{\rm eff}\).

## 1. Two written forms

The M1 display in this repository is

\[
T_{\rm eff} = T_{\rm EM} + W(n)\,\chi_{\rm vac}(\nabla\Psi_{\rm info}).
\]

The sibling freeze, coherence-drive `docs/MATH_THEORY_CLOSURE.md` §3, re-read on 2026-12-21, writes

\[
T_{\rm eff}^{ij} = T_{\rm EM}^{ij} + W(n)\,\chi_{\rm vac}\,(\nabla\Psi_{\rm info})^{ij}.
\]

The same sibling section also writes

\[
\delta u_{\rm vac}(n) = W(n)\,\chi_{\rm vac}\,|\nabla\Psi_{\rm info}|
\]

and

\[
\Delta F(n) = W(n)\,\chi_{\rm vac}\,\mathcal{G}, \qquad \mathcal{G} = \oint (\nabla\Psi_{\rm info})^{ij}\, n_j\, dA.
\]

The sibling file states that numerical values of \(\chi_{\rm vac}\) and \(\mathcal{G}\) are not established. Its latest commit on 2026-12-21 is still `a2c7df54540ad17553ddca42318a7ce150ce012a` (2026-11-30). No unit assignment appeared in that re-read.

## 2. Rank

\(T_{\rm EM}^{ij}\) is a stress tensor: two spatial indices. A sum with \(T_{\rm EM}\) is defined only if the second term has the same index type.

If \(\Psi_{\rm info}\) is a scalar and \(\nabla\) is the spatial gradient, then \(\nabla\Psi_{\rm info}\) has one index. Its shape is \((3,)\). The stress shape is \((3, 3)\). Those shapes are unequal. `notebooks/coupling-rank-audit.py` records that SymPy refuses the sum of a length-3 vector and a \(3\times 3\) matrix.

So the scalar-gradient reading cannot be added to \(T_{\rm EM}\). Repairing that reading would require an unwritten map from a vector to a tensor. No such map is registered here, and none is adopted.

The sibling symbol \((\nabla\Psi_{\rm info})^{ij}\) carries two indices, so the written sum is at least typed as a tensor sum. The symbol \(\nabla\) applied to a scalar does not by itself produce two indices. The freeze does not write the construction that turns \(\Psi_{\rm info}\) into \((\nabla\Psi_{\rm info})^{ij}\). The same section's use of \(|\nabla\Psi_{\rm info}|\) is the magnitude of a one-index gradient. The two displays in that section do not define one object.

informational-flux-identity, quoted as that repository's status and not re-proved here, states that it does not decide which rank-2 reading the freeze intends. This audit reaches the same stopping point from the written forms alone.

## 3. Factoring

At fixed \(n\), A4-WC-02 makes \(W(n)\) independent of \(x_1, x_2, x_3\). A constant factor passes through a face integral. On the face \(x_1 = L_1/4\) with unit density, the residual between \(\int W\, dA\) and \(W\int dA\) is \(0\), with \(W = 2/25\). That residual is an identity of constancy. It does not validate the pin.

The sibling display \(\Delta F(n) = W(n)\,\chi_{\rm vac}\,\mathcal{G}\) also pulls \(\chi_{\rm vac}\) out of the integral. The same section introduces the scaling ratio under the words "fixed geometry, fixed \(\chi_{\rm vac}\)". Constancy of \(\chi_{\rm vac}\) is therefore a premise of that factoring. It is not a consequence of the integral sign.

Witness against an unstated constancy premise: on the same face, let the coefficient be \(1 + x_2/L_2\) and the density be \(1\). The face integral is \(3 L_2 L_3 / 2\). Pulling out the value at \(x_2 = 0\) gives \(L_2 L_3\). The residual is \(L_2 L_3 / 2 \neq 0\) for positive periods. Multiplying by the pin \(2/25\) changes the residual to \(L_2 L_3 / 25\), which is still not zero. The pin does not repair the factoring step.

C5, quoted and not adopted, sets \(\chi_{\rm vac} = \kappa\,|\nabla\Psi_{\rm info}|\). Under that proposal the coefficient varies wherever \(|\nabla\Psi_{\rm info}|\) varies. The witness above is not a solution of C5. It shows only that a varying coefficient falsifies the factoring step. The sibling conditional form that pulls \(\kappa\,|\nabla A_0|\) out of the integral needs the same constancy premise, and the freeze does not state it as a separate assumption.

## 4. Dimensions, limits, sensitivity, conservation

- The rank obstruction is a shape obstruction. It remains if every symbol is declared dimensionless, and it remains if units are later assigned. A unit assignment does not turn a vector into a stress.
- The cycle-2 homogeneity condition is unchanged: \([\chi_{\rm vac}(\nabla\Psi_{\rm info})] = [T_{\rm EM}]\) cannot be checked while the units and the rank construction are both open.
- Limit: \(L_2 \to 0\) sends the factoring residual \(L_2 L_3 / 2\) to \(0\). That limit collapses the face. It is outside the positive-period chart.
- Sensitivity: the nonzero residual survives multiplication by \(2/25\). Replacing \(0.08\) by another nonzero constant would rescale the residual and would not make it zero. The factoring failure is insensitive to the pin in that sense.
- Conservation: a surface integral of an undefined rank cannot be inserted into the cycle-3 torus requirement. \(\mathbf{v}\) stays unidentified with a row of \(T_{\rm eff}\). No complementary-flux statement is made about \(\Delta F\).

## 5. What is not concluded

- No unit assignment for \(\chi_{\rm vac}\) or \(\Psi_{\rm info}\).
- No choice among Hessian, outer-product, or other rank-2 constructions.
- No adoption of C5 or C6.
- No evaluation of \(\mathcal{G}\), and no claim that \(\Delta F\) is nonzero.
- No net force, thrust, or momentum-nonconservation statement.
- No rewrite of the M1 equation or of the sibling freeze.

A later cycle can treat the coupling as a tensor equation only after one rank-2 construction is registered as a new premise and the units of that construction survive the cycle-2 falsifier. Factoring \(\chi_{\rm vac}\) out of a surface integral waits on a constancy premise, or on leaving the coefficient inside the integral.
