"""Compare the full C++ output with the batch-based Python proof and exact statistics."""

import sys
from itertools import combinations
import complete
from mass import require


def audit(rows):
    for k, parity in [(1, 1), (2, 1), (3, 0)]:
        for combo in combinations(range(12), k):
            mask = sum(1 << j for j in combo)
            n = sum(a & mask == mask for a in rows)
            require(n % 2 == parity)
    # Reconstruct rooted edge scores by the alternative pair formula.
    alt = [
        sum(
            sum(1 for a in rows if (a >> i) & (a >> j) & 1) for j in range(12) if i != j
        )
        for i in range(12)
    ]
    require(
        alt == [sum(x.bit_count() - 1 for x in rows if x >> i & 1) for i in range(12)]
    )


if __name__ == "__main__":
    other = []
    for row in sys.stdin:
        i, *sets = map(int, row.split())
        other.append((i, tuple(sorted(sets))))
    require(sorted(other) == sorted(complete.all_data()))
    for _, rows in other:
        audit(rows)
    print("Lists identical; singles, pairs, triples and both edge formulas verified.")
