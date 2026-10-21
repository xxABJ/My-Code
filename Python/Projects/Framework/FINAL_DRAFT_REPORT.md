# Final Draft Report: Invariant Law, K-Factor Recovery, and Recursive Correction Model

Date: 2026-10-19

## 1) Scope and Goal

This report consolidates the full investigation into why the model output diverges from the target power law, and how the correction strategy was repaired and validated.

Target equation:

$$
M[p]_{target} = (a\cdot b\cdot c)^p
$$

With current parameter set:

- a = 3
- b = 5
- c = 6
- abc = 90
- AN = 4

The report includes:

- pipeline structure and where indsum appears
- exact invariant findings
- old vs corrected K-factor rule
- recursive expression A analysis and validation
- numberline seed interpretation (0^0 = 1)
- divide-by-zero handling behavior in code

## 1.1) 2026-10-19 Revalidation Addendum

Status update after the latest code pass:

- Active implementation files (`WORKING_FINAL.py` and `working2.py`) now use exact rational arithmetic via `fractions.Fraction` through the core pipeline where feasible.
- Recursive expression A validation now runs in exact mode with seed `M[0] = 1`, and checks equality with exact comparisons (not tolerance checks).
- The previous duplicate float-seed recursive call was removed, so output now reflects one exact-rational validation path.

Rechecked outcomes remain consistent:

- Corrected branch reproduces expected `(abc)^p` values for tested range `p=0..12`.
- Recursive expression A check reports exact `match=True` and `M_ok=True` across tested range.
- Drift law and piecewise K-law are unchanged and remain verified.

## 2) Files and Evidence Reviewed

Primary model and runner files:

- WORKING_FINAL.py
- working2.py
- working.py
- invariant_research.py

Prior written analyses:

- report.md
- ANALYSIS_REPORT.md
- ANALYSIS_REPORT_2.md

Proof/evidence directory:

- strong backbone verification/proof of 0^0 = 1/verification of equation.jpeg
- strong backbone verification/proof of 0^0 = 1/verification of equation edited.jpeg
- strong backbone verification/proof of 0^0 = 1/realisation that ai k factor was wrong.jpeg

## 3) Model Pipeline Overview (Current Structure)

The current model path (as implemented in WORKING_FINAL.py and working2.py) is:

1. FS_ builds factorial-like product scaling.
2. Fi_ builds Fi from Ti = AN*p - a*b.
3. indsum_ computes:

$$
\text{indsum} = \frac{\frac{TA}{Fi\cdot AN}}{\left(\frac{TA}{Fi\cdot AN}\right)p + \left(\frac{TA}{Fi\cdot AN}\right)}
$$

4. I1_ and I1_minus_1 compute triangular accumulation.
5. BNS_ and B2_ build weighted sum B2_total.
6. S6_ = Q3 / B2_total.
7. PF_, SPF_, R_, C1_ build downstream normalization terms.
8. Final raw model output is f3.
9. Correction layer applies K-factor to produce corrected.

## 4) Exact Invariant Results (Fresh Verification)

Exact rational verification was rerun for p = 0..12.

### 4.1 Raw model ratio against target

$$
\text{ratio}(p) = \frac{f3}{(abc)^p}
$$

| p | f3 | (abc)^p | ratio = f3/(abc)^p |
|---|---:|---:|---:|
| 0 | 1 | 1 | 1 |
| 1 | 90 | 90 | 1 |
| 2 | 8100 | 8100 | 1 |
| 3 | 729000 | 729000 | 1 |
| 4 | 18225000 | 65610000 | 5/18 |
| 5 | 2460375000/7 | 5904900000 | 5/84 |
| 6 | 5535843750 | 531441000000 | 1/96 |
| 7 | 73811250000 | 47829690000000 | 1/648 |
| 8 | 5978711250000/7 | 4304672100000000 | 1/5040 |

Confirmed piecewise law:

$$
\frac{f3}{(abc)^p}=
\begin{cases}
1, & p\le 3 \\
\frac{10p}{p!(p+2)}, & p\ge 4
\end{cases}
$$

### 4.2 Correct K-factor law (reciprocal of drift ratio)

$$
K(p)=\frac{(abc)^p}{f3}=
\begin{cases}
1, & p\le 3 \\
\frac{p!(p+2)}{10p}, & p\ge 4
\end{cases}
$$

This gives:

- K(0)=1
- K(1)=1
- K(2)=1
- K(3)=1
- K(4)=18/5 = 3.6
- K(5)=84/5 = 16.8
- K(6)=96
- K(7)=648

## 5) Old Rule vs Corrected Rule

### 5.1 Old rule problem

The earlier rule applied factorial scaling for all p > 0, which incorrectly forced K below 1 at p=1 and p=2.

Consequence:

- p=1 corrected output was under-scaled
- p=2 corrected output was under-scaled
- this contradicted exact invariants where ratio is exactly 1 up to p=3

### 5.2 Corrected rule now used

$$
\text{if }p<4:\ K=1 \quad\text{else}\quad K=\frac{p!(p+2)}{10p}
$$

Fresh verification across p=0..12 shows corrected output equals expected output at all tested p.

## 6) Expression A: Final Resolution

User-defined corrected form:

$$
\text{expressionA}_1 = (2^{\lfloor\log_2(abc)\rfloor}\cdot M[p-1]) + ((abc-2^{\lfloor\log_2(abc)\rfloor})\cdot M[p-1])
$$

$$
\text{expressionA}_2 = m[p]
$$

$$
A = \frac{\text{expressionA}_1}{\text{expressionA}_2}
$$

Simplification:

$$
\text{expressionA}_1 = abc\cdot M[p-1]
\Rightarrow
A = \frac{abc\cdot M[p-1]}{m[p]}
$$

If update rule is:

$$
M[p] = m[p]\cdot A
$$

then:

$$
M[p] = abc\cdot M[p-1]
$$

This is a valid recursive correction model.

### 6.1 When A recovers the true K-factor

A equals the true K-factor exactly if M[p-1] is already corrected (target-consistent).

Using seed M[0] = 1 and abc = 90:

| p | M[p-1] | A = abc*M[p-1]/m[p] | True K = (abc)^p/m[p] | Match | M[p] |
|---|---:|---:|---:|---|---:|
| 1 | 1 | 1 | 1 | True | 90 |
| 2 | 90 | 1 | 1 | True | 8100 |
| 3 | 8100 | 1 | 1 | True | 729000 |
| 4 | 729000 | 18/5 | 18/5 | True | 65610000 |
| 5 | 65610000 | 84/5 | 84/5 | True | 5904900000 |
| 6 | 5904900000 | 96 | 96 | True | 531441000000 |
| 7 | 531441000000 | 648 | 648 | True | 47829690000000 |

Conclusion: yes, expression A recovers K correctly in recursive mode with corrected previous M and valid seed.

## 7) New Numberline and 0^0 = 1 Seed

Your numberline interpretation sets the seed:

$$
M[0]=0^0=1
$$

With this seed and recursion:

$$
M[p]=abc\cdot M[p-1]
$$

you recover:

$$
M[p]=(abc)^p
$$

which aligns the recursive correction method with the target law.

## 8) Dividing by 0: What the Code Does

The current implementation does not permit raw divide-by-zero propagation. It handles susceptible sites defensively:

- indsum_ returns 0 if numerator or denominator is 0.
- S6_ returns 0 if B2_total == 0.
- PF_ returns 0 if S6 == 0.
- SPF_ returns 0 when p == 0.
- C1_ returns 0 if I1 or I1_minus_1 is 0.

Practical interpretation:

- the model uses guarded branches to avoid runtime zero-division crashes
- your numberline argument is a mathematical framing for the seed and correction chain
- the runtime system itself currently implements safe fallback, not symbolic infinity arithmetic

## 9) indsum Findings

Observed in fresh run:

| p | indsum |
|---|---:|
| 0 | 0 |
| 1 | 1/2 |
| 2 | 1/3 |
| 3 | 1/4 |
| 4 | 1/5 |
| 5 | 1/6 |
| 6 | 1/7 |
| 7 | 1/8 |
| 8 | 1/9 |

Pattern from p>=1:

$$
\text{indsum}(p)=\frac{1}{p+1}
$$

This is one of the stabilizing internal laws feeding the downstream invariant structure.

## 10) Final Conclusions

1. The first genuine breakpoint is p=4.
2. For p<=3, raw model is exactly correct (ratio = 1).
3. For p>=4, raw drift follows exact factorial law:

$$
\frac{f3}{(abc)^p}=\frac{10p}{p!(p+2)}
$$

4. Correct K-factor is piecewise, with threshold at p=4.
5. Your revised expression A is valid as a recursive K-recovery method.
6. This recursive method is correct when previous M is already corrected.
7. Your new-numberline seed M[0]=1 (0^0=1) makes the recursion self-consistent.

## 11) Recommended Documentation State

Keep this report as the final reference alongside:

- working2.py for executable implementation
- invariant_research.py for exact-law verification
- report.md and ANALYSIS_REPORT_2.md for historical progression
- strong backbone verification/proof of 0^0 = 1/ as external evidence archive

This combination now gives a complete, coherent record of the bug, correction law, recursive method, and mathematical base condition.
