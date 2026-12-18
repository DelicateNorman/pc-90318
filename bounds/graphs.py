"""Test cut ranks and Boolean degrees on even-order controls at one vertex."""

from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import controls  # noqa: E402


def row_rank(rows):
    rows = set(rows) - {0}
    pivots = 0
    while rows:
        b = max(rows)
        rows = {min(x, x ^ b) for x in rows} - {0}
        pivots += 1
    return pivots


def check(g):
    labels = g[0]
    r = len(labels)
    pending = set(labels)
    block = {}
    p = 0
    while pending:
        stack = [pending.pop()]
        while stack:
            i = stack.pop()
            block[i] = 1 << p
            for j in labels & g[i]:
                for k in pending & g[j]:
                    pending.remove(k)
                    stack.append(k)
        p += 1
    assert not p % 2
    outside = [
        g[j] & labels for j in set().union(*(g[i] for i in labels)) - labels - {0}
    ]
    tags = [sum({block[i] for i in f}) for f in outside]
    disjoint = [
        sum(1 << i for i, g in enumerate(outside) if not f & g) for f in outside
    ]
    values = []
    for z in range(1 << (p - 2)):
        q = z if z.bit_count() % 2 else z | (1 << (p - 1))
        B = sum(1 << i for i, t in enumerate(tags) if (q & t).bit_count() % 2)
        rows = [B & x for i, x in enumerate(disjoint) if B >> i & 1]
        excess = B.bit_count() - r + 1
        assert excess == row_rank(rows) and excess % 4 == 0
        values.append(excess // 4)
    # Mobius transform the actual truth table over F2.
    a = [x % 2 for x in values]
    for j in range(p - 2):
        b = 1 << j
        for k in range(len(a)):
            if k & b:
                a[k] ^= a[k ^ b]
    assert all(not x or k.bit_count() <= 2 for k, x in enumerate(a))
    deg = max((i.bit_count() for i, x in enumerate(a) if x), default=-1)
    print(
        r,
        p,
        len(outside),
        "deg",
        deg,
        "H histogram",
        dict(sorted(Counter(values).items())),
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for sizes in [
        (6, 8),
        (12, 2),
        (6, 6, 2, 2),
        (4, 4, 4, 4),
        (4, 4, 4, 2, 2, 2),
        (6, 4, 4, 2, 2, 2),
        (6, 4, 4, 4, 2, 2),
    ]:
        check(controls.cart(*sizes))
    bases, _ = controls.mass.certified(controls.mass.read())
    for i in [0, 21, 313]:
        check(controls.lift(bases[i]))
