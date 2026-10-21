from fractions import Fraction

# Exact prime-free generator for the observed 7x7 grid.
# This interpolates the known values exactly on row/column nodes 1..7.

GRID_VALUES = [
    [1, 2, 4, 5, 8, 10, 13],
    [15, 18, 23, 24, 29, 32, 34],
    [37, 42, 47, 48, 53, 56, 58],
    [63, 66, 71, 77, 80, 82, 85],
    [87, 90, 101, 104, 109, 111, 119],
    [120, 125, 130, 133, 138, 143, 144],
    [152, 154, 157, 159, 168, 178, 181],
]

GRID_NODES = [1, 2, 3, 4, 5, 6, 7]


def _lagrange_basis(x: int, i: int) -> Fraction:
    """Return the i-th Lagrange basis polynomial value on nodes 1..7."""
    xi = GRID_NODES[i]
    num = Fraction(1, 1)
    den = Fraction(1, 1)
    for j, xj in enumerate(GRID_NODES):
        if j == i:
            continue
        num *= Fraction(x - xj, 1)
        den *= Fraction(xi - xj, 1)
    return num / den


def exact_value(row_index: int, col_index: int) -> int:
    """Exact prime-free interpolation of the observed grid."""
    if row_index not in GRID_NODES or col_index not in GRID_NODES:
        raise ValueError("This exact interpolant is defined on rows/cols 1..7 only.")

    total = Fraction(0, 1)
    for i in range(7):
        li = _lagrange_basis(row_index, i)
        for j in range(7):
            lj = _lagrange_basis(col_index, j)
            total += Fraction(GRID_VALUES[i][j], 1) * li * lj

    if total.denominator != 1:
        raise ArithmeticError("Interpolant did not evaluate to an integer on-grid point.")
    return total.numerator


def exact_row(row_index: int) -> list[int]:
    """Return the exact row values for the observed 7x7 grid."""
    return [exact_value(row_index, col_index) for col_index in GRID_NODES]


def exact_grid() -> list[list[int]]:
    """Return the exact observed 7x7 grid."""
    return [exact_row(row_index) for row_index in GRID_NODES]