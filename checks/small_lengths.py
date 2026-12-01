"""Check the shortest ENP1CC without a Type A puncture."""
from itertools import combinations
from pathlib import Path
import json


def verify(dimension, reps):
    counts = []
    for code in reps:
        pairs = [a ^ b for a, b in combinations(code, 2) if bin(a ^ b).count("1") == 2]
        assert len(pairs) * 2 == len(code)
        counts.append(sum(all(d & (1 << k) for d in pairs) for k in range(dimension)))
    print("extension length", dimension, "input codes", len(counts),
          "set of numbers of type A coordinates", sorted(set(counts)))
    assert min(counts) > 0


def main():
    for n in [2, 4]:
        half_size = (1 << n) // n
        def covers(code):
            balls = {x ^ e for x in code for e in [0] + [1 << i for i in range(n)]}
            return len(balls) == 1 << n
        codes = [[x | ((bin(x).count("1") % 2) << n) for x in c]
                 for c in combinations(range(1 << n), half_size) if covers(c)]
        verify(n + 1, codes)
    table = json.loads((Path(__file__).resolve().parent / "Q9-parity-seeds.json").read_text())
    verify(9, [row["words"] for row in table])


if __name__ == "__main__":
    main()
