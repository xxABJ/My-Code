# Publishable Abstract

We report a deterministic state-machine framework for finite computational
verification around Goldbach pair completion, together with a formal
proof-obligation audit of its fallback mechanism. Across tested ranges, the
machine completed all even targets through 1,000,000 with no blocked states in
the final million-scale run. Policy refinements improved work metrics:
expression-first transitions reduced actions versus control (380 actions saved
through 250,000), and a bounded six-point projection block provided additional
reductions (425 actions saved, 43 fewer retained PD values through 250,000).

To isolate the proof gap, we audited genuine fallback states (1,641 cases
through 250,000) and found zero finite-range counterexamples. Additional
certification-latency and structural-class stress diagnostics showed zero
positive-latency cases under the tested policy partitions. However, simple
global fallback bounds (`log^2`, `sqrt`) were empirically violated, and the
universal fallback-completion theorem remains unproved.

The resulting contribution is a strong, reproducible finite computational
verification package and a transparent conditional-theorem scaffold, not an
unconditional proof of Goldbach's conjecture.
