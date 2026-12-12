# Canonical Symbol Registry — Ware Constant & Related

**Rule**: One active definition per symbol. Redefinition requires version increment + deprecation notice + compatibility statement.

**Version**: 1.1 (2026-12-12, cycle 1). Clarifies units of \(n\) and adds \(\xi\), \(n_0\), and \(W_\star\). Does not change the locked meaning of \(W\).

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

**Notes**
- All symbols require explicit units and domain before use in any derivation.
- Numerical coincidence with 0.08 does not upgrade status.
- \(W(3) = 0.08\) is normalization of the ansatz, not evidence that the pin is a physical constant.
- \(W\) and \(W_\star\) are not interchangeable. Their difference is \((8\pi - 25)/(100\pi) \neq 0\) because \(\pi \neq 25/8\).
- Deprecated indexing \(W(n) = W\exp(\xi(n-1))\) is out of scope for new work here. It is a different function: it equals \(e^{2\xi} W(n)\), and \(e^{2\xi} \neq 1\).
- See M1-source-reconciliation.md for the M1 status table. Cycle 1 does not reopen those locks.
