"""Check length-nine representatives, their punctures and the extremal count."""
from itertools import combinations
import json
from pathlib import Path


def partners(words, masks):
    pairs = []
    for x in words:
        neighbours = [x ^ mask for mask in masks if x ^ mask in words]
        assert len(neighbours) == 1, (x, neighbours)
        if x < neighbours[0]:
            pairs.append((x, neighbours[0]))
    return pairs


def project(x, position):
    return (x & ((1 << position) - 1)) | ((x >> (position + 1)) << position)


def add_bit(x, position):
    low = (1 << position) - 1
    return (x & low) | ((x & ~low) << 1)


def degree_of_function(values):
    """Return the largest degree with a nonzero unnormalized Walsh coefficient."""
    coeffs = values[:]
    stride = 1
    while stride < len(coeffs):
        for base in range(0, len(coeffs), 2 * stride):
            for k in range(base, base + stride):
                left, right = coeffs[k], coeffs[k + stride]
                coeffs[k], coeffs[k + stride] = left + right, left - right
        stride *= 2
    return max((k.bit_count() for k, c in enumerate(coeffs) if c), default=-1)


def main():
    axes = [1 << j for j in range(9)]
    distance_two = [a ^ b for a, b in combinations(axes, 2)]
    short_axes = [1 << j for j in range(8)]
    short_masks = short_axes + [a ^ b for a, b in combinations(short_axes, 2)]
    roots = json.loads(Path(__file__).with_name("Q9-parity-seeds.json").read_text())
    signatures = set()
    total_markings = 0
    mixed_counts = set()

    for index, row in enumerate(roots, 1):
        words = set(row["words"])
        assert len(words) == 32 and all(0 <= x < 512 and x.bit_count() % 2 == 0 for x in words)
        pairs = partners(words, distance_two)
        assert len(pairs) == 16
        squares = set(words)
        for x, y in pairs:
            squares.update(x ^ bit for bit in axes if (x ^ y) & bit)
        assert len(squares) == 64
        for x in range(512):
            assert sum(x ^ bit in squares for bit in axes) == 1 + (x in squares)

        histogram = []
        for j, bit in enumerate(axes):
            punctured = {project(x, j) for x in words}
            assert len(punctured) == 32
            assert all(x in punctured or any(x ^ b in punctured for b in short_axes) for x in range(256))
            short_pairs = partners(punctured, short_masks)
            type_i = sum((a ^ b).bit_count() == 1 for a, b in short_pairs)
            assert type_i == sum(bool((a ^ b) & bit) for a, b in pairs)
            histogram.append(type_i)

            derivative = []
            for x in range(256):
                v = add_bit(x, j)
                derivative.append(int(v in squares) - int((v ^ bit) in squares))
            assert sum(value != 0 for value in derivative) == 4 * (16 - type_i)
            assert degree_of_function(derivative) <= 3
            if 0 < type_i < 16:
                mixed_counts.add(type_i)

        signature = tuple(sorted(histogram))
        assert signature not in signatures and 16 in signature
        signatures.add(signature)
        total_markings += len(set(signature))
        print(f"Length 9 root {index}: sorted Type I counts {list(signature)}")

    assert total_markings == 10
    assert max(mixed_counts) == 16 - 2**3
    print("Distinguished length-8 covers:", total_markings)
    print("Type I counts for Type C at length 8:", sorted(mixed_counts))
    print("Coordinate derivative support and Walsh degree checked for 36 punctures.")


if __name__ == "__main__":
    main()
