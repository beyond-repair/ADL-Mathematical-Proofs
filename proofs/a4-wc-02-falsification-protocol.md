# Falsification protocol for A4-WC-02

**Status**: Protocol specified. Not executed on a dataset. A4-WC-02 stays a hypothesis.
**Cycle**: 2 (2026-12-13)
**Symbols**: `y` and \(\rho\) are registered in symbol-registry version 1.2 as protocol placeholders. They are not measured fields.

## Observable

Let \(y\) be a positive real sequence defined at three consecutive integers \(n\), \(n+1\), and \(n+2\). The observable is the dimensionless ratio of successive ratios

\[
\rho(n)
=
\frac{y(n+2)/y(n+1)}{y(n+1)/y(n)}
=
\frac{y(n+2)\,y(n)}{y(n+1)^2}.
\]

The acceptance value under the exponential-affine shape is

\[
\rho(n) = 1.
\]

The number \(1\) is not \(0.08\) and not \(0.23\). For \(y(k) = w \exp(\xi (k - n_0))\) with \(w \neq 0\), the equality holds for every real \(\xi\) and every real \(n_0\). A pass cannot select the pins. Normalization \(y(n_0) = w\) is not this test: that equality restates a scale. Log-linearity of a sequence that was defined to be log-linear is not this test either, when the only input is the definition.

## Disagreement

The protocol rejects the exponential-affine shape for a sequence when a pre-registered uncertainty interval for \(\rho(n)\) excludes \(1\).

No numerical width is invented here. The interval has to come with the dataset. A point estimate with no uncertainty model is not a rejection and not a confirmation.

## Alternative outcomes

| Outcome | Effect on A4-WC-02 |
|---------|--------------------|
| No dataset, or \(y\) not identified with a measured sequence | No change. Present state. The ansatz stays a hypothesis. |
| Interval for \(\rho(n)\) contains \(1\) | Consistent with some exponential of an affine function. Does not select \(W = 0.08\) or \(\xi = 0.23\). Does not raise the claim. |
| Interval for \(\rho(n)\) excludes \(1\) | The exponential-affine shape is rejected for that sequence. |
| \(\rho(n) = 1\) computed by substituting the definition of \(W(n)\) | Algebraic identity of the definition. Not an empirical result. |

## What is missing, so the protocol is not run

- This repository does not identify \(y\) with a laboratory observable, a sensor, or a named series in an artifact.
- A2-WC-01 (appearance in prior sweeps) was not extracted in cycle 1 and is not extracted here. Those artifacts are not the dataset.
- No uncertainty model is pre-registered against a real sample.

Until those three exist, running the test on \(W(n)\) itself would be circular. The status of A4-WC-02 is unchanged.

## Check that the test can reject

`notebooks/ware-constant-symbolic.py` computes \(\rho - 1\) in three cases. This is a check of the observable, not an observation.

- On the ansatz with symbolic \(w\), \(\xi\), and \(n_0\), the residual is \(0\).
- On \(y(k) = \exp(k^2)\), \(\rho(n) = \exp(2) \neq 1\).
- On \(y(k) = (2/25)\exp((23/100)(k-3)^2)\), which still carries both written pins, the residual is not \(0\).

The third case is the attempt to make the pins do the work of the shape. They do not. A function can contain \(0.08\) and \(0.23\) and still fail \(\rho = 1\).

## What this protocol does not do

- It does not take \(0.08\) or \(0.23\) as a target.
- It does not confirm the ansatz by the algebraic residual being zero.
- It does not license a coupling, a force, or a change to `CLAIM_STATUS`.
