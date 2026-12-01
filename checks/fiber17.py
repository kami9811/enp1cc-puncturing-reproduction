"""Build a no-Type-A, no-Type-B extension from two Hamming codes on Q15.
Use only Python's standard library. Coordinates are one-based in the output.
"""
from collections import Counter
from itertools import combinations
from hashlib import sha256
from struct import pack


def gf8_mul(x, y):
    z = 0
    while y:
        if y & 1:
            z ^= x
        y >>= 1
        x <<= 1
        if x & 8:
            x ^= 0b1011
    return z


def label(x):
    u, t = divmod(x, 2)
    inverse = next((v for v in range(1, 8) if gf8_mul(u, v) == 1), 0)
    return 2 * inverse + (t ^ (u == 1))


def syndrome(x, labels):
    val = 0
    while x:
        b = x & -x
        val ^= labels[b.bit_length() - 1]
        x ^= b
    return val


def main():
    N = 17
    h = list(range(1, 16))
    p = [label(i) for i in h]
    assert sorted(h) == sorted(p) and label(1) == 1
    H = {x for x in range(1 << 15) if syndrome(x, h) == 0}
    H2 = {x for x in range(1 << 15) if syndrome(x, p) == 0}
    assert len(H & H2) == 128
    component = {0}
    for i in range(2, 16, 2):
        triple = 1 ^ (1 << (i-1)) ^ (1 << i)
        component |= {x ^ triple for x in component}
    assert len(component) == 128 and component <= H & H2
    center = min(x for x in H if syndrome(x, p) == 1)
    first = {center ^ x for x in component}
    second = {x ^ 1 for x in first}
    assert first <= H and second <= H2 and not first & second
    old = set()
    new = set()
    for x in H | H2:
        for k in range(2):
            on = (x in H if k == x.bit_count() % 2 else x in H2)
            if not on:
                continue
            for r in range(2):
                old.add(x | (k << 15) | (r << 16))
                v = (x | (r << 15) | (k << 16)) if x in first or x in second else (x | (k << 15) | (r << 16))
                new.add(v)
    assert len(old) == len(new) == 8192
    moves = [1 << i for i in range(N)]
    S = {x for x in new if x.bit_count() % 2 == 0}
    for x in range(1 << N):
        assert sum(x ^ m in new for m in moves) == 1 + (x in new)
    masks = [a ^ b for a, b in combinations(moves, 2)]
    freq = Counter()
    for x in S:
        partners = [x ^ mask for mask in masks if x ^ mask in S]
        assert len(partners) == 1
        if x < partners[0]:
            freq[x ^ partners[0]] += 1
    used = [sum(n for mask, n in freq.items() if mask & j) for j in moves]
    assert min(used) > 0 and max(used) < 2048 and sum(used) == 4096
    digest = sha256(b''.join(pack('<I', x) for x in sorted(S))).hexdigest()
    print('H2 column labels:', p)
    print('Representative:', center, 'switched centers per base code:', len(first))
    print('Diamond equation verified at all 131072 vertices. Half size:', len(S))
    print('Type I partner counts per puncture:', used)
    print('A=0, B=0, C=17. SHA256 of sorted even half as little-endian uint32:', digest)


if __name__ == '__main__':
    main()
