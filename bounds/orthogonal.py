"""Check the hyperplane step on orthogonal binary matrices of small sizes."""

from collections import Counter

if not __debug__:
    raise RuntimeError("enable assertions")


pc = int.bit_count


def bases(n):
    def build(rows, allowed):
        if len(rows) == n:
            yield rows
            return
        for i, x in enumerate(allowed):
            rest = [z for z in allowed[i + 1 :] if not pc(x & z) % 2]
            if len(rest) + len(rows) + 1 >= n:
                yield from build(rows + (x,), rest)

    return build((), [x for x in range(1 << n) if pc(x) >= 3 and pc(x) % 2])


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            k = row.bit_length()
            if k not in pivots:
                pivots[k] = row
                break
            row ^= pivots[k]
    return len(pivots)


def check(rows):
    n = len(rows)
    full = (1 << n) - 1
    hist = Counter()
    # Subset S of first side selected off hyperplane. For each member
    # of T omitted on the other side the S x T block must be all ones.
    for s in range(1 << n):
        # For row i in S, any omitted column needs 1. For i outside S,
        # any selected column needs 1 on the complementary outside cut.
        mask = full
        forced = 0
        for i, row in enumerate(rows):
            if s >> i & 1:
                mask &= row
            else:
                forced |= full ^ row
        if forced & ~mask:
            continue
        free = mask ^ forced
        u = free
        while True:
            t = u | forced
            q = rank([r & ~t for i, r in enumerate(rows) if s >> i & 1])
            z = rank([r & t for i, r in enumerate(rows) if not s >> i & 1])
            assert q >= pc(s) - 1 and z >= n - pc(s) - 1 and q + z >= n - 2
            hist[q + z] += 1
            if u == 0:
                break
            u = (u - 1) & free
    return hist


if __name__ == "__main__":
    for n in range(1, 8):
        num = 0
        counts = Counter()
        for r in bases(n):
            counts += check(r)
            num += 1
        print(
            n,
            num,
            "unordered no-unit bases; sum of two ranks",
            dict(sorted(counts.items())),
        )
