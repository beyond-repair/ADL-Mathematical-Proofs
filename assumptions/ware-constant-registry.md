# Assumption Registry: Ware Constant Phenomenology

## Class definitions (local A1–A4)

This file already classified rows as A1 (User), A2 (Empirical), A3 (Literature), and A4 (Model). Those four labels are followed exactly. The definitions below state what that usage means. They do not rename the classes.

| Class | Label | Definition used in this registry |
|-------|--------|----------------------------------|
| A1 | User | A stipulation adopted by explicit direction. It fixes a convention or a scope choice. It is not evidence that the stipulation is a law of nature. |
| A2 | Empirical | A claim that a value or pattern appears in recorded data, artifacts, or computational sweeps. Appearance is not a derivation. |
| A3 | Literature | A claim about what the published record does or does not establish. A survey that is still incomplete stays incomplete. |
| A4 | Model | A modeling ansatz, coupling, or functional form introduced as a hypothesis. It remains a hypothesis until a separate verification removes that status. |

ADL-SEEM v3.0, as published in [beyond-repair/ADL-SEEM](https://github.com/beyond-repair/ADL-SEEM) `docs/RESPONSE_CONTRACT.md` and `docs/CONSTITUTION.md` (read 2026-12-12), does not define this A1–A4 taxonomy. It defines an evidence hierarchy and confidence labels. Those are followed in `docs/methodology.md`. This registry keeps the local class names rather than inventing a second taxonomy or pretending the constitution contains one.

## Registry

| ID | Type | Statement | Status | Evidence / Notes |
|----|------|-----------|--------|------------------|
| A1-WC-01 | A1 (User) | Phenomenological baseline value W = 0.08 is the working research convention and reference point. | Locked (convention only) | Explicit user direction. Not an established fundamental constant. Task name \(W_0\) and m2 identifier `W0` mean this same pin. |
| A1-WC-02 | A1 (User) | New recursion work in this repository uses normalization index \(n_0 = 3\). The indexing \(W\exp(\xi(n-1))\) is out of scope. | Locked (scope only) | Directed by the cycle-1 formula and by the sibling deprecation in m2-renormalization-law. Not a proof that every historical note using the other index was algebraically false; the two functions differ by the constant factor \(e^{2\xi}\). |
| A2-WC-01 | A2 (Empirical) | Value appears in prior M1/M2 exponential sweeps. | Pending Validation | Requires extraction from original artifacts. Numerical agreement ≠ derivation. Cycle 1 did not extract those artifacts and does not close this row. |
| A3-WC-01 | A3 (Literature) | No direct literature identification of 0.080000 as fundamental; treated as emergent or provisional. | Active | Literature survey incomplete. Unchanged in cycle 1. Portfolio repositories are artifacts, not a completed literature survey. |
| A4-WC-01 | A4 (Model) | Recursive form W(n) or informational/Proca screening may produce a characteristic scale near 0.08. | Hypothesis / Provisional ansatz | Not verified. Subject to falsification. |
| A4-WC-02 | A4 (Model) | The function under study is \(W(n) = W\exp(\xi(n-n_0))\) with written pins \(W = 0.08\), \(\xi = 0.23\), \(n_0 = 3\). | Hypothesis / Provisional ansatz | Canonical form quoted from m2-renormalization-law. Algebraic consequences are identities of this definition. They do not establish the definition. |
| A4-WC-03 | A4 (Model) | \(\xi = 0.23\) is a free parameter of A4-WC-02. | Unvalidated parameter | Not derived in this repository. Sibling derivation inventory records 0.23 as not derived. That citation is not a derivation either. |
| A4-WC-04 | A4 (Model) | The dimensionally consistent reading of the written ansatz is that \(n\), \(n_0\), \(\xi\), \(W\), and \(W(n)\) are dimensionless. | Working reading | Forced by a pure-number \(\xi\) together with the dimensionless registry entry for \(W\). A dimensionful \(n\) with that pure-number \(\xi\) is inconsistent. |
| A1-SP-01 | A1 (User) | Momentum bookkeeping in this repository models physical space as a closed, finite, flat 3-torus with positive periods \(L_1, L_2, L_3\). | Locked (scope only) | Explicit cycle direction. A scope stipulation, not an observation and not a derivation from \(W(n)\). No numerical period is adopted. Classified A1 because the direction fixes scope. It is not an A4 functional form of the Ware ansatz. |

## Critical Status Distinction (M1 Correction)
- **W = 0.08 is locked as a research convention and reference value.**
- It is **not** established as a fundamental physical constant.
- Numerical agreement (e.g., W(3) = 0.08 · e⁰ = 0.08) verifies arithmetic only, not physical derivation or significance.
- Recursive normalization, exponential coefficient, and Coherence Drive coupling remain provisional/theoretical until independently validated.
- \(W_\star = 1/(4\pi)\) is a different symbol. Proximity to 0.08 is not identity.

## Locked Invariants
- Symbol W (baseline): Research reference value = 0.08 (dimensionless in current usage). Redefinition requires MAJOR version + Compatibility Report.
- No symbol drift: Every variable must have one explicit definition, units, domain, and provenance.
- No propulsion claim is open in this registry. Momentum closure is not an assumption granted here; it is an unmet prerequisite recorded in the research log.

## Open Questions
- Exact provenance and first-principles derivation of baseline W.
- Dimensional consistency of the Coherence Drive coupling. Cycle 2 audited the written sum and left \([\chi_{\rm vac}]\) and \([\Psi_{\rm info}]\) TBD. Cycle 3 re-read the sibling freeze and still found no unit assignment. Cycle 4 records that a scalar gradient cannot be added to \(T_{\rm EM}\), that the sibling rank-2 construction is unwritten, and that pulling \(\chi_{\rm vac}\) out of a surface integral needs a constancy premise. C5 and C6 remain unadopted proposals. The coupling is not dimensionally closed, and no coupling theorem is stated. Records: `proofs/coherence-drive-dimensional-audit.md`, `proofs/coupling-rank-and-factoring-audit.md`. The surface-flux identity and the torus requirement are not applied to \(T_{\rm eff}\).
- Execution of the A4-WC-02 falsification protocol. The observable is named: \(\rho(n) = 1\), which is not \(0.08\) or \(0.23\). The dataset, the identification of \(y\), and the uncertainty interval are still absent, so the protocol is not run and A4-WC-02 is not upgraded. Record: `proofs/a4-wc-02-falsification-protocol.md`.
- Whether \(\xi = 0.23\) has a derivation that does not put the value in by hand.
- Living list for cycle 1: `docs/research-log.md`.
