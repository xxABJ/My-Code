from math import isqrt

tree_d1_1 = [1, 2, 4, 5, 8, 10, 13, 15, 18, 23, 24, 29, 32, 34, 37, 42, 47, 48, 53, 56, 58, 63, 66, 71, 77, 80, 82, 85]
next_correct_tree = [87, 90, 101, 104, 109, 111, 119]
next_row = [120, 125, 130, 133, 138, 143, 144]

combined_tree = tree_d1_1 + next_correct_tree + next_row

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for d in range(3, isqrt(n) + 1, 2):
        if n % d == 0:
            return False
    return True

def nth_prime(n: int) -> int:
    count = 0
    candidate = 1
    while count < n:
        candidate += 1
        if is_prime(candidate):
            count += 1
    return candidate

def chunk(values, size):
    return [values[i:i + size] for i in range(0, len(values), size)]

def print_table(rows):
    headers = ["Row", "Col", "Sequence", "Level number", "Prime"]
    widths = [5, 5, 10, 12, 7]

    def fmt_row(values):
        return (
            f"{str(values[0]):<{widths[0]}} "
            f"{str(values[1]):<{widths[1]}} "
            f"{str(values[2]):<{widths[2]}} "
            f"{str(values[3]):<{widths[3]}} "
            f"{str(values[4]):<{widths[4]}}"
        )

    print(fmt_row(headers))
    print("-" * 45)
    for row in rows:
        print(fmt_row(row))

sequence_to_level_number = {
    1: 1, 2: 1, 4: 1,
    5: 2,
    8: 3, 10: 3,
    13: 4, 15: 4,
    18: 5,
    23: 6,
    24: 7,
    29: 8,
    32: 9, 34: 9,
    37: 10,
    42: 11,
    47: 12,
    48: 13,
    53: 14,
    56: 15, 58: 15,
    63: 16,
    66: 17,
    71: 18,
    77: 20,
    80: 21, 82: 21,
    85: 22, 87: 22,
    90: 23,
    101: 26,
    104: 27,
    109: 28, 111: 28,
    119: 30,
    120: 31,
    125: 32,
    130: 33,
    133: 34,
    138: 35,
    143: 36,
    144: 37,
}

levels_in_order = []
seen = set()
for v in combined_tree:
    if v not in seen:
        seen.add(v)
        levels_in_order.append(v)

level_to_prime = {level: nth_prime(i + 1) for i, level in enumerate(levels_in_order)}

level_rows = chunk(combined_tree, 7)

table_rows = []
for r_idx, row in enumerate(level_rows, start=1):
    for c_idx, seq_value in enumerate(row, start=1):
        table_rows.append([
            r_idx,
            c_idx,
            seq_value,
            sequence_to_level_number[seq_value],
            level_to_prime[seq_value],
        ])

print_table(table_rows)