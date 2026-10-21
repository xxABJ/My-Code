# Publication Draft: Invariant Transition and Recursive K-Factor Recovery

Date: 2026-10-19

## Abstract

This document formalizes the findings from the Framework model analysis. For the active parameterization
\(a=3, b=5, c=6, AN=4\), the raw output \(f3\) matches \((abc)^p\) exactly for \(p\le 3\), then enters a factorial-drift regime for \(p\ge 4\). A piecewise correction law restores exact agreement. In addition, the user-defined recursive expression

\[
A_p = \frac{abc\cdot M_{p-1}}{m_p}
\]

is proven valid as a recursive K-factor recovery method when \(M_{p-1}\) is already corrected and the seed is \(M_0=1\).

## Implementation Addendum (2026-10-19)

The active executable model files now run in exact-rational mode (using `fractions.Fraction`) for the core arithmetic path, including recursive expression A validation.

Operational consequences:

- recursive A checks now use exact equality instead of floating tolerances,
- reported K values and correction identities are represented as exact rationals,
- the duplicate float-seed recursive validation path was removed.

Fresh reruns on the active scripts confirm that the theoretical statements in this report remain unchanged and empirically satisfied on the tested range.

## 1. Definitions

Let

- \(abc = a\cdot b\cdot c\), with active value \(abc=90\).
- \(m_p\): raw model value (the uncorrected output, `f3`, at index \(p\)).
- \(M_p\): corrected or target-consistent value.
- target law: \(M_p^{target} = (abc)^p\).

Current implementation layers include `FS_`, `Fi_`, `indsum_`, `I1_`, `BNS_`, `B2_`, `S6_`, `PF_`, `SPF_`, `R_`, `C1_`, producing `f3`.

## 2. Empirical Invariant Law

The exact ratio

\[
\rho_p = \frac{m_p}{(abc)^p}
\]

was verified (exact rational arithmetic in companion research) and confirmed in runtime checks.

### Theorem 1 (Piecewise drift law)

\[
\rho_p=
\begin{cases}
1, & p\le 3, \\
\frac{10p}{p!(p+2)}, & p\ge 4.
\end{cases}
\]

Hence the correction factor is

\[
K_p=\frac{(abc)^p}{m_p}=
\begin{cases}
1, & p\le 3, \\
\frac{p!(p+2)}{10p}, & p\ge 4.
\end{cases}
\]

## 3. Corrected K Rule in Code

Operational correction:

\[
\text{if }p<4:\ K_p=1,
\quad
\text{else }K_p=\frac{p!(p+2)}{10p}.
\]

Then corrected output is

\[
M_p = m_p\cdot K_p.
\]

This reproduces \((abc)^p\) on tested range \(p=0..12\).

## 4. Recursive Expression A

User expression form:

\[
\text{expressionA}_1
=\left(2^{\lfloor\log_2(abc)\rfloor}M_{p-1}\right)
+\left(abc-2^{\lfloor\log_2(abc)\rfloor}\right)M_{p-1}
=abc\cdot M_{p-1}.
\]

\[
\text{expressionA}_2 = m_p,
\quad
A_p = \frac{\text{expressionA}_1}{\text{expressionA}_2}
=\frac{abc\cdot M_{p-1}}{m_p}.
\]

If update is

\[
M_p = m_p\cdot A_p,
\]

then

\[
M_p = abc\cdot M_{p-1}.
\]

### Theorem 2 (Recursive K recovery validity)

If \(M_{p-1}=M_{p-1}^{target}=(abc)^{p-1}\), then

\[
A_p = \frac{abc\cdot (abc)^{p-1}}{m_p}
=\frac{(abc)^p}{m_p}=K_p.
\]

Therefore, expression \(A_p\) equals the true K-factor under corrected-chain recursion.

## 5. Seed Condition and Numberline Interpretation

With seed

\[
M_0=1
\]

(and user interpretation \(0^0=1\)), recursion gives

\[
M_p=abc\cdot M_{p-1}
\Rightarrow
M_p=(abc)^p.
\]

So the recursive method is self-consistent with the target law.

## 6. indsum and Zero-Division Behavior

Observed pattern in current configuration:

\[
\text{indsum}(p)=\frac{1}{p+1},\quad p\ge 1,
\qquad
\text{indsum}(0)=0.
\]

Runtime divide-by-zero protections are explicit:

- `indsum_`: returns 0 when numerator or denominator is 0.
- `S6_`: returns 0 when `B2_total == 0`.
- `PF_`: returns 0 when `S6 == 0`.
- `SPF_`: returns 0 when `p == 0`.
- `C1_`: returns 0 when `I1` or `I1_minus_1` is 0.

These guards prevent runtime crashes while preserving deterministic branch behavior.

## 7. Representative Table

| p | m_p | target \((abc)^p\) | \(\rho_p=m_p/(abc)^p\) | \(K_p\) |
|---|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 1 |
| 1 | 90 | 90 | 1 | 1 |
| 2 | 8100 | 8100 | 1 | 1 |
| 3 | 729000 | 729000 | 1 | 1 |
| 4 | 18225000 | 65610000 | 5/18 | 18/5 |
| 5 | 2460375000/7 | 5904900000 | 5/84 | 84/5 |
| 6 | 5535843750 | 531441000000 | 1/96 | 96 |
| 7 | 73811250000 | 47829690000000 | 1/648 | 648 |

## 8. Conclusions

1. The first structural breakpoint is \(p=4\).
2. Raw model is exact for \(p\le 3\), then follows exact factorial drift for \(p\ge 4\).
3. Piecewise K correction law is mathematically justified and empirically verified.
4. Expression A is a correct recursive K-recovery method when previous \(M\) is already corrected.
5. Seed \(M_0=1\) closes the recursion to \(M_p=(abc)^p\), consistent with the target equation.

## 9. Source Context

Main references in this workspace:

- `WORKING_FINAL.py`
- `working2.py`
- `working.py`
- `invariant_research.py`
- `FINAL_DRAFT_REPORT.md`
- `report.md`
- `ANALYSIS_REPORT_2.md`
- `strong backbone verification/proof of 0^0 = 1/`
