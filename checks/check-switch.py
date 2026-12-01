"""Check the two-swap covering step with an explicit length-16 Type B example."""
from collections import Counter
from itertools import combinations
from functools import reduce
from operator import xor


def basis(words):
    pivots = {}
    for v in words:
        while v:
            p = v.bit_length() - 1
            if p not in pivots:
                pivots[p] = v
                break
            v ^= pivots[p]
    return pivots.values()


def span(vectors):
    space = {0}
    for v in vectors:
        space |= {x ^ v for x in space}
    return space


def swap(x, i, j):
    return x ^ ((1 << i) | (1 << j)) if ((x >> i) ^ (x >> j)) & 1 else x


def main():
    m, n = 4, 16
    labels = range(1, n)
    unit = {v: 1 << (v - 1) for v in labels}
    hamming = {x for x in range(1 << (n - 1)) if not reduce(xor, (v for v in labels if x & unit[v]), 0)}
    generators = {i: [unit[i] | unit[j] | unit[i ^ j] for j in labels if i != j] for i in labels}
    R12 = span(basis(generators[1] + generators[2]))
    R13 = span(basis(generators[1] + generators[3]))
    assert R12 == R13 and R12 <= hamming and len(R12) * 2 == len(hamming)
    containers = (R12, hamming - R12)
    covered, projected, counts = set(), set(), Counter()
    a, b, r = n - 1, n, 3
    for group, i, j in zip(containers, (1, 1), (2, 3)):
        for c in group:
            pair = [c | (v << a) | ((v ^ (bin(c).count('1') % 2)) << b) for v in (0, 1)]
            first, second = [swap(swap(x, a, i - 1), b, j - 1) for x in pair]
            counts[first ^ second] += 1
            vertices = {x ^ (1 << k) for x in (first, second) for k in range(n + 1)}
            assert len(vertices) == 2 * n and not vertices & covered
            covered |= vertices
            for x in (first, second):
                projected.add((x & ((1 << r) - 1)) | ((x >> (r + 1)) << r))
    assert len(covered) == 1 << n and len(projected) == (1 << n) // n
    assert all(bin(x).count('1') % 2 for x in covered)
    degree = Counter(sum(x ^ (1 << k) ^ (1 << j) in projected for k, j in combinations(range(n), 2)) for x in projected)
    assert degree == Counter({1: len(projected)})
    assert all(not any(x ^ (1 << j) in projected for j in range(n)) for x in projected)
    print('Hamming centers', len(hamming), 'two disjoint switch regions', list(map(len, containers)))
    print('partner supports (bit mask, number of pairs)', dict(counts))
    print('even-extended pairs cover', len(covered), 'odd vertices', 'punctured Type B words', len(projected))
    print('punctured partners per word', dict(degree))


if __name__ == '__main__':
    main()
