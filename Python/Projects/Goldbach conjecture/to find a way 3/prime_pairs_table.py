from math import isqrt
import sys


LIST_1 = [3, 13, 19, 23, 29, 43, 53, 59, 73, 79, 83, 89]
LIST_2 = [7, 11, 17, 31, 37, 41, 47, 61, 67, 71]


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False

    limit = isqrt(n)
    divisor = 3
    while divisor <= limit:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def validate_prime_lists(list1: list[int], list2: list[int]) -> None:
    # Validate inputs so calculations are always correct.
    non_primes_1 = [x for x in list1 if not is_prime(x)]
    non_primes_2 = [x for x in list2 if not is_prime(x)]

    if non_primes_1 or non_primes_2:
        raise ValueError(
            "All values must be prime. "
            f"Non-primes in list 1: {non_primes_1} | Non-primes in list 2: {non_primes_2}"
        )


def prime_sum_pairs_for_target(target: int) -> list[tuple[int, int]]:
    pairs: list[tuple[int, int]] = []
    for a in range(2, target // 2 + 1):
        b = target - a
        if is_prime(a) and is_prime(b):
            pairs.append((a, b))
    return pairs


def print_table(headers: tuple[str, ...], rows: list[tuple[str, ...]]) -> None:
    if not rows:
        print("(no rows)")
        return

    widths = [
        max(len(headers[col]), max(len(r[col]) for r in rows))
        for col in range(len(headers))
    ]

    def supports_unicode_output() -> bool:
        encoding = sys.stdout.encoding or ""
        try:
            "│".encode(encoding)
            return True
        except (LookupError, UnicodeEncodeError):
            return False

    if supports_unicode_output():
        left = "│"
        middle = "│"
        top_l, top_m, top_r = "┌", "┬", "┐"
        sep_l, sep_m, sep_r = "├", "┼", "┤"
        bot_l, bot_m, bot_r = "└", "┴", "┘"
        h = "─"
    else:
        left = "|"
        middle = "|"
        top_l, top_m, top_r = "+", "+", "+"
        sep_l, sep_m, sep_r = "+", "+", "+"
        bot_l, bot_m, bot_r = "+", "+", "+"
        h = "-"

    def fmt_row(values: tuple[str, ...]) -> str:
        return (
            f"{left} "
            + f" {middle} ".join(val.ljust(widths[i]) for i, val in enumerate(values))
            + f" {left}"
        )

    top = f"{top_l}{h}" + f"{h}{top_m}{h}".join(h * w for w in widths) + f"{h}{top_r}"
    sep = f"{sep_l}{h}" + f"{h}{sep_m}{h}".join(h * w for w in widths) + f"{h}{sep_r}"
    bottom = f"{bot_l}{h}" + f"{h}{bot_m}{h}".join(h * w for w in widths) + f"{h}{bot_r}"

    print(top)
    print(fmt_row(headers))
    print(sep)
    for row in rows:
        print(fmt_row(row))
    print(bottom)


def build_pairs_by_target(list1: list[int], list2: list[int]) -> dict[int, list[tuple[int, int]]]:
    validate_prime_lists(list1, list2)
    targets = sorted(set(list1 + list2))
    return {target: prime_sum_pairs_for_target(target) for target in targets}


def main() -> None:
    pairs_by_target = build_pairs_by_target(LIST_1, LIST_2)

    print("Prime pairs by target prime")
    print("Each row is a prime pair (A, B) such that A + B = target")

    for target in sorted(pairs_by_target):
        target_pairs = pairs_by_target[target]
        print(f"\nPairs for target prime {target} (count: {len(target_pairs)}):")
        rows = [
            (str(i), str(a), str(b), str(a + b))
            for i, (a, b) in enumerate(target_pairs, start=1)
        ]
        print_table(("#", "Prime A", "Prime B", "Sum"), rows)


if __name__ == "__main__":
    main()
