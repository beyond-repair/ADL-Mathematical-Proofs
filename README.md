# ADL-Mathematical-Proofs

Mathematical proofs, formalizations, and rigorous derivations around Atomic Dream Labs theoretical frameworks.

This repository separates three things that are easy to collapse: a research convention, an algebraic identity of a provisional formula, and a physical claim. Only the first two are in scope, and only the identities are proved.

## Current milestone

**M1: Mathematical Source Reconciliation** — complete as a lock. \(W = 0.08\) is a research convention, not a fundamental constant. See `docs/M1-source-reconciliation.md`.

**M2 cycle 1 (2026-12-12)** — identities of the provisional recursion

\[
W(n) = 0.08\, e^{0.23(n-3)}
\]

are written in `proofs/ware-constant-recursion-derivation.md` and checked with SymPy. The formula remains a hypothesis (A4). Normalization \(W(3) = 0.08\) is algebra, not validation. Cycle record: `docs/research-log.md`.

**M3 cycle 2 (2026-12-13)** — the same identities are machine-checked in `formalizations/WareConstantRecursion.lean` (Lean 4.36.0, Mathlib v4.36.0, no `sorry`). The pins are definitions, encoding \(0.08 = 2/25\) and \(0.23 = 23/100\). `machineChecked` reports that algebraic check only. A dimensional audit leaves the Coherence Drive coupling unclosed. A surface-flux lemma is stated and not applied. A falsification protocol names the observable \(\rho(n) = 1\) and is not run on a dataset. Claim level unchanged.

**M4 cycle 3 (2026-12-20)** — momentum bookkeeping is stated on the closed flat 3-torus of A1-SP-01. Periodic \(C^1\) fields have vanishing global divergence integral, and a local slab flux is cancelled by the complementary slab. The chart checks are in `notebooks/torus-flux-closure.py`. The coupling units stay TBD, so the requirement is not applied to \(T_{\rm eff}\). No force claim. Cycle record: `docs/research-log.md`.

**M4 cycle 4 (2026-12-21)** — the written coupling is audited for tensor rank and for the step that pulls \(\chi_{\rm vac}\) out of a surface integral. A scalar gradient cannot be added to \(T_{\rm EM}\). The sibling rank-2 construction is unwritten. A coefficient that varies on a face does not factor out of the integral. Units stay TBD. Record: `proofs/coupling-rank-and-factoring-audit.md`.

## Status legend

| Status | Meaning |
|--------|---------|
| Locked (convention) | Stipulated reference. Not a physical result. |
| Identity | Consequence of a stated definition. |
| Hypothesis / provisional ansatz | Model form under study. Not verified. |
| Theoretical model | Equations written. Units or conservation still open. |
| Pending validation | Source artifact not yet extracted. |
| Not derived | Sought and not obtained. A citation of that fact is not a derivation. |
| Rejected | Failed a named test, or excluded by a named contradiction. |
| Unsupported | A physical claim this repository does not make. |
| Unproved placeholder | Lean `sorry` or an outline. Not a proof. |

The evidence order and the rules for what may move a status upward are in `docs/methodology.md`.

## Focus areas

### Ware recursion

The locked pin is \(W = 0.08\) (A1). The task name \(W_0\) and the `W0` constant in m2-renormalization-law are this same pin, not a second symbol. The provisional ansatz is

\[
W(n) = W \exp\bigl(\xi (n - n_0)\bigr), \quad \xi = 0.23,\ n_0 = 3.
\]

Cycle 1 proves, from that definition only: normalization, the constant ratio \(W(n+1)/W(n) = e^{\xi}\), \(dW/dn = \xi W\), strict increase when the pins are positive, log-linearity, parameter sensitivities (including \(\partial W/\partial \xi = 0\) at the pin), the limiting cases, distinctness from the deprecated \((n-1)\) indexing, and distinctness from \(W_\star = 1/(4\pi)\). It also records the dimensional reading. A dimensionful index together with the pure number \(0.23\) is inconsistent.

None of that selects \(0.08\) or \(0.23\) from a physical principle. Sibling inventories say those values are not derived. This repository does not reopen that claim.

### Coherence Drive and the Digital Coherence Hypothesis

Coherence Drive coupling of the form \(T_{\rm eff} = T_{\rm EM} + W(n)\,\chi_{\rm vac}(\nabla \Psi_{\rm info})\) remains a theoretical model. \(\chi_{\rm vac}\) and \(\Psi_{\rm info}\) still have no units in the symbol registry. Until they do, the coupling is not a dimensionally closed equation.

No force, thrust, or reactionless-propulsion claim follows from writing that coupling down. Momentum closure — net force as a non-canceling surface flux, with the complementary flux accounted for — has to be established before any propulsion statement. It is not established here.

The Digital Coherence Hypothesis is a named hypothesis in the informational-fork notes linked below. It is not a theorem of this repository.

### Informational physics invariants

The informational fork protocol is a falsifiable hypothesis about local production costs, not a measured non-local effect. The closed-surface flux identity in the informational-flux repository is a mathematical constraint and, by that repository's own status, selects no value of \(W\) and predicts no thrust. This repository has not re-proved that identity.

### Scale-dependent spectral structure

Spectral and geometric calculations live in the finite-gasket and 0.45-geometry repositories linked below. They are the neighboring corpus for later invariant work. An org-wide repository search on 2026-12-12 did not find a repository named Invariant Hunt. This repository does not yet contain an invariant-hunt theorem, and it does not treat a numerical hit near \(0.08\) as one.

### New-mathematics discovery contracts

The contract for new mathematical work in this repository is the verification protocol: one definition per symbol, assumptions labeled A1–A4 before use, falsification criteria stated before a status upgrade, and deterministic checks where the claim is algebraic. No separate discovery-procedure repository was found in the org listing consulted on 2026-12-12. The contract is `docs/methodology.md`.

### ADL-SEEM

Evidence hierarchy and confidence labels follow ADL-SEEM v3.0 as published in the ADL-SEEM response contract. The A1–A4 assumption classes are local to this repository; that constitution does not define them. Definitions used here are stated in `assumptions/ware-constant-registry.md`.

## Evidence hierarchy

Adopted from ADL-SEEM v3.0, highest first:

1. Formal mathematics
2. Deterministic computation
3. Direct experimental data
4. User-provided artifacts
5. Peer-reviewed literature
6. High-quality web sources
7. Model priors

A lower rung does not promote a claim that a higher rung has not established. Numerical agreement is not a proof. Full rules: `docs/methodology.md`.

## Contribution guidelines

1. Register every new symbol in `assumptions/canonical-symbol-registry.md` before using it. One active definition, with units, domain, and provenance. Do not reuse \(\alpha\) for \(\xi\): in the geometry repository \(\alpha = 0.45\) is a design scale.
2. Register premises in an assumption registry before the derivation. Use A1 User, A2 Empirical, A3 Literature, A4 Model exactly as defined in `assumptions/ware-constant-registry.md`.
3. Keep \(W = 0.08\) a convention unless a later cycle explicitly versions that lock. Do not describe it as a proven physical constant. Do not replace it with \(W_\star = 1/(4\pi)\).
4. State the status of each result with the legend above. An identity of an ansatz must say that it is an identity of the ansatz.
5. Cite the evidence hierarchy. Do not launder an assumption into a conclusion, and do not treat a numerical match as a derivation.
6. Prefer a written proof plus a fail-closed symbolic check. Tolerant float comparisons are not the standard for identities.
7. Include a falsification path. For an algebraic claim, the path is a non-zero residual or a counterexample. For a physical reading, name the observable first; do not add the reading without it.
8. Do not add reactionless-propulsion or momentum-nonconservation claims. A propulsion statement waits on a completed momentum-closure argument.
9. Quote sibling repositories as their own status. Do not import a preserved historical sentence that calls \(W\) a universal constant.
10. Append a dated research-log entry for the cycle. Open a pull request for review. Lock a new invariant only after the stated falsification attempt has been recorded.

## Repository structure

```
/
├── proofs/             # Written arguments. Identities are labeled as identities.
├── formalizations/     # Lean proofs of the recursion identities. A `sorry` would be unproved.
├── notebooks/          # Symbolic checks (SymPy). Not physical fits.
├── assumptions/        # Symbol registry and A1–A4 assumption registry.
├── references/         # Literature mappings. Empty aside from the placeholder.
├── docs/               # M1 lock, verification protocol, research log.
└── tests/              # Pytest for the symbolic checks.
```

Cycle-1 entry points:

- `proofs/ware-constant-recursion-derivation.md`
- `notebooks/ware-constant-symbolic.py`
- `tests/test_ware_constant_symbolic.py`
- `formalizations/WareConstantRecursion.lean` (algebraic identities compiled; not a physical constant)
- `proofs/coherence-drive-dimensional-audit.md`
- `proofs/momentum-closure-surface-flux.md`
- `proofs/a4-wc-02-falsification-protocol.md`
- `proofs/torus-momentum-closure-requirement.md`
- `notebooks/torus-flux-closure.py`
- `proofs/coupling-rank-and-factoring-audit.md`
- `notebooks/coupling-rank-audit.py`
- `docs/research-log.md`

## Related repositories

Links below were checked against the `beyond-repair` organization listing and the named files on 2026-12-12. Descriptions follow those files' own status lines. No repository named ADL-BASILISK, Invariant Hunt, or a standalone Digital Coherence Hypothesis repository appeared in that listing of 91 repositories.

| Repository | Role, as stated by that repository |
|------------|------------------------------------|
| [ADL-Governance](https://github.com/beyond-repair/ADL-Governance) | Portfolio claim and lifecycle rules. Already the governing source for `CLAIM_STATUS.md`. |
| [ADL-SEEM](https://github.com/beyond-repair/ADL-SEEM) | SEEM v3.0 constitution and response contract. Source of the evidence hierarchy used here. |
| [SEEM-2.0-Self-Evolving-Emergent-Mind](https://github.com/beyond-repair/SEEM-2.0-Self-Evolving-Emergent-Mind) | Superseded historical line. Successor named there: [sovereign-clean-room](https://github.com/beyond-repair/sovereign-clean-room). |
| [m2-renormalization-law](https://github.com/beyond-repair/m2-renormalization-law) | Provisional ansatz \(W(n) = 0.08\,e^{0.23(n-3)}\). States that it does not derive \(W(3) = 0.08\) or \(\xi = 0.23\). |
| [ware-constant-phenomenology](https://github.com/beyond-repair/ware-constant-phenomenology) | Phenomenology ledger. Keeps \(W_\star = 1/(4\pi)\) distinct from the recursion. Experimental, thrust, and energy-extraction flags false. |
| [-ware-constant-derivation](https://github.com/beyond-repair/-ware-constant-derivation) | Constant-\(W\) action checks. States that \(0.08\), \(0.23\), and \(W(n)\) are not derived. |
| [coherence-drive](https://github.com/beyond-repair/coherence-drive) | Research index for the Coherence Drive line. Not a propulsion engine. Thrust flags false. |
| [momentum-closure](https://github.com/beyond-repair/momentum-closure) | Surface-flux discipline for residual force. No released physical thrust claim. |
| [stress-tensor-modification](https://github.com/beyond-repair/stress-tensor-modification) | Surface evaluators on 0.45 geometry. Not a thrust certification. |
| [informational-flux-identity](https://github.com/beyond-repair/informational-flux-identity) | Closed-surface identity. Selects no \(W\). Predicts no thrust. |
| [finite-gasket-spectral-derivatives](https://github.com/beyond-repair/finite-gasket-spectral-derivatives) | \(W\)-derivatives of a finite-gasket kernel. Does not select \(W\) and does not predict a force. |
| [sierpinski-geometry-045](https://github.com/beyond-repair/sierpinski-geometry-045) | Geometry generator. \(\alpha = 0.45\) is a design scale, not a force and not \(\xi\). |
| [-text-informational-fork-protocol-](https://github.com/beyond-repair/-text-informational-fork-protocol-) | Informational fork protocol. Digital Coherence Hypothesis notes live in `IFP_DOC_DCH.md` in that repository. Header status: not a measured Ware constant. |

## Methodology

`docs/methodology.md`.

## License

MIT. See `LICENSE`.

---
Atomic Dream Labs — William (Brian) Ware
