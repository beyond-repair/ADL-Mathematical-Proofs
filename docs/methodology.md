# Methodology and verification protocol

This document is the verification protocol for ADL-Mathematical-Proofs. It extends the short M1 methodology page. It does not replace `docs/M1-source-reconciliation.md`.

## ADL-SEEM v3.0 alignment

The evidence order and the confidence labels below are the ones published in [ADL-SEEM v3.0 Response Contract](https://github.com/beyond-repair/ADL-SEEM/blob/main/docs/RESPONSE_CONTRACT.md), read 2026-12-12. Layer 0 of that contract (truth over agreement, evidence over intuition, verification over plausibility, explicit over implicit, determinism over estimation, specification over implementation, state preservation over convenience) is adopted as working method.

ADL-SEEM v3.0 does not define the A1–A4 assumption classes. Those classes are local to this repository. Their definitions are in `assumptions/ware-constant-registry.md` and are followed exactly: A1 User, A2 Empirical, A3 Literature, A4 Model.

## Evidence hierarchy

Higher evidence outranks lower evidence. A lower rung cannot promote a claim that a higher rung has not established.

1. Formal mathematics.
2. Deterministic computation.
3. Direct experimental data.
4. User-provided artifacts.
5. Peer-reviewed literature.
6. High-quality web sources.
7. Model priors (lowest).

Consequences used in this repository:

- A SymPy check (rung 2) can confirm that a formal identity (rung 1) was transcribed correctly. It cannot turn a definition into a physical law.
- A portfolio README or script (rung 4, unless it is itself a proof) can be quoted as that repository's status. Quoting it does not import its hypotheses as theorems.
- A numerical match to \(0.08\) is not on rung 1 or rung 2 unless it is an identity of a stated definition. Otherwise it is at best an artifact or a prior.
- Web pages and model familiarity do not close an open question.

## Status legend

Used in registries, proofs, and the research log.

| Status | Meaning |
|--------|---------|
| Locked (convention) | A stipulated reference. Not a physical result. Changing it requires a versioned compatibility note. |
| Identity | A mathematical consequence of a stated definition or of stated hypotheses. |
| Hypothesis / provisional ansatz | A model form under study. Not verified. |
| Theoretical model | Equations written down. Dimensions, boundary conditions, or conservation still open. |
| Pending validation | An empirical or artifactual claim whose source has not been extracted and checked. |
| Not derived | A derivation was sought, including in a cited sibling repository, and was not obtained. The citation is not itself a derivation. |
| Rejected | Failed a stated test, or excluded by a recorded contradiction. The test or contradiction must be named. |
| Unsupported | A physical claim this repository does not make. Absence of a proof is not a disproof of every imaginable variant. |
| Unproved placeholder | A Lean `sorry` or an outline with no completed argument. Not citable as a proof. |

## What counts as a proof

A proof in this repository is a finite argument from explicit premises to a conclusion, with every symbol defined in the canonical registry.

Required:

- Premises labeled by assumption id (A1–A4) or by a prior identity.
- Domain and units stated before the first inference that needs them.
- Each step reversible or justified by a named standard fact (algebra of exp and log, chain rule, irrationality of \(\pi\), and similar).
- A conclusion no stronger than the premises. An identity of an ansatz does not mention a laboratory, a device, or a fundamental constant.

Sufficient machine support for an algebraic identity is a deterministic symbolic check that fails closed when the residual is not identically zero. The human-readable proof still has to be written. The check does not replace it, and the prose does not replace the check when a check is cheap.

## What does not count as a proof

- Numerical agreement with \(0.08\), with \(1/(4\pi)\), or with any other familiar decimal.
- A limit, a derivative, or a normalization identity presented as if it selected the parameters.
- A plot, a fit, or a notebook printout whose hypothesis was the thing being "confirmed."
- Reusing a symbol for a second quantity (symbol drift), or moving an assumption into the conclusion without a new premise (assumption laundering).
- A `sorry` in Lean, a commented theorem, or an outline section titled "proof."
- A passing test that only checks file existence.
- Momentum bookkeeping that has not closed, offered as a propulsion result. No reactionless-drive claim and no momentum-nonconservation claim is admissible. A propulsion statement requires a prior demonstration that the net force, if any, equals a non-canceling surface flux of a defined stress, with the complementary flux accounted for. That demonstration is not implied by writing \(W(n)\) next to a tensor.

## Falsification criteria

Separate the claim being tested.

**Algebraic claim.** Falsified when a stated identity fails by symbolic residual, by a counterexample in the declared domain, or by a dimensional contradiction (for example a dimensionful exponent). The cycle-1 test is this kind of check. Failure faults the transcription or the claim, and it does not by itself say anything about nature.

**Ansatz-as-description.** Not yet falsifiable in this repository. A future test must name an observable, a dataset or a pre-registered computation that does not insert \(0.08\) or \(0.23\) as the target, a disagreement threshold, and the alternative outcomes. Until that protocol exists, the ansatz stays A4.

**Convention.** \(W = 0.08\) is not a falsifiable physical claim. It is retired or replaced only by an explicit scope decision.

The following do not falsify and do not confirm the ansatz:

- \(W(3) = 0.08\), which restates the pin;
- log-linearity of a function that was defined to be log-linear;
- decimal closeness of \(0.08\) and \(1/(4\pi)\), already separated by an identity.

## Symbolic verification standards

- Encode written decimals as exact rationals when they terminate. Say that this is an encoding.
- Prefer identical-zero residuals (`simplify(expr) == 0`) over absolute tolerances.
- Where a comparison of transcendentals is required, use an exact argument (irrationality, a closed form) or a rational bound (Taylor remainder), not `evalf`.
- Print a verdict for each dimensional reading, including the inconsistent ones. Do not drop a flagged inconsistency to keep the report short.
- Parameter sensitivity is a partial derivative of the definition. A table of floats is an illustration and must be labeled as such. Cycle 1 does not use a float table as evidence.
- Limits must state the sign hypotheses they use.
- Deprecated or colliding symbols stay in the check so a silent substitution fails the test.

## Confidence labels

From the ADL-SEEM v3.0 contract: Deterministic, Empirical, Strong, Moderate, Weak, Hypothesis, Unknown.

Use Deterministic only for a completed formal argument or a fail-closed symbolic check of that argument. Use Hypothesis for an ansatz. Do not use Empirical, Strong, or Moderate for \(W = 0.08\) or for \(\xi = 0.23\); no evidence of that rank is in this repository. A locked convention is recorded as a convention, not as a high-confidence physical finding.

## Registry rules

- One active definition per symbol. A new symbol is added to `assumptions/canonical-symbol-registry.md` before it appears in a derivation.
- Redefinition requires a version increment, a deprecation note, and a compatibility statement.
- Assumptions are registered before they are used as premises.
- Locked invariants are listed in the research log of the cycle that locked them, with the evidence that justified the lock. Conventions are locked as conventions.

## Cycle record

Each cycle appends to `docs/research-log.md`: accepted facts, rejected hypotheses, open questions, locked invariants, verification evidence, confidence, and the next milestone. The log does not upgrade a hypothesis by repeating it.
