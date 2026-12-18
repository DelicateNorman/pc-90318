"""Additional checks on the parity-cut identity using actual graphs."""

from controls import cart, lift
from itertools import combinations
import mass


def check(g):
    labels = g[0]
    r = len(labels)
    # Components on the row side at (0,0): connected by pairs of steps within the neighbourhood.
    blocks = [{v} for v in labels]
    for j in labels:
        s = labels & g[j]
        if s:
            blocks = [p for p in blocks if not p & s] + [
                set().union(*(p for p in blocks if p & s))
            ]
    assert all(len(s) % 2 for s in blocks)
    outside = [
        f & labels for i, f in enumerate(g) if i and i not in labels and f & labels
    ]
    count = minimum = 0
    for k in range(1, len(blocks) + 1, 2):
        for choice in combinations(blocks, k):
            u = set().union(*choice)
            w = [s for s in outside if len(s & u) % 2]
            count += 1
            assert len(w) >= r - 1
            for i in labels:
                result = set()
                for s in w:
                    if i in s:
                        result ^= s
                assert result == ({i} ^ u ^ (labels if i in u else set()))
            if len(w) == r - 1:
                minimum += 1
                assert all(s & t for s, t in combinations(w, 2))
    print(
        "r, blocks, exterior, cuts, tight:",
        r,
        len(blocks),
        len(outside),
        count,
        minimum,
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for shape in [(6, 8), (12, 2), (6, 6, 2, 2), (4, 4, 4, 4)]:
        check(cart(*shape))
    data, _ = mass.certified(mass.read())
    for i in [0, 21, 313]:
        check(lift(data[i]))
