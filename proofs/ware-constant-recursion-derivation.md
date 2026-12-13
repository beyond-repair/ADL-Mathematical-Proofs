# Ware recursion — identities of the ansatz, and what is not proved

**Status**: Mathematical identities of a provisional definition. The definition itself is a hypothesis.
**Cycle**: 1 (2026-12-12)
**Symbols**: `assumptions/canonical-symbol-registry.md` version 1.1. No symbol in this note is new relative to that registry.
**Machine check**: `notebooks/ware-constant-symbolic.py`, exercised by `tests/test_ware_constant_symbolic.py`. Cycle 2 additionally compiles Propositions 1–5, 8, and 9 in `formalizations/WareConstantRecursion.lean` (Lean 4.36.0, Mathlib v4.36.0, no `sorry`). The Lean file does not re-check the quoted \(1/8\) bounds or the limits; those remain with the SymPy script.

This note does not establish a physical constant. \(W = 0.08\) is the locked research convention (A1-WC-01). The task name \(W_0\) is that same pin.

## 1. What is assumed

The object under study is the ansatz (A4-WC-02)

\[
W(n) \;=\; W \,\exp\bigl(\xi\,(n - n_0)\bigr),
\]

specialised to the written pins

\[
W(n) \;=\; 0.08 \,\exp\bigl(0.23\,(n - 3)\bigr).
\]

For exact arithmetic the terminating decimals are encoded as \(W = 2/25\) and \(\xi = 23/100\). That encoding matches the decimals. It is not a claim that either number was derived as that rational, and it is not the circular pinch-cubic recovery of an input \(2/25\) recorded in `-ware-constant-derivation`.

Domain of the continuous statements: \(n \in \mathbb{R}\). The one-step ratio also restricts to \(n \in \mathbb{Z}\).

Standing sign hypotheses used only where stated: \(W > 0\) and \(\xi > 0\). Both written pins satisfy them. They are properties of the chosen numbers, not measurements.

## 2. Identities

Each proposition is a consequence of the definition in §1. None of them is evidence that a physical quantity obeys the definition.

### Proposition 1 — Normalization

\[
W(n_0) = W.
\]

In particular \(W(3) = 0.08\).

**Proof.** \(\exp(0) = 1\), so \(W(n_0) = W \cdot 1 = W\).

**What this is.** An algebraic identity. Matching the pin at \(n = 3\) is how the definition was written. It does not validate \(W\), \(\xi\), or \(n_0\).

**What this is not.** A derivation of \(0.08\). A fit. A comparison with \(W_\star = 1/(4\pi)\).

### Proposition 2 — Constant step ratio

For every real \(n\),

\[
\frac{W(n+1)}{W(n)} = e^{\xi} = \exp(23/100),
\]

and the ratio does not depend on \(n\). Equivalently, \(W(n+1) = e^{\xi}\, W(n)\).

**Proof.**

\[
\frac{W(n+1)}{W(n)}
= \frac{W\,\exp\bigl(\xi((n+1)-n_0)\bigr)}{W\,\exp\bigl(\xi(n-n_0)\bigr)}
= \exp\bigl(\xi\bigr).
\]

The \(n\) terms cancel. \(W \neq 0\) because \(W = 2/25\).

**What this is.** A constant-coefficient recurrence extracted from the closed form.

**What this is not.** A measured growth factor between physical scales.

### Proposition 3 — Derivative

\[
\frac{dW}{dn} = \xi\, W(n), \qquad \frac{d^{2}W}{dn^{2}} = \xi^{2}\, W(n).
\]

**Proof.** Differentiate \(W\exp(\xi(n-n_0))\) by the chain rule. The second derivative follows by differentiating \(\xi W(n)\) and using the first identity again.

**Corollary.** Wherever \(W(n) > 0\),

\[
\frac{d}{dn}\ln W(n) = \xi.
\]

### Proposition 4 — Monotonicity

If \(W > 0\) and \(\xi > 0\), then \(W(n) > 0\) for every real \(n\), and \(n \mapsto W(n)\) is strictly increasing.

**Proof.** The exponential is positive, so \(W(n)\) has the sign of \(W\). Then \(W'(n) = \xi W(n) > 0\). A continuously differentiable function on \(\mathbb{R}\) with positive derivative is strictly increasing.

**What this is not.** Evidence that any physical weight grows with recursion depth. If the sign hypotheses were dropped, the identity \(W' = \xi W\) would still hold and the monotonicity direction would follow the sign of \(\xi\).

### Proposition 5 — Log-linearity

\[
\ln W(n) = \ln W + \xi\,(n - n_0).
\]

The right-hand side is affine in \(n\): slope \(\xi\), second derivative \(0\).

**Proof.** Take the natural logarithm of the definition. This uses \(W > 0\), so \(W(n) > 0\). Differentiate twice and apply Proposition 3, or differentiate the displayed equation directly.

**What this is not.** A license to treat a plotted straight line as confirmation of the ansatz. Any function defined as an exponential of an affine quantity is log-linear by algebra. Observing log-linearity in data would be a separate empirical claim (A2), and no such dataset is used here.

### Proposition 6 — Parameter sensitivity

Treat \(W\), \(\xi\), and \(n_0\) as independent positive variables and \(n\) as independent of them. Then

\begin{align*}
\frac{\partial W(n)}{\partial W} &= \exp\bigl(\xi(n-n_0)\bigr) = \frac{W(n)}{W}, \\
\frac{\partial W(n)}{\partial \xi} &= (n-n_0)\, W(n), \\
\frac{\partial W(n)}{\partial n_0} &= -\xi\, W(n).
\end{align*}

At the normalization point, \(\partial W / \partial \xi \,|_{n=n_0} = 0\) and \(\partial W / \partial W \,|_{n=n_0} = 1\).

**Proof.** Differentiate the definition, holding the other independent variables fixed.

**Consequence.** The value \(W(n_0)\) does not depend on \(\xi\). Agreement at \(n = 3\) cannot constrain \(0.23\). Sensitivity to \(\xi\) grows with distance from the pin, linearly in \((n-n_0)\) inside the logarithmic derivative

\[
\frac{\xi}{W(n)}\frac{\partial W(n)}{\partial \xi} = \xi(n-n_0).
\]

### Proposition 7 — Limits

Assume \(W > 0\) and \(\xi > 0\). Then

\begin{align*}
\lim_{n \to +\infty} W(n) &= +\infty, \\
\lim_{n \to -\infty} W(n) &= 0, \\
\lim_{\xi \to 0} W(n) &= W \quad\text{for each fixed } n, \\
\lim_{W \to 0} W(n) &= 0 \quad\text{for each fixed } n.
\end{align*}

**Proof.** Compose the standard limits of the exponential with the affine exponent \(\xi(n-n_0)\). The \(\xi \to 0\) limit is \(W \exp(0) = W\). The \(W \to 0\) limit factors out a finite exponential.

These limits describe the formula. They are not boundary conditions of a physical model.

### Proposition 8 — The deprecated indexing is a different function

Define \(W_{\mathrm{dep}}(n) = W\exp(\xi(n-1))\). Then for every \(n\),

\[
W_{\mathrm{dep}}(n) = e^{2\xi}\, W(n) = \exp(23/50)\, W(n).
\]

Since \(\xi \neq 0\), the factor is not \(1\), so \(W_{\mathrm{dep}}\) and \(W\) are not the same function. Their pins sit at different indices: \(W_{\mathrm{dep}}(1) = W\) and \(W(3) = W\).

**Proof.** The exponent difference is \(\xi((n-1)-(n-3)) = 2\xi\).

**Scope.** A1-WC-02 excludes \(W_{\mathrm{dep}}\) from new work in this repository. That exclusion follows the deprecation stated by m2-renormalization-law and ware-constant-phenomenology. Proposition 8 is only the algebraic distinction.

### Proposition 9 — \(W\) is not \(W_\star\)

\[
W - W_\star = \frac{2}{25} - \frac{1}{4\pi} = \frac{8\pi - 25}{100\pi}.
\]

This difference is not zero, because equality would require \(\pi = 25/8 \in \mathbb{Q}\), and \(\pi\) is irrational.

**What this is.** A symbol-separation lemma. Both quantities are dimensionless. Shared dimension and decimal proximity do not identify them.

**What this is not.** An evaluation of either quantity as a measured constant.

### Quoted bound, not a proposition of physics

m2-renormalization-law sets `GHOST_BOUND = 0.125` and describes \(W(n) < 0.125 \Rightarrow n \le 4\) as a model-internal domain, explicitly not a proved no-ghost theorem. This repository quotes that number and does not adopt it as a theorem.

Since \(0.125 = 1/8\) and \((1/8)/(2/25) = 25/16\), the ansatz with \(\xi > 0\) and \(W > 0\) satisfies

\[
W(n) < \frac{1}{8}
\quad\Longleftrightarrow\quad
n < 3 + \frac{100}{23}\ln\frac{25}{16}
= 3 + \frac{200\ln 5 - 400\ln 2}{23}.
\]

The symbolic script prints the crossing as `-400*log(2)/23 + 3 + 200*log(5)/23`.

Integer samples, by the Taylor remainder for \(\exp\) on \((0,1)\), not by decimal comparison. With four terms the partial sum is a lower bound and the geometric majorant of the remainder is an upper bound:

\[
\frac{7550867}{6000000}
< \exp(23/100)
< \frac{2325946877}{1848000000}
< \frac{25}{16},
\]

\[
\frac{25}{16}
< \frac{1186517}{750000}
< \exp(23/50).
\]

The two outer comparisons are the positive rationals \(561553123/1848000000\) and \(7321/375000\). Therefore:

- \(W(4) < 1/8\), because \(\exp(23/100) < 25/16\);
- \(W(5) > 1/8\), because \(\exp(23/50) > 25/16\).

The test repeats the comparison with twelve terms. The four-term bounds above are enough.

So, inside the ansatz and inside the quoted bound, the integer indices \(n \le 4\) lie below \(1/8\) and \(n = 5\) lies above it. That is arithmetic. It is not a ghost-freedom theorem and it does not constrain a physical domain.

## 3. Dimensional consistency

The real exponential and logarithm accept dimensionless arguments. Therefore a necessary condition for the ansatz to be dimensionally admissible is

\[
\bigl[\xi\,(n-n_0)\bigr] = 1, \qquad \bigl[W(n)\bigr] = \bigl[W\bigr].
\]

Because \([n] = [n_0]\), this says \([\xi] = [n]^{-1}\) and nothing else about \(W\) except that \(W(n)\) inherits its dimension.

The registry locks \([W] = 1\) in current usage and, as of version 1.1, records \(n\) as a dimensionless index. The written numeral \(\xi = 0.23\) carries no unit in the source ansatz. The assignment consistent with all three facts is

\[
[n] = [n_0] = [\xi] = [W] = [W(n)] = 1.
\]

**Inconsistency.** If \(n\) is given a physical dimension (length, time, energy, or any other non-trivial dimension) while \(\xi\) stays the pure number \(0.23\), the exponent is dimensionful and the expression is undefined. That reading is rejected.

Assigning \([\xi] = [n]^{-1}\) would repair the exponent only by attaching a unit the written numeral does not have. That would be a different model. It is not this ansatz.

\(W_\star\) is also dimensionless. Proposition 9 is the reminder that this does not make it equal to \(W\).

No unit analysis of \(\chi_{\rm vac}\), \(\Psi_{\rm info}\), or \(T_{\rm eff}\) is claimed. Their registry entries remain TBD. Until those units exist, the Coherence Drive coupling copied in `docs/M1-source-reconciliation.md` is not a dimensionally closed equation.

## 4. What stays hypothesis

The following are not theorems of this note, and numerical agreement with any of them would not make them theorems.

- That any physical, informational, geometric, or engineering quantity equals \(W(n)\).
- That \(0.08\) or \(0.23\) is selected by a variational principle, a spectral sum, an experiment, or a fit that was not used as an input.
- That \(W = W_\star\), or that \(W(3) \approx W_\star\) is meaningful beyond Proposition 9.
- That \(W(n)\) may be substituted into \(T_{\rm eff}\) to produce a force.
- Any reactionless-propulsion claim, and any claim that momentum fails to close. A force claim would require a prior momentum-closure argument: a surface flux of an effective stress with the complementary flux accounted for. This note does not provide that argument. The sibling repositories `momentum-closure` and `informational-flux-identity` record the closure problem as open and the thrust flags as false. Those statements are their status, not a result proved here.
- The model-internal bound \(W < 1/8\) as a physical no-ghost theorem.
- The Digital Coherence Hypothesis, the informational fork protocol, and any scale-dependent spectral invariant. Those programs are named in the README as neighboring work. They are not inputs to Propositions 1–9.

## 5. Falsification

The identities in §2 are falsified if the algebra fails. The symbolic test is one check of that algebra. A failed test falsifies the transcription, not a physical law.

The ansatz as a description of a phenomenon is not yet falsifiable inside this repository, because no observable, dataset, or alternative model-comparison protocol is specified here. Promoting A4-WC-02 requires that protocol first. Agreement of a computed number with \(0.08\) does not meet it. In particular:

- \(W(3) = 0.08\) cannot falsify or confirm the ansatz; it restates the pin;
- \(\partial W/\partial \xi = 0\) at \(n = 3\), so the pin is insensitive to the parameter a confirmation would need to constrain;
- proximity of \(0.08\) to \(1/(4\pi)\) is already settled as non-identity by Proposition 9.

## 6. Verification record

The elementary proofs above stand on their own. The SymPy script checks the same algebra, including limits, partial derivatives, the deprecated-index factor, the \(W - W_\star\) expression, rational bounds for the quoted \(1/8\) samples, and the dimensional verdicts. Evidence level of that script: deterministic computation, checking formal algebra. It is not experimental data.

Cycle 2 (2026-12-13) compiles the algebraic core in Lean. Normalization, the step ratio, the derivative and its logarithmic form, monotonicity under the sign hypotheses, log-linearity, the deprecated-index factor, and \(W \neq W_\star\) from the irrationality of \(\pi\) are theorems of Mathlib's real exponential applied to the definition. The pins are definitions in that file, not axioms. The compile record is in `docs/research-log.md`. A compiled identity of the definition is still an identity of the definition.

Command and the cycle-1 transcript are copied in `docs/research-log.md`.
