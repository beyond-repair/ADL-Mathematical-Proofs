# M1: Mathematical Source Reconciliation

**Milestone Goal**: Prevent provisional phenomenological assumptions from becoming established mathematical results through repetition.

## Governing Rules
1. **No symbol drift**: Every variable must have one explicit definition, units, domain, and provenance.
2. **No assumption laundering**: Hypotheses must remain hypotheses until independently verified.
3. **No proof by numerical agreement**: A value matching a proposed constant does not establish its physical significance.

## Source Reconciliation Findings
Existing source notes preserve important distinctions:

| Item                     | Existing definition / Role                          | Status                |
| ------------------------ | --------------------------------------------------- | --------------------- |
| Baseline Ware value      | W = 0.08 (research reference)                       | Working invariant (convention) |
| Recursion normalization  | W(n) form; e.g. W(3) = 0.08 · e⁰ = 0.08          | Provisional ansatz    |
| Reference index          | Normalization point (n=3 or equivalent)             | Normalization point   |
| Exponential coefficient  | Free parameter in recursive expression              | Unvalidated parameter |
| Coherence Drive coupling | Theoretical coupling term                           | Theoretical model     |
| Momentum closure         | Surface integral of effective stress tensor         | Required validation   |

**Normalization note**: W(3) = 0.08 · e⁰ = 0.08 verifies arithmetic only, not physical derivation.

## Coherence Drive Proposed Structure (Theoretical)
```
\mathbf{F}_{\text{surface}} = \oint T_{\text{eff}}^{ij} \, dA_j
T_{\text{eff}} = T_{\text{EM}} + W(n) \chi_{\rm vac} (\nabla \Psi_{\text{info}})
```
These equations remain theoretical until dimensions, field definitions, conservation properties, and boundary conditions are established.

## Immediate Next
Build the canonical Ware Constant mathematical specification (symbol table + assumptions + derivations + numerical checks + explicit falsification criteria). No changes to proposed constants or equations without documented justification.

## Cycle 1 pointer (2026-12-12)
M2 has started. The ansatz \(W(n) = 0.08\,e^{0.23(n-3)}\) is given algebraic identities and a SymPy check in `proofs/ware-constant-recursion-derivation.md` and `notebooks/ware-constant-symbolic.py`. Those identities do not modify the M1 locks: \(W = 0.08\) stays a research convention, normalization stays arithmetic, and the Coherence Drive coupling stays theoretical. No propulsion claim is added. Symbol-registry version 1.1 adds \(\xi\), \(n_0\), and \(W_\star\) without redefining \(W\).

## Cycle 2 pointer (2026-12-13)
The M1 locks are unchanged. Cycle 2 machine-checks the cycle-1 identities and audits the coupling. The audit does not assign units to \(\chi_{\rm vac}\) or \(\Psi_{\rm info}\), does not apply a momentum identity to \(T_{\rm eff}\), and does not add a propulsion claim. Symbol-registry version 1.2 adds only the falsification placeholders \(y\) and \(\rho\).

## Cycle 3 pointer (2026-12-20)
The M1 locks are unchanged. Cycle 3 records the momentum-closure requirement on the closed flat 3-torus stipulated by A1-SP-01. The coupling units remain TBD, the requirement is not applied to \(T_{\rm eff}\), and no propulsion claim is added. Symbol-registry version 1.3 adds the torus chart symbols and does not redefine \(W\) or the sequence \(y\).

## Cycle 4 pointer (2026-12-21)
The M1 locks are unchanged. Cycle 4 audits the rank of the written coupling and the factoring of \(\chi_{\rm vac}\). It does not rewrite the M1 display, does not assign units, and does not add a propulsion claim. Symbol-registry version 1.4 quotes the sibling indexed symbol and does not define it.
