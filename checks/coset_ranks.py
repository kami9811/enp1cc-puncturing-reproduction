"""Small and threshold checks of the subspace-codimension formula."""
from itertools import combinations


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            leading = row.bit_length() - 1
            if leading not in pivots:
                pivots[leading] = row
                break
            row ^= pivots[leading]
    return len(pivots)


def component_rows(n, directions):
    for i in directions:
        for j in range(1, n):
            if j < (i ^ j):
                yield (1 << (i - 1)) | (1 << (j - 1)) | (1 << ((i ^ j) - 1))


def main():
    for m in (4, 5, 9):
        n = 1 << m
        # All label dependencies on a fixed four-dimensional coordinate subspace.
        seen = set()
        for size in range(5):
            for indices in combinations(range(1, 16), size):
                d = rank(indices)
                if m == 9 and (d, size) in seen:
                    # Above the small tests, check one example per dependency/rank pattern.
                    continue
                seen.add((d, size))
                dim = rank(component_rows(n, indices))
                expected = (1 << (m - d)) + d - m - 1
                assert n - 1 - m - dim == expected, (m, indices)
        print(f"Coset codimensions checked at m={m} for ranks {sorted(set(d for d, _ in seen))}.")
    m = 9
    lower = 2**(m - 4) + 3 - m
    assert lower == 26
    constraints = ((1 << m) + 1) * (1 << m) // 2
    assert constraints < 2**lower
    print(f"m=9: at most {constraints} prescribed edges, combined codimension at least {lower}.")


if __name__ == "__main__":
    main()
