# Canonical Symbol Registry — Ware Constant & Related

**Rule**: One active definition per symbol. Redefinition requires version increment + deprecation notice + compatibility statement.

**Version**: 1.4 (2026-12-21, cycle 4). Quotes the sibling indexed symbol \((\nabla\Psi_{\rm info})^{ij}\) without adopting a construction. Does not change the locked meaning of \(W\), and does not change \(\xi\), \(n_0\), \(W(n)\), \(W_\star\), \(\chi_{\rm vac}\), \(\Psi_{\rm info}\), \(T_{\rm eff}\), \(T_{\rm EM}\), \(y\), \(\rho\), or the torus chart symbols.

Compatibility with 1.3: every 1.3 row is unchanged. The quoted indexed symbol is not a redefinition of \(\nabla\Psi_{\rm info}\), which remains unconstructed in this repository.

| Symbol | Definition | Units / Domain | Provenance | Status |
|--------|------------|----------------|------------|--------|
| W | Baseline Ware reference value = 0.08. Aliases used elsewhere for this same pin, and not separate symbols: task name \(W_0\), m2-renormalization-law identifier `W0`. | Dimensionless (current usage). Exact decimal encoding used in symbolic checks: \(2/25\). | Research convention (A1) | Locked (convention only) |
| W(n) | Recursive ansatz \(W(n) = W \exp(\xi(n-n_0))\) | Dimensionless if \(W\), \(\xi\), and \(n\) are | Provisional ansatz | Hypothesis |
| n | Recursion index. Real for continuous identities; integer for the one-step recurrence. | Dimensionless. A dimensionful assignment is inconsistent with a pure-number \(\xi\) (see the cycle-1 derivation). Previous wording "integer or real (as specified)" did not assign a physical unit; v1.1 records that reading. | Normalization index | Provisional |
| \(n_0\) | Normalization index in the ansatz. Value 3. Code name in m2-renormalization-law: `N_PIN`. | Dimensionless. Same dimension as \(n\). | Written ansatz, sibling canonical form | Provisional parameter |
| \(\xi\) | Exponential coefficient in the ansatz. Written value 0.23. Code name in m2-renormalization-law: `XI`. Exact decimal encoding used in symbolic checks: \(23/100\). | Dimensionless per index step, in the consistent reading. Not \(1/\mathrm{length}\) or \(1/\mathrm{time}\) unless a unit is declared, which the written numeral does not do. | Unvalidated parameter of the ansatz | Hypothesis |
| \(W_\star\) | Distinct quantity \(1/(4\pi)\). Not equal to \(W\), and not a value of \(W(n)\). | Dimensionless | ware-constant-phenomenology and m2-renormalization-law, quoted here so the two symbols cannot collapse | External; not a pin of this ansatz |
| \(\alpha\) | Not used in this repository. In sierpinski-geometry-045, \(\alpha = 0.45\) is a design scale factor. Do not assign \(\alpha\) to 0.23. | External | Collision guard | Reserved / external |
| \(\chi_{\rm vac}\) | Vacuum susceptibility / coherence factor | TBD (dimensional analysis required) | Coherence Drive model | Theoretical |
| \(\Psi_{\rm info}\) | Informational potential / field | TBD | Informational physics | Theoretical |
| \(T_{\rm eff}\) | Effective stress-energy tensor | Energy/volume or equivalent | Coherence Drive proposal | Theoretical |
| \(T_{\rm EM}\) | Electromagnetic stress-energy tensor | Standard | Physics | Established (background) |
| \(y\) | Positive real sequence at integer indices. Input a future dataset would have to supply before A4-WC-02 can be tested. Not a laboratory quantity in this repository. | Dimensionless if compared with \(W(n)\). A dimensionful \(y\) is a different comparison. | `proofs/a4-wc-02-falsification-protocol.md` | Protocol placeholder |
| \(\rho(n)\) | Ratio of successive ratios, \(y(n+2)y(n)/y(n+1)^2\). Acceptance value of the exponential-affine shape: \(1\). | Dimensionless | Same protocol | Protocol placeholder |
| \(\mathbb{T}^3\) | Closed flat 3-torus used as the model space for momentum bookkeeping. Empty boundary. | Compact 3-manifold. Periods below fix the flat chart. | A1-SP-01 | Modeling stipulation |
| \(L_1, L_2, L_3\) | Positive periods of the flat chart on \(\mathbb{T}^3\). No numerical values are adopted. | Length. Each \(L_i > 0\). | Same stipulation | Symbolic periods |
| \(x_1, x_2, x_3\) | Coordinates on the fundamental domain \([0, L_1]\times[0, L_2]\times[0, L_3]\). Not the sequence \(y\), and not the recursion index \(n\). | Length | Same chart | Chart coordinates |
| \(\mathbf{v}\) | Flux field of the torus requirement. A \(C^1\) periodic map on the chart. Not identified with a row of \(T_{\rm eff}\). | Unassigned until a coupling supplies a tensor. The chart checks do not need that assignment. | `proofs/torus-momentum-closure-requirement.md` | Lemma field |
| \((\nabla\Psi_{\rm info})^{ij}\) | Sibling notation for a rank-2 object in the indexed coupling. The construction from \(\Psi_{\rm info}\) is not written in the freeze and is not adopted here. Not the scalar gradient. | TBD. Two indices are written; units are not. | coherence-drive `docs/MATH_THEORY_CLOSURE.md` §3, quoted | Quoted; construction undefined |

**Notes**
- All symbols require explicit units and domain before use in any derivation.
- Numerical coincidence with 0.08 does not upgrade status.
- \(W(3) = 0.08\) is normalization of the ansatz, not evidence that the pin is a physical constant.
- \(W\) and \(W_\star\) are not interchangeable. Their difference is \((8\pi - 25)/(100\pi) \neq 0\) because \(\pi \neq 25/8\).
- Deprecated indexing \(W(n) = W\exp(\xi(n-1))\) is out of scope for new work here. It is a different function: it equals \(e^{2\xi} W(n)\), and \(e^{2\xi} \neq 1\).
- See M1-source-reconciliation.md for the M1 status table. Cycles 1–4 do not reopen those locks.
- A scalar gradient cannot be added to \(T_{\rm EM}\). The quoted indexed symbol is not thereby defined.
- \(\mathbf{v}\) is not \(T_{\rm eff}\), and a nonzero slab flux of \(\mathbf{v}\) is not a force.
- \(\rho(n) = 1\) is a structural target. It is not a rewriting of \(0.08\) or \(0.23\). Passing it would not select those pins. The protocol has no dataset.
