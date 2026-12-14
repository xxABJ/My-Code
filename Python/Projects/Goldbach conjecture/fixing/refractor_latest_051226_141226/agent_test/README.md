# Goldbach evolutionary state machine

This directory is an independent continuation of the historical `PD` machine.
The original research file is not modified.

## Preserved idea

The machine begins with `2`, then evolves a certified prime list. Each later odd
candidate is tested only against primes already discovered by the machine. An
exact divisor rejects the candidate; otherwise it survives and becomes part of
the state used for all future candidates.

For each even number, the machine searches the certified list for a canonical
pair `left + right`. The pair is accepted only when both sides already belong to
the evolved state.

## Difference from the historical version

- One explicit state transition runs at a time.
- Candidate certification and pair search are separate phases.
- No temporary or uncertain value is inserted into `PD`.
- No quotient is reused as a prime.
- `isqrt`, an external prime checker, and a primality oracle are not used.
- Composite slips cannot influence later candidate generation.

The implementation guarantees its finite result through the configured limit; it
does not claim a proof of Goldbach's conjecture for unbounded even numbers.

## Run

```powershell
python .\state_machine.py
python -m unittest .\test_state_machine.py
```
