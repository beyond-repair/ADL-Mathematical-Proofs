# Ware Constant Phenomenology — Outline & Derivation Sketch

**Status**: Outline / Hypothesis (Pending full formalization, symbolic verification, and falsification)

**Objective**: Maintain a rigorous distinction between the research reference value and any proposed physical derivation or significance.

## Critical Status (M1 Correction)
- Baseline W = 0.08 is a **locked research convention and reference value only**.
- It is **not** an established fundamental physical constant.
- Numerical agreement (e.g., normalization arithmetic) does not establish derivation or physical meaning.

## Assumptions (see /assumptions/ware-constant-registry.md and canonical-symbol-registry.md)
- A1: W = 0.08 as working reference (convention).
- A4: Recursive W(n) and Coherence Drive coupling are provisional/theoretical.

## Derivation Sketch (Provisional)
1. Distinguish baseline W from recursive W(n).
2. Any Proca-like or informational screening Lagrangian must first pass dimensional analysis and conservation checks.
3. Stationary points or eigenvalues near 0.08 are hypotheses until symbolically verified and falsification-resistant.

## Falsification Paths (Required before upgrade)
- Symbolic stationary analysis (SymPy) under minimal assumptions.
- Dimensional consistency and boundary-condition checks.
- Parameter sensitivity; demonstrate that agreement is not accidental.
- Independent disproof attempts.

## Confidence
Hypothesis / Provisional ansatz — Numerical agreement alone is insufficient.

## Next (Recommended Sequence)
- M1 complete: Canonical symbol registry + source reconciliation.
- M2 cycle 1 (started 2026-12-12): algebraic identities of \(W(n) = 0.08\,e^{0.23(n-3)}\) are written in `proofs/ware-constant-recursion-derivation.md` and checked by `notebooks/ware-constant-symbolic.py`. The ansatz remains a hypothesis. \(W = 0.08\) remains a convention.
- M3 cycle 2 (2026-12-13): the Lean placeholders are replaced by compiled proofs of the algebraic identities. The ansatz remains a hypothesis. \(W = 0.08\) remains a convention.
- M4: the coupling was audited and left dimensionally unclosed (`proofs/coherence-drive-dimensional-audit.md`). A surface-flux lemma is on record and is not applied (`proofs/momentum-closure-surface-flux.md`). Cycle 3 states the complementary-flux requirement on a closed flat 3-torus (`proofs/torus-momentum-closure-requirement.md`) and does not apply it to \(T_{\rm eff}\). Cycle 4 audits rank and factoring (`proofs/coupling-rank-and-factoring-audit.md`). No propulsion claim.
- M5: the falsification observable is named, \(\rho(n) = 1\), and the protocol is not executed (`proofs/a4-wc-02-falsification-protocol.md`). Numerical agreement with 0.08 is not that campaign.
