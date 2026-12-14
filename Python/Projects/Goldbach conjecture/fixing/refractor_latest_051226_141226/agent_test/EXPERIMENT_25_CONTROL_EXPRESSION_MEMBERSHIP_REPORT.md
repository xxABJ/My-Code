# Experiment 25: Control-Expression Membership

## Purpose

Experiment 24 preserved a narrow set of exact alignments with:

```text
control np1
control np1 - 2
control np2 - 2
```

Experiment 25 tests the broader idea:

> A strict causal prediction is locally safe when it belongs to the control
> state's explicit expression-output set.

The output set was:

```text
np1
np1 - 2
np1 + 2
np2
np2 - 2
np2 + 2
```

## Result

```text
Causal uses:                    102
Control-output members:          10
Foreign predictions:             92
```

Member outcomes:

```text
Dominant:      8
Equivalent:    2
Control-dominant: 0
Tradeoff: 0
```

Foreign outcomes:

```text
Dominant:      5
Equivalent:    87
Control-dominant: 0
Tradeoff: 0
```

## Main conclusion

Control-expression membership is a **non-regressive marker** in this finite
event set:

```text
10 / 10 aligned states were dominant or equivalent
```

However, it is not an exclusive condition:

```text
92 / 92 foreign states were also dominant or equivalent
```

Thus the broader strict-pair prediction condition is already locally
non-regressive. Expression membership identifies a high-value subset, not the
only safe subset.

## Action advantage

```text
Member action advantage:   39
Foreign action advantage:  78
```

Members have stronger concentration because 10 states yielded 39 saved actions:

```text
3.9 actions saved per member use
```

Foreign states yielded:

```text
0.85 actions saved per use
```

So expression membership is useful as a priority marker:

```text
rare
more strongly beneficial
```

not as a completeness condition.

## Relevance to proof

The result narrows the next theoretical role of expression membership:

```text
If P is a control-state output and completes a valid pair,
then selecting P is locally non-regressive.
```

This is a candidate safety property.

It does not show:

```text
such P exists at every IEN
```

and it does not show:

```text
all productive transitions must be expression outputs
```

## Important negative control

No prediction event in either membership class produced:

```text
CONTROL_DOMINANT
TRADEOFF
```

This supports the strict causal pair rule itself:

```text
prediction survives PD
and
IEN - prediction is in PD
```

Expression membership may prioritize transitions, but the pair-validity
condition is what prevents unsafe use in the tested selector.

## Next step

Do not expand the output set blindly.

Instead test a priority theorem:

```text
1. Use exact control-expression output when available.
2. Otherwise use another valid causal prediction.
3. Measure whether this priority ordering preserves 100-IEN non-regression.
```

That converts membership into an ordering:

```text
preferred transition
fallback transition
```

## Mathematical status

Evidence:

```text
10 / 10 expression-output transitions non-regressive
92 / 92 foreign strict-pair transitions non-regressive
```

The complete explanation remains broader than expression membership.

The strongest tested property is:

```text
strict valid-pair prediction is locally non-regressive
```

Expression membership is a high-value subset of that property.

## Raw files

```text
experiment_25_control_expression_membership.py
test_experiment_25_control_expression_membership.py
experiment_results/experiment_25/25_control_expression_membership.csv
experiment_results/experiment_25/25_control_expression_membership_summary.txt
```
