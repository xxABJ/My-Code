from math import isqrt

# ...existing code...
tree_d1_1 = [1, 2, 4, 5, 8, 10, 13, 15, 18, 23, 24, 29, 32, 34, 37, 42, 47, 48, 53, 56, 58, 63, 66, 71, 77, 80, 82, 85]
next_correct_tree = [87, 90, 101, 104, 109, 111, 119]

combined_tree = tree_d1_1 + next_correct_tree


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


def unique_in_order(values):
    seen = set()
    out = []
    for v in values:
        if v not in seen:
            seen.add(v)
            out.append(v)
    return out


def chunk(values, size):
    return [values[i:i + size] for i in range(0, len(values), size)]


# Build the level-to-prime mapping from first appearance order
levels_in_order = unique_in_order(combined_tree)
level_to_prime = {level: nth_prime(i + 1) for i, level in enumerate(levels_in_order)}

# Map the full table to primes
prime_mapped = [level_to_prime[v] for v in combined_tree]

print("Level -> Prime mapping:")
for level in levels_in_order:
    print(f"{level:>3} -> {level_to_prime[level]}")

print("\n7-column table: level values")
for i, row in enumerate(chunk(combined_tree, 7), start=1):
    print(f"Row {i}: {row}")

print("\n7-column table: prime values")
for i, row in enumerate(chunk(prime_mapped, 7), start=1):
    print(f"Row {i}: {row}")

print("\nGap pattern in level values:")
gaps = [b - a for a, b in zip(combined_tree, combined_tree[1:])]
print(gaps)

print("\n[a, b, c] repeat markers where (b-a)==3 and (c-a)==2:")
for i in range(len(combined_tree) - 2):
    a, b, c = combined_tree[i], combined_tree[i + 1], combined_tree[i + 2]
    if (b - a) == 3 and (c - a) == 2:
        print(f"  at positions {i}-{i+2}: [{a}, {b}, {c}]")