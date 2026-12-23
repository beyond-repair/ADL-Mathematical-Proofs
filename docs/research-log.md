# Research log

## Cycle 1 — 2026-12-12

**Project**: ADL-Mathematical-Proofs
**Objective**: Write the identities of the provisional recursion \(W(n) = 0.08\,e^{0.23(n-3)}\), check them symbolically, and keep the physical reading at hypothesis.
**Scope note**: \(W = 0.08\) is a research convention. This cycle does not call it a proved physical constant.

### Accepted facts

- Symbol-registry version 1.1. \(W\) is unchanged: baseline pin \(0.08\), dimensionless, locked as a convention. Task name \(W_0\) and m2-renormalization-law identifier `W0` are aliases of \(W\), not new quantities. New symbols: \(n_0 = 3\), \(\xi = 0.23\), and external \(W_\star = 1/(4\pi)\). \(\alpha\) is reserved so it is not used for \(\xi\).
- From the definition \(W(n) = W\exp(\xi(n-n_0))\) with those pins encoded as \(W = 2/25\) and \(\xi = 23/100\):
  - \(W(n_0) = W\). This is normalization.
  - \(W(n+1)/W(n) = \exp(\xi)\), independent of \(n\).
  - \(dW/dn = \xi W(n)\) and \(d^{2}W/dn^{2} = \xi^{2} W(n)\).
  - \(\ln W(n) = \ln W + \xi(n-n_0)\), hence the log is affine and its second derivative is \(0\).
  - If \(W > 0\) and \(\xi > 0\), then \(W(n) > 0\) and \(n \mapsto W(n)\) is strictly increasing. Both written pins meet the sign hypotheses.
  - \(\partial W/\partial \xi = (n-n_0)W(n)\), so the partial vanishes at \(n = n_0\). The pin does not constrain \(\xi\).
  - Limits: \(n \to +\infty\) sends \(W\) to \(+\infty\); \(n \to -\infty\) sends \(W\) to \(0\); \(\xi \to 0\) sends \(W(n)\) to \(W\); \(W \to 0\) sends \(W(n)\) to \(0\). Sign hypotheses as in the derivation.
- \(W - W_\star = (8\pi - 25)/(100\pi) \neq 0\), because equality would make \(\pi = 25/8\) rational.
- The deprecated indexing \(W\exp(\xi(n-1))\) equals \(\exp(2\xi)\,W(n) = \exp(23/50)\,W(n)\), which is not \(W(n)\).
- Dimensional reading adopted for the written ansatz: \(n\), \(n_0\), \(\xi\), \(W\), and \(W(n)\) are dimensionless. A dimensionful \(n\) with the pure number \(\xi = 0.23\) makes the exponent dimensionful.
- Quoted, not adopted as a theorem: m2-renormalization-law's `GHOST_BOUND = 0.125 = 1/8`. Inside the ansatz, \(W(n) < 1/8\) if and only if \(n\) is below \(3 + (100/23)\ln(25/16)\). Four-term rational bounds give \(W(4) < 1/8 < W(5)\).
- Sibling status, read 2026-12-12 and stored as artifact-level citations rather than as theorems of this repository:
  - m2-renormalization-law states the canonical form and states that it does not derive \(W(3) = 0.08\) or \(\xi = 0.23\).
  - ware-constant-phenomenology and `-ware-constant-derivation` state that \(0.08\), \(0.23\), and \(W(n)\) are not derived, and that experimental, thrust, and energy-extraction flags are false.
  - ADL-SEEM v3.0 response contract is the source of the evidence hierarchy. It does not define A1–A4. Local class definitions are in `assumptions/ware-constant-registry.md`.

### Rejected hypotheses

- "\(W(3) = 0.08\) validates the Ware value." Rejected as a category error. Proposition 1 shows the equality is the normalization \(\exp(0) = 1\).
- "\(W = W_\star\)." Rejected by the closed form \((8\pi - 25)/(100\pi)\) together with irrationality of \(\pi\).
- "The \((n-1)\) indexing is the same function as the canonical ansatz." Rejected by the constant factor \(\exp(23/50) \neq 1\).
- "\(n\) may carry a physical dimension while \(\xi\) stays the written pure number \(0.23\)." Rejected. The exponent would be dimensionful.
- No propulsion hypothesis was opened, so none was rejected by experiment. Reactionless propulsion and momentum non-conservation are outside the claim set. Momentum closure remains an unmet prerequisite, not a result.

The model-internal ghost bound was not rejected and not promoted. Arithmetic on the quoted number \(1/8\) is not a no-ghost theorem.

A2-WC-01 (appearance in prior sweeps) was not confirmed and not refuted. The artifacts were not extracted.

### Open questions

- Is there a derivation of \(\xi = 0.23\) that does not insert \(0.23\) as an input? None is in this repository.
- Is there a derivation of the pin \(0.08\) that is not the normalization identity and not the circular pinch recovery already flagged by `-ware-constant-derivation`? None is in this repository.
- What observable, dataset, and disagreement threshold would make A4-WC-02 falsifiable? Unspecified.
- Units and conservation laws for \(\chi_{\rm vac}\), \(\Psi_{\rm info}\), and \(T_{\rm eff}\). Still TBD. The Coherence Drive coupling is not dimensionally closed.
- Does any later identity connect this ansatz to the constant-\(W\) action without putting the pins in by hand? Not investigated in cycle 1. Sibling inventories leave local dynamical \(W(x)\) open.
- Literature survey A3-WC-01 remains incomplete. Portfolio notes were not treated as that survey.
- Lean placeholders were not compiled. `machineChecked` is `false`.

### Locked invariants

- \(W = 0.08\) remains locked as a research convention only. Not a physical constant.
- No symbol drift. Registry version 1.1 is the active list.
- No assumption laundering. Identities are labeled as identities of A4-WC-02.
- No proof by numerical agreement.
- New recursion work uses \(n_0 = 3\) (A1-WC-02). The \((n-1)\) form is out of scope.
- \(W\) and \(W_\star\) are not interchangeable.
- The written ansatz is used only in the dimensionless reading.
- No propulsion claim, and no momentum-nonconservation claim, unless a later cycle first records a momentum-closure proof. Cycle 1 does not contain one.

### Verification evidence

Formal arguments: `proofs/ware-constant-recursion-derivation.md`.

Deterministic check, local, Python 3.12.3, sympy 1.14.0, pytest 9.2.0.

Command:

```text
python3 -m pytest -q tests/test_ware_constant_symbolic.py
```

Output:

```text
............                                                             [100%]
12 passed in 0.59s
```

Exit code 0.

Script transcript from the same cycle (`python3 notebooks/ware-constant-symbolic.py`):

```text
Ware recursion symbolic checks
status: identities of the ansatz only; W = 0.08 is a research convention
W_pin = 2/25
xi = 23/100
n_0 = 3
normalization residual W(n_0) - W_pin = 0
W(n+1)/W(n) = exp(23/100)
dW/dn - xi*W residual = 0
log-linearity residual = 0
monotonicity hypotheses: W>0 and xi>0
dW/dW_pin = exp(xi*(n - n_0))
dW/dxi = W_pin*(n - n_0)*exp(xi*(n - n_0))
dW/dn_0 = -W_pin*xi*exp(xi*(n - n_0))
dW/dxi at n = n_0 = 0
limit n -> +oo = oo
limit n -> -oo = 0
limit xi -> 0 = 2/25
limit W_pin -> 0 = 0
deprecated/canonical = exp(23/50)
W_pin - W_star = (-25 + 8*pi)/(100*pi)
quoted 1/8 crossing n = -400*log(2)/23 + 3 + 200*log(5)/23
quoted bound is model-internal; not a no-ghost theorem
dimension registry_reading: CONSISTENT
dimension dimensionful_index_pure_xi: INCONSISTENT
dimension dimensionful_index_with_inverse_unit: NOT_THE_WRITTEN_ANSATZ
dimension W_versus_W_star: SAME_DIMENSION_NOT_SAME_QUANTITY
all checks passed
```

The four-term exponential bounds printed in the derivation were computed with `exp_series_bounds` at `n_terms = 4` during this cycle. They are rationals, not rounded decimals.

Lean file `formalizations/WareConstantRecursion.lean`: every theorem is `sorry`, `machineChecked = false`, toolchain not run. Unproved.

### Confidence

| Item | Classification |
|------|----------------|
| Propositions 1–9 of the derivation, and the dimensionless-exponent requirement | Deterministic |
| Four-term comparison of \(W(4)\) and \(W(5)\) with the quoted number \(1/8\) | Deterministic as arithmetic; the bound \(1/8\) itself stays a quote |
| \(W = 0.08\) | Locked convention. Not an empirical confidence rating |
| \(\xi = 0.23\), \(n_0 = 3\) as a description of a phenomenon, and A4-WC-02 as a whole | Hypothesis |
| Coherence Drive coupling, Digital Coherence Hypothesis, informational fork, spectral invariants | Unknown as physics. Not advanced this cycle |
| Lean skeleton | Unproved placeholder |

Empirical, Strong, and Moderate are not used. Nothing in this cycle earned them.

### Next milestone

M3: machine-check the algebraic identities only. Replace the Lean placeholders with proofs of normalization, the step ratio, the logarithmic derivative, monotonicity under the sign hypotheses, and log-linearity. Do not add the pins as axioms of nature. Keep `machineChecked` false until the file compiles with no `sorry`.

Next proofs after that, in order:

1. A lemma that \(W \neq W_\star\), in the same formalization, from \(\pi \neq 25/8\).
2. A dimensional audit of \(\chi_{\rm vac}\), \(\Psi_{\rm info}\), and \(T_{\rm eff}\) before any coupling theorem. If units cannot be fixed, the coupling stays theoretical.
3. A momentum-closure lemma stated as a surface-flux identity with explicit hypotheses, and with no force conclusion. No propulsion statement until that lemma exists and its hypotheses are met.
4. A falsification protocol for A4-WC-02 that names an observable which does not take \(0.08\) or \(0.23\) as the target.

Not next: fitting \(0.08\), identifying \(W\) with \(W_\star\), or reading a notebook decimal as confirmation.

## Cycle 2 — 2026-12-13

**Project**: ADL-Mathematical-Proofs
**Objective**: Machine-check the algebraic identities of the provisional recursion, then audit units and state the next lemmas without raising the claim.
**Scope note**: \(W = 0.08\) is a research convention. This cycle does not call it a proved physical constant. `CLAIM_STATUS` stays RESEARCH, claim level ≤ 1.

**Prior attempt**: A cycle-2 dispatch on 2026-12-12 ended before any commit. Confirmed at the start of this cycle: branch `cursor/ware-constant-m2-cycle1-7d35` was still at `1e9c83c49002e193e396acb3031fff5fb5b5ff0a`, the working tree was clean, there was no stash, and PR #1's head SHA was that same commit. No partial cycle-2 text was on the branch. PR #1 had no conversation comments and no review comments. The only open issue was PR #1 itself.

### Accepted facts

- The identities of \(W(n) = w \exp(\xi(n-n_0))\) below are theorems of Mathlib's real exponential, for real parameters, in `formalizations/WareConstantRecursion.lean`. The written pins are definitions in that file: \(w = 2/25\), \(\xi = 23/100\), \(n_0 = 3\). They are not axioms. There is no `axiom` declaration and no `sorry` proof. The word `sorry` occurs once, in the comment on `machineChecked`.
- Normalization: \(\mathrm{ansatz}(w,\xi,n_0)(n_0) = w\). At the pins, \(W(3) = 2/25\), the exact encoding of the written normalization \(W(3) = 0.08\).
- Step ratio: if \(w \neq 0\), then \(W(n+1)/W(n) = \exp(\xi)\). The multiplicative form \(W(n+1) = \exp(\xi)\, W(n)\) does not need \(w \neq 0\).
- Derivative: \(dW/dn = \xi W(n)\) and \(d^{2}W/dn^{2} = \xi^{2} W(n)\), with no sign hypothesis.
- Logarithmic derivative: if \(w > 0\), then \(d/dn \,\ln W(n) = \xi\).
- Log-linearity: if \(w > 0\), then \(\ln W(n) = \ln w + \xi(n-n_0)\). The hypothesis keeps the identity off Mathlib's extension of `Real.log` through nonpositive values.
- Monotonicity: if \(w > 0\) and \(\xi > 0\), then \(n \mapsto W(n)\) is strictly increasing. Both written pins meet the hypotheses, so the pinned \(W\) is strictly increasing. If \(w > 0\) and \(\xi < 0\), the map is not strictly increasing.
- Deprecated indexing at the pins: \(W_{\mathrm{dep}}(n) = \exp(2\xi)\, W(n)\) and \(W_{\mathrm{dep}}(n) \neq W(n)\), using \(\exp(2\xi) \neq 1\).
- \(w_{\mathrm{pin}} - W_\star = (8\pi - 25)/(100\pi)\), and \(w_{\mathrm{pin}} \neq W_\star\), because equality would force \(\pi = 25/8\), contradicting `irrational_pi` in Mathlib v4.36.0.
- `#print axioms` on the exported theorems reports only `propext`, `Classical.choice`, and `Quot.sound`. `machineChecked` depends on no axioms. `sorryAx` does not appear. `machineChecked = true` reports that algebraic compile. It does not report a physical constant.
- Structural observable \(\rho(n) = y(n+2)y(n)/y(n+1)^2\). On the ansatz with symbolic scale and coefficient, \(\rho - 1 = 0\). On \(\exp(n^2)\), \(\rho = \exp(2)\). On a quadratic exponent that still carries both written pins, the residual is \(-1 + \exp(23/50)\), which is not the zero expression. Symbol-registry version 1.2 adds \(y\) and \(\rho\) only.
- The written coupling \(T_{\rm eff} = T_{\rm EM} + W(n)\,\chi_{\rm vac}(\nabla \Psi_{\rm info})\) is not dimensionally closed. \([W(n)] = 1\) reduces homogeneity to \([\chi_{\rm vac}(\nabla \Psi_{\rm info})] = [T_{\rm EM}]\), and the registry still has no units for \(\chi_{\rm vac}\) or \(\Psi_{\rm info}\). A spatial-gradient reading would leave the factorization of that product underdetermined. No factorization was adopted. The pins do not repair a missing dimension.
- The classical divergence theorem is recorded as a surface-flux identity under explicit \(C^1\) hypotheses, with the integral over the whole boundary. It is not applied to \(T_{\rm eff}\). It is not machine-checked. A vanishing divergence makes the full-boundary flux zero; dropping the complementary portion is not a net source.

### Rejected hypotheses

- "\(W(3) = 0.08\) validates the pin." Still rejected. The Lean theorem is the normalization \(W(3) = 2/25\).
- "Strict increase does not need a sign hypothesis on \(\xi\)." Rejected for \(w > 0\) and \(\xi < 0\) by `not_strictMono_of_neg_xi`.
- "Inserting \(2/25\) and \(23/100\) makes a quadratic exponent pass \(\rho = 1\)." Rejected. The residual \(-1 + \exp(23/50)\) is not zero.
- "The registry already closes the Coherence Drive coupling." Rejected by the dimensional audit. No unit was assigned in order to force a pass.
- No propulsion hypothesis was opened. The surface-flux lemma has no force conclusion, and its hypotheses are not met by \(T_{\rm eff}\).

### Open questions

- Is there a derivation of \(\xi = 0.23\), or of the pin \(0.08\), that does not insert the value? Still none in this repository.
- A2-WC-01 remains pending. The artifacts were not extracted, and they were not used as the \(\rho\) dataset.
- A3-WC-01 remains an incomplete literature survey.
- What measured sequence is \(y\)? Unanswered. Until \(y\) is identified, an uncertainty interval is pre-registered, and that interval is computed, the protocol is not executed and A4-WC-02 stays a hypothesis.
- Which factorization of \([\chi_{\rm vac}][\Psi_{\rm info}]\), if any, should be a new A4 premise? This cycle left the question open rather than pick one. No coupling theorem exists while it stays open.
- The quoted \(1/8\) bounds and the limits of Proposition 7 are still SymPy checks. They were not added to the Lean file.

### Locked invariants

- Every lock from cycle 1 stands. \(W = 0.08\) is a convention. Registry 1.1 meanings are unchanged. Version 1.2 adds \(y\) and \(\rho\) and nothing else.
- `machineChecked` is an algebraic flag. Setting it without a recorded compile that has no `sorry` proof would be a false report.
- \(\rho = 1\) is the structural target. It is not a target of \(0.08\) or \(0.23\).
- No unit assignment for \(\chi_{\rm vac}\) or \(\Psi_{\rm info}\) was adopted.
- The surface-flux lemma is not a propulsion result and is not applied to \(T_{\rm eff}\).
- Claim level stays ≤ 1.

### Verification evidence

Toolchain: elan 4.5.0, Lean 4.36.0 (`611c117bfaf7`, Release), Lake 5.0.0-src+611c117, Mathlib tag `v4.36.0` at commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

Command:

```text
lake build
```

The run that compiled the final source reported:

```text
✔ [5760/5762] Built WareConstantRecursion (2.0s)
Build completed successfully (5762 jobs).
```

A later `lake build` on the same source exited 0 and reported `Build completed successfully (5762 jobs).` Lake also prints a remote-URL notice for each dependency, rewriting an authenticated GitHub remote to the public URL. Those notices contain no theorem content. Exit code 0.

`#print axioms` (via `lake env lean` on a scratch file that imports the module):

```text
'ADL.WareRecursion.ansatz_normalization' depends on axioms: [propext, Classical.choice, Quot.sound]
'ADL.WareRecursion.ansatz_step_ratio' depends on axioms: [propext, Classical.choice, Quot.sound]
'ADL.WareRecursion.deriv_ansatz' depends on axioms: [propext, Classical.choice, Quot.sound]
'ADL.WareRecursion.second_deriv_ansatz' depends on axioms: [propext, Classical.choice, Quot.sound]
'ADL.WareRecursion.deriv_log_ansatz' depends on axioms: [propext, Classical.choice, Quot.sound]
'ADL.WareRecursion.ansatz_log_linear' depends on axioms: [propext, Classical.choice, Quot.sound]
'ADL.WareRecursion.strictMono_ansatz' depends on axioms: [propext, Classical.choice, Quot.sound]
'ADL.WareRecursion.not_strictMono_of_neg_xi' depends on axioms: [propext, Classical.choice, Quot.sound]
'ADL.WareRecursion.normalization_W_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'ADL.WareRecursion.log_deriv_W' depends on axioms: [propext, Classical.choice, Quot.sound]
'ADL.WareRecursion.strictMono_W' depends on axioms: [propext, Classical.choice, Quot.sound]
'ADL.WareRecursion.deprecated_ne' depends on axioms: [propext, Classical.choice, Quot.sound]
'ADL.WareRecursion.wPin_ne_wStar' depends on axioms: [propext, Classical.choice, Quot.sound]
'ADL.WareRecursion.machineChecked' does not depend on any axioms
```

No `sorry` proof remains. `sorry` count in proofs: 0.

SymPy, local, Python 3.12.3, sympy 1.14.0, pytest 9.2.0.

Command:

```text
python3 -m pytest -q tests/test_ware_constant_symbolic.py
```

Output:

```text
.............                                                            [100%]
13 passed in 0.76s
```

Exit code 0. Twelve of the tests are the cycle-1 suite. The thirteenth checks that \(\rho - 1 = 0\) on the ansatz, that \(\exp(n^2)\) gives \(\exp(2)\), and that the pin-carrying quadratic residual is not zero.

Script transcript (`python3 notebooks/ware-constant-symbolic.py`):

```text
Ware recursion symbolic checks
status: identities of the ansatz only; W = 0.08 is a research convention
W_pin = 2/25
xi = 23/100
n_0 = 3
normalization residual W(n_0) - W_pin = 0
W(n+1)/W(n) = exp(23/100)
dW/dn - xi*W residual = 0
log-linearity residual = 0
monotonicity hypotheses: W>0 and xi>0
dW/dW_pin = exp(xi*(n - n_0))
dW/dxi = W_pin*(n - n_0)*exp(xi*(n - n_0))
dW/dn_0 = -W_pin*xi*exp(xi*(n - n_0))
dW/dxi at n = n_0 = 0
limit n -> +oo = oo
limit n -> -oo = 0
limit xi -> 0 = 2/25
limit W_pin -> 0 = 0
deprecated/canonical = exp(23/50)
W_pin - W_star = (-25 + 8*pi)/(100*pi)
quoted 1/8 crossing n = -400*log(2)/23 + 3 + 200*log(5)/23
quoted bound is model-internal; not a no-ghost theorem
dimension registry_reading: CONSISTENT
dimension dimensionful_index_pure_xi: INCONSISTENT
dimension dimensionful_index_with_inverse_unit: NOT_THE_WRITTEN_ANSATZ
dimension W_versus_W_star: SAME_DIMENSION_NOT_SAME_QUANTITY
structural rho residual on ansatz = 0
structural rho on exp(n**2) = exp(2)
structural rho residual on pin-carrying quadratic = -1 + exp(23/50)
structural target is 1, not 0.08 or 0.23; no dataset
all checks passed
```

Exit code 0.

The surface-flux lemma was not compiled. The dimensional audit is a homogeneity argument, not a numeric check.

### Confidence

| Item | Classification |
|------|----------------|
| Lean theorems of normalization, step ratio, derivative, logarithmic derivative, log-linearity, monotonicity under the sign hypotheses, deprecated index, and \(W \neq W_\star\) | Deterministic |
| SymPy residuals, including \(\rho - 1\) on the ansatz and the two rejections | Deterministic |
| \(W = 0.08\), \(\xi = 0.23\), \(n_0 = 3\) as a description of a phenomenon | Hypothesis. Unchanged |
| \(\rho = 1\) as a prediction about an unidentified sequence \(y\) | Hypothesis, and untested. The algebraic residual is Deterministic and is not this row |
| Units of \(\chi_{\rm vac}\) and \(\Psi_{\rm info}\), and any coupling theorem | Unknown. The audit did not close them |
| Surface-flux identity as the classical divergence theorem under the stated hypotheses | Deterministic as standard analysis, not re-proved here. Its application to \(T_{\rm eff}\) is unsupported |
| Propulsion, thrust, momentum non-conservation | Unsupported. Not claimed |

Empirical, Strong, and Moderate are not used.

### Next milestone

The algebraic milestone M3 is compiled. The next work is blocked on premises this cycle refused to invent.

1. Do not assign \([\chi_{\rm vac}]\) or \([\Psi_{\rm info}]\) unless a later cycle registers that assignment as a new A4 premise and re-runs the homogeneity falsifier. Until then there is no coupling theorem.
2. Do not apply the surface-flux lemma to \(T_{\rm eff}\) until that unit premise exists and a \(C^1\) field on a named region is defined, with the full boundary kept. No propulsion statement before that application.
3. Execute the \(\rho\) protocol only after \(y\) is identified with a sequence that was not built from \(0.08\) or \(0.23\), and an uncertainty interval is pre-registered. The present algebraic check is not that execution.

Not next: fitting \(0.08\), identifying \(W\) with \(W_\star\), or reading `machineChecked` as empirical validation.

## Cycle 3 — 2026-12-20

**Project**: ADL-Mathematical-Proofs
**Objective**: Advance M4 by stating the momentum-closure requirement on the stipulated closed torus, without assigning coupling units and without a force claim.
**Scope note**: \(W = 0.08\) is a research convention. This cycle does not call it a proved physical constant. `CLAIM_STATUS` stays RESEARCH, claim level ≤ 1.

**Inspection at start**: `main` was at `df94d06412dfd629f78721ac3bbc289d2b77c3cf` (merge of PR #1). Open issues: none. Open pull requests: none. M1 is locked. M2 identities and M3 Lean checks are on `main`. The cycle-2 log left M4 blocked on units and M5 blocked on a dataset.

### Accepted facts

- Symbol-registry version 1.3. Every 1.2 row is unchanged. New symbols: \(\mathbb{T}^3\), periods \(L_1, L_2, L_3 > 0\), chart coordinates \(x_1, x_2, x_3\), and the flux field \(\mathbf{v}\). The sequence \(y\) is not a coordinate. \(\mathbf{v}\) is not a row of \(T_{\rm eff}\).
- A1-SP-01: momentum bookkeeping models physical space as a closed, finite, flat 3-torus. Class A1, scope only. No numerical period is adopted.
- On that chart, a \(C^1\) field whose components agree on opposite faces has \(\int_Q (\nabla\cdot\mathbf{v})\,dV = 0\), because the outward face fluxes cancel in pairs. The witness \(\mathbf{v} = (\sin(2\pi x_1/L_1), \sin(2\pi x_2/L_2), \sin(2\pi x_3/L_3))\) has volume integral \(0\) and face-flux sum \(0\).
- The nonperiodic field \((x_1, 0, 0)\) has face gap \(L_1\) and face-flux sum \(L_1 L_2 L_3 \neq 0\). Periodicity is required for the cancellation.
- On the same periodic witness, the quarter slab \([0, L_1/4]\times[0,L_2]\times[0,L_3]\) has outward flux \(L_2 L_3\), and the complementary slab has outward flux \(-L_2 L_3\). The sum is \(0\). Dropping the complement leaves a nonzero incomplete integral.
- The divergence-free witness \((\sin(2\pi x_2/L_2), 0, 0)\) has closed face-flux sum \(0\). The half-period face integral is \(L_2 L_3/\pi \neq 0\). A partial face integral is not a closed-surface flux.
- Limits: \(L_2 \to 0\) or \(L_3 \to 0\) sends the quarter-slab flux to \(0\). Those limits leave the positive-period chart. The residuals do not contain \(0.08\) or \(0.23\).
- Re-read on 2026-12-20: coherence-drive `docs/MATH_THEORY_CLOSURE.md` writes \(T_{\rm eff}^{ij} = T_{\rm EM}^{ij} + W(n)\,\chi_{\rm vac}\,(\nabla\Psi_{\rm info})^{ij}\) and states that numerical values of \(\chi_{\rm vac}\) and \(\mathcal{G}\) are not established. C5 and C6 are listed there as proposed, not derived. This repository does not adopt them and does not rewrite the M1 display.
- momentum-closure `COMPATIBLE_CLOSURE.md` cites coherence-drive `PHYSICS_COMPATIBLE_CLOSURE.md`. That path was absent from the coherence-drive `docs/` listing on 2026-12-20.
- The unchanged Lean module still compiles. `sorry` occurs only in the comment on `machineChecked`. This cycle did not add a Lean theorem for the torus chart.

### Rejected hypotheses

- "A closed torus, by the global identity alone, forces every local slab flux to vanish." Rejected by the quarter-slab flux \(L_2 L_3 \neq 0\).
- "A nonzero flux through part of a face is a closed-surface source." Rejected by the divergence-free witness: half-period integral \(L_2 L_3/\pi\), closed sum \(0\).
- "The rectangle identity applies to the torus chart without periodicity." Rejected by \((x_1, 0, 0)\), whose face-flux sum is \(L_1 L_2 L_3\).
- "The sibling freeze already assigns units to \(\chi_{\rm vac}\) and \(\Psi_{\rm info}\)." Rejected by the 2026-12-20 re-read. No unit was assigned in order to force a pass.
- "C5 or C6 closes the coupling." Rejected as a status error. Both are recorded by the sibling file as proposed, not derived, and they are not unit assignments.
- No propulsion hypothesis was opened. The torus identities are not applied to \(T_{\rm eff}\).

### Open questions

- Units of \(\chi_{\rm vac}\) and \(\Psi_{\rm info}\). Still TBD. The indexed sibling display does not fix them.
- Which written form is the coupling under study: the M1 display without indices, or the sibling display with \((\nabla\Psi_{\rm info})^{ij}\)? Recorded as a discrepancy. Not resolved by rewriting either equation.
- A derivation of \(\xi = 0.23\), or of the pin \(0.08\), that does not insert the value. Still none in this repository.
- A2-WC-01 remains pending. A3-WC-01 remains incomplete.
- The \(\rho\) protocol still has no identified sequence \(y\) and no pre-registered uncertainty interval.
- Numerical periods of the model torus. None adopted. A later cycle that needs a number must register it as a new premise.

### Locked invariants

- Every lock from cycles 1 and 2 stands. \(W = 0.08\) is a convention. \(W(3) = 0.08\) is normalization.
- A1-SP-01 is a scope stipulation. It is not an empirical finding.
- No unit assignment for \(\chi_{\rm vac}\) or \(\Psi_{\rm info}\).
- \(\mathbf{v}\) is not identified with \(T_{\rm eff}\).
- A local slab flux is paired with the complementary flux. An incomplete surface integral is not a net source.
- No propulsion claim, and no momentum-nonconservation claim.
- Claim level stays ≤ 1.

### Verification evidence

SymPy, local, Python 3.12.3, sympy 1.14.0, pytest 9.2.0.

Command:

```text
python3 -m pytest -q tests/test_ware_constant_symbolic.py tests/test_torus_flux_closure.py
```

Output:

```text
....................                                                     [100%]
20 passed in 5.01s
```

Exit code 0. Thirteen tests are the cycle-1 and cycle-2 suite. Seven tests are the torus chart checks.

Script transcript (`python3 notebooks/ware-constant-symbolic.py`), exit code 0:

```text
Ware recursion symbolic checks
status: identities of the ansatz only; W = 0.08 is a research convention
W_pin = 2/25
xi = 23/100
n_0 = 3
normalization residual W(n_0) - W_pin = 0
W(n+1)/W(n) = exp(23/100)
dW/dn - xi*W residual = 0
log-linearity residual = 0
monotonicity hypotheses: W>0 and xi>0
dW/dW_pin = exp(xi*(n - n_0))
dW/dxi = W_pin*(n - n_0)*exp(xi*(n - n_0))
dW/dn_0 = -W_pin*xi*exp(xi*(n - n_0))
dW/dxi at n = n_0 = 0
limit n -> +oo = oo
limit n -> -oo = 0
limit xi -> 0 = 2/25
limit W_pin -> 0 = 0
deprecated/canonical = exp(23/50)
W_pin - W_star = (-25 + 8*pi)/(100*pi)
quoted 1/8 crossing n = -400*log(2)/23 + 3 + 200*log(5)/23
quoted bound is model-internal; not a no-ghost theorem
dimension registry_reading: CONSISTENT
dimension dimensionful_index_pure_xi: INCONSISTENT
dimension dimensionful_index_with_inverse_unit: NOT_THE_WRITTEN_ANSATZ
dimension W_versus_W_star: SAME_DIMENSION_NOT_SAME_QUANTITY
structural rho residual on ansatz = 0
structural rho on exp(n**2) = exp(2)
structural rho residual on pin-carrying quadratic = -1 + exp(23/50)
structural target is 1, not 0.08 or 0.23; no dataset
all checks passed
```

Script transcript (`python3 notebooks/torus-flux-closure.py`), exit code 0:

```text
Torus flux-closure checks
status: chart identities only; not a force result; W = 0.08 is a research convention
periodic volume integral of divergence = 0
periodic outward face-flux sum = 0
periodic opposite-face mismatch = 0
nonperiodic volume integral of divergence = L1*L2*L3
nonperiodic outward face-flux sum = L1*L2*L3
nonperiodic face gap at x1 = L1 versus x1 = 0 = L1
quarter-slab outward flux = L2*L3
complement outward flux = -L2*L3
local plus complement = 0
global divergence integral on the same field = 0
divergence-free witness divergence = 0
divergence-free full-period face flux = 0
divergence-free half-period face flux = L2*L3/pi
divergence-free closed face-flux sum = 0
limit L2 -> 0 of quarter-slab flux = 0
limit L3 -> 0 of quarter-slab flux = 0
limit L1 -> 0 of nonperiodic face gap = 0
Ware pins are not inputs to these residuals
coupling units remain TBD; T_eff is not the flux field of this check
all checks passed
```

Lean, unchanged source. Toolchain installed for this cycle: Lean 4.36.0 (`611c117bfaf7`, Release), Lake 5.0.0-src+611c117, Mathlib revision `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

Command:

```text
lake build
```

Output excerpt:

```text
✔ [5768/5770] Built WareConstantRecursion (1.4s)
Build completed successfully (5770 jobs).
```

Exit code 0. The torus identities were not added to the Lean file. This compile rechecks the cycle-2 algebra only.

### Confidence

| Item | Classification |
|------|----------------|
| Torus chart residuals: periodic cancellation, nonperiodic counterexample, complementary slab fluxes, partial-face counterexample, period limits | Deterministic |
| Cycle-2 Lean compile of the recursion identities, repeated on the unchanged source | Deterministic |
| \(W = 0.08\), \(\xi = 0.23\), \(n_0 = 3\) as a description of a phenomenon | Hypothesis. Unchanged |
| A1-SP-01 as a model of physical space | Locked scope stipulation. Not an empirical confidence rating |
| Units of \(\chi_{\rm vac}\) and \(\Psi_{\rm info}\), and any coupling theorem | Unknown |
| Application of the torus requirement to \(T_{\rm eff}\) | Unsupported. The field hypotheses are not met |
| Propulsion, thrust, momentum non-conservation | Unsupported. Not claimed |

Empirical, Strong, and Moderate are not used.

### Next milestone

M4 remains open. The conservation requirement is stated on the stipulated torus. The coupling is still not a dimensionally closed equation, so the requirement is not applied to \(T_{\rm eff}\).

1. Do not assign \([\chi_{\rm vac}]\) or \([\Psi_{\rm info}]\) unless a later cycle registers that assignment as a new A4 premise and re-runs the homogeneity falsifier.
2. Do not identify \(\mathbf{v}\) with a row of \(T_{\rm eff}\) before that assignment, and do not drop the complementary slab.
3. M5 stays blocked until \(y\) is identified with a sequence that was not built from \(0.08\) or \(0.23\), and an uncertainty interval is pre-registered.

Not next: fitting \(0.08\), identifying \(W\) with \(W_\star\), choosing a numerical torus period, or reading a slab flux as a force.

## Cycle 4 — 2026-12-21

**Project**: ADL-Mathematical-Proofs
**Objective**: Advance M4 by auditing the written coupling for tensor rank and for the factoring of \(\chi_{\rm vac}\), without assigning units and without a force claim.
**Scope note**: \(W = 0.08\) is a research convention. This cycle does not call it a proved physical constant. `CLAIM_STATUS` stays RESEARCH, claim level ≤ 1.

**Inspection at start**: Continued on `cursor/m4-torus-momentum-closure-6494` at `bcd7b78ae63a6fd1156ab24f3d1b8fbff4f6447d`. PR #2 was open, mergeable, and had no review comments. `main` was still `df94d06412dfd629f78721ac3bbc289d2b77c3cf`. The only open issue was PR #2. Sibling coherence-drive HEAD was still `a2c7df54540ad17553ddca42318a7ce150ce012a`.

### Accepted facts

- Symbol-registry version 1.4. Every 1.3 row is unchanged. The sibling notation \((\nabla\Psi_{\rm info})^{ij}\) is quoted as a rank-2 symbol whose construction is undefined. It is not a redefinition of the scalar gradient.
- The M1 display and the sibling indexed display remain different written forms. Neither was rewritten.
- If \(\Psi_{\rm info}\) is a scalar and \(\nabla\) is the spatial gradient, \(\nabla\Psi_{\rm info}\) has shape \((3,)\) and a stress has shape \((3, 3)\). SymPy refuses to add a length-3 vector to a \(3\times 3\) matrix. That reading cannot enter the sum with \(T_{\rm EM}\).
- The sibling section writes both \((\nabla\Psi_{\rm info})^{ij}\) and \(|\nabla\Psi_{\rm info}|\). The freeze does not write the map from \(\Psi_{\rm info}\) to the indexed object.
- At fixed \(n\), \(W(n)\) is independent of the chart coordinates, so it factors out of a face integral. On the unit-density face \(x_1 = L_1/4\), the residual is \(0\).
- The sibling factoring \(\Delta F(n) = W(n)\,\chi_{\rm vac}\,\mathcal{G}\) needs \(\chi_{\rm vac}\) fixed. The same section states the scaling ratio under "fixed geometry, fixed \(\chi_{\rm vac}\)".
- Witness: coefficient \(1 + x_2/L_2\) on that face has integral \(3 L_2 L_3/2\). Pulling out the value at \(x_2 = 0\) gives \(L_2 L_3\). The residual is \(L_2 L_3/2 \neq 0\). After multiplication by \(2/25\), the residual is \(L_2 L_3/25 \neq 0\).
- Limit \(L_2 \to 0\) sends that residual to \(0\) by collapsing the face.
- C5 and C6 remain quoted proposals. They were not adopted. Units of \(\chi_{\rm vac}\) and \(\Psi_{\rm info}\) remain TBD.
- The unchanged Lean module still compiles. This cycle did not add a Lean theorem.

### Rejected hypotheses

- "A scalar spatial gradient can be added to \(T_{\rm EM}\)." Rejected by the shape mismatch and by the refused matrix sum.
- "The sibling indexed notation defines how \(\Psi_{\rm info}\) produces a rank-2 object." Rejected by the absence of that construction in the freeze, and by the co-presence of the magnitude \(|\nabla\Psi_{\rm info}|\).
- "\(\chi_{\rm vac}\) factors out of the surface integral without a constancy premise." Rejected by the residual \(L_2 L_3/2\).
- "Multiplying by the Ware pin repairs that factoring step." Rejected by the residual \(L_2 L_3/25\).
- "The sibling freeze acquired a unit assignment since cycle 3." Rejected by the unchanged HEAD `a2c7df5` and the re-read of §3.
- No propulsion hypothesis was opened. No rank-2 construction was adopted.

### Open questions

- Which rank-2 construction, if any, should be registered as a new premise? None was chosen.
- Units of \(\chi_{\rm vac}\) and \(\Psi_{\rm info}\). Still TBD.
- Whether \(\chi_{\rm vac}\) is constant on the audit surface. Not assumed.
- A derivation of \(\xi = 0.23\), or of the pin \(0.08\), that does not insert the value. Still none in this repository.
- A2-WC-01 remains pending. A3-WC-01 remains incomplete.
- The \(\rho\) protocol still has no identified sequence \(y\) and no pre-registered uncertainty interval.
- Numerical periods of the model torus. None adopted.

### Locked invariants

- Every lock from cycles 1–3 stands. \(W = 0.08\) is a convention. \(W(3) = 0.08\) is normalization.
- No unit assignment for \(\chi_{\rm vac}\) or \(\Psi_{\rm info}\).
- No adopted construction of \((\nabla\Psi_{\rm info})^{ij}\).
- \(\chi_{\rm vac}\) is not pulled out of a surface integral without a constancy premise.
- \(\mathbf{v}\) is not identified with \(T_{\rm eff}\).
- No propulsion claim, and no momentum-nonconservation claim.
- Claim level stays ≤ 1.

### Verification evidence

SymPy, local, Python 3.12.3, sympy 1.14.0, pytest 9.2.0.

Command:

```text
python3 -m pytest -q tests/test_ware_constant_symbolic.py tests/test_torus_flux_closure.py tests/test_coupling_rank_audit.py
```

Output:

```text
.........................                                                [100%]
25 passed in 5.30s
```

Exit code 0. Twenty tests are the cycle-1 through cycle-3 suite. Five tests are the rank and factoring checks.

Script transcript (`python3 notebooks/coupling-rank-audit.py`), exit code 0:

```text
Coupling rank and factoring audit
status: written-form checks only; units stay TBD; not a force result
scalar-gradient shape = (3,)
stress shape = (3, 3)
vector plus stress refused = True
constant W factoring residual = 0
varying chi face integral = 3*L2*L3/2
chi pulled out at x2 = 0 = L2*L3
factoring residual = L2*L3/2
pin-weighted factoring residual = L2*L3/25
limit L2 -> 0 of factoring residual = 0
C5 and C6 are not adopted; chi_vac and Psi_info units stay TBD
all checks passed
```

`python3 notebooks/ware-constant-symbolic.py` and `python3 notebooks/torus-flux-closure.py` both exited 0 and printed `all checks passed`. The Ware transcript matched the cycle-3 record, including `W_pin - W_star = (-25 + 8*pi)/(100*pi)`. The torus transcript matched the cycle-3 record, including quarter-slab flux `L2*L3` and complement `-L2*L3`.

Lean, unchanged source. Command: `lake build`. Output line:

```text
Build completed successfully (5762 jobs).
```

Exit code 0. Lake also printed remote-URL notices for dependencies. Those notices contain no theorem content. The job count on this rebuild is the count printed by this run.

### Confidence

| Item | Classification |
|------|----------------|
| Shape refusal, constant-weight factoring residual, varying-coefficient residual, pin-weighted residual, collapsed-face limit | Deterministic |
| Repeated Ware and torus notebook checks, and the Lean rebuild of the unchanged module | Deterministic |
| \(W = 0.08\), \(\xi = 0.23\), \(n_0 = 3\) as a description of a phenomenon | Hypothesis. Unchanged |
| A1-SP-01 | Locked scope stipulation. Not an empirical confidence rating |
| Rank-2 construction, units of \(\chi_{\rm vac}\) and \(\Psi_{\rm info}\), and any coupling theorem | Unknown |
| Application of the torus requirement to \(T_{\rm eff}\) | Unsupported |
| Propulsion, thrust, momentum non-conservation | Unsupported. Not claimed |

Empirical, Strong, and Moderate are not used.

### Next milestone

M4 remains open. Rank and factoring obstructions are now recorded beside the unit obstruction. The coupling is still not a tensor equation of this repository.

1. Do not adopt a rank-2 construction unless a later cycle registers it as a new premise.
2. Do not assign units unless that assignment is a new A4 premise and survives the homogeneity falsifier.
3. Do not pull \(\chi_{\rm vac}\) out of a surface integral without a constancy premise.
4. M5 stays blocked until \(y\) is identified with a sequence that was not built from \(0.08\) or \(0.23\), and an uncertainty interval is pre-registered.

Not next: fitting \(0.08\), choosing a Hessian or an outer product by convenience, or reading a face integral as a force.
