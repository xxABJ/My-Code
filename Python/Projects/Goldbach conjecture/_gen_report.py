import math
from pathlib import Path

OFFSETS = [0, 10, 12, 18, 100, 102]
MAX_P = 5000000
MIN_P_EXCLUSIVE = 1051
WINDOW_MAX = max(OFFSETS)
LIMIT = MAX_P + WINDOW_MAX

sieve = bytearray([1]) * (LIMIT + 1)
sieve[0] = 0
sieve[1] = 0
r = int(LIMIT ** 0.5)
for i in range(2, r + 1):
    if sieve[i]:
        start = i * i
        sieve[start:LIMIT + 1:i] = bytes([0]) * (((LIMIT - start) // i) + 1)

def is_prime_trial(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    root = int(math.isqrt(n))
    d = 3
    while d <= root:
        if n % d == 0:
            return False
        d += 2
    return True

lines = []
lines.append('offsets=' + str(OFFSETS))

sequence_lines = []
total = 0
all_ok = True

for p in range(MIN_P_EXCLUSIVE + 1, MAX_P + 1):
    if not sieve[p]:
        continue
    core_ok_sieve = True
    for o in OFFSETS:
        if not sieve[p + o]:
            core_ok_sieve = False
            break
    if not core_ok_sieve:
        continue

    total += 1
    base_vals = set(p + o for o in OFFSETS)

    extras = []
    for q in range(p, p + WINDOW_MAX + 1):
        if sieve[q] and (q not in base_vals):
            extras.append(q)

    sequence_lines.append('p={0} | extra_count={1} | extras={2}'.format(p, len(extras), extras))

    trial_extras = []
    for q in range(p, p + WINDOW_MAX + 1):
        if is_prime_trial(q) and (q not in base_vals):
            trial_extras.append(q)

    trial_core_ok = True
    for o in OFFSETS:
        if not is_prime_trial(p + o):
            trial_core_ok = False
            break

    if (extras != trial_extras) or (not trial_core_ok):
        all_ok = False
        sequence_lines.append('ERROR p={0} | sieve_extras={1} | trial_extras={2} | trial_core_ok={3}'.format(p, extras, trial_extras, trial_core_ok))

lines.append('total_sequences_p_gt_1051_to_5000000=' + str(total))
lines.extend(sequence_lines)
lines.append('verification=' + ('PASS' if all_ok else 'FAIL'))

report = Path('pattern_extras_report.txt')
report.write_text('\n'.join(lines) + '\n', encoding='utf-8')

print(str(report.resolve()))
print(len(lines))
for x in lines[-3:]:
    print(x)
