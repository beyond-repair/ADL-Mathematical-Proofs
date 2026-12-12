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
