"""Test whole graphs independently of local completion."""

from itertools import combinations, product
import mass


def lift(rows):
    r = len(rows) + 1
    g = [set() for _ in range(4 * r)]
    for i, j in product(range(r), repeat=2):
        h = 0 if not i or not j else 1 - ((rows[i - 1] >> (j - 1)) & 1)
        for s in (0, 1):
            u, v = 2 * i + s, 2 * r + 2 * j + (s ^ h)
            g[u].add(v)
            g[v].add(u)
    return g


def cart(*sizes):
    points = list(product(*(range(v) for v in sizes)))
    return [
        {j for j, y in enumerate(points) if sum(a != b for a, b in zip(x, y)) == 1}
        for x in points
    ]


def direct(g):
    # Bit (4.3) of Majid, without the component reformulation.
    if any(len(a & b) % 2 for a, b in combinations(g, 2)):
        return False
    for x, nbhd in enumerate(g):
        for b in set().union(*(g[v] for v in nbhd)):
            U = nbhd & g[b]
            for y, c in product(nbhd, g[b]):
                yc = g[y] & g[c]
                first = None
                for v in U:
                    val = (int(v == y) + (v != c) * (len(yc & g[v]) + (c in nbhd))) % 2
                    if first is None:
                        first = val
                    elif first != val:
                        return False
    return True


def transport(g):
    # Compare all products, independently computing images as path counts mod two.
    near = [sum(1 << i for i in r) for r in g]
    P = {}
    for x, nbhd in enumerate(g):
        for v in nbhd:
            P[x, v] = {
                j: 1 << x if j == v else (near[j] & near[v]) ^ (1 << x) for j in nbhd
            }
    for x, nbhd in enumerate(g):
        seen = {}
        for v in nbhd:
            for b in g[v]:
                values = []
                t = P[v, b]
                for im in P[x, v].values():
                    col = 0
                    while im:
                        col ^= t[(im & -im).bit_length() - 1]
                        im &= im - 1
                    values.append(col)
                if b in seen and seen[b] != values:
                    return False
                seen[b] = values
    return True


def controls():
    data, _ = mass.certified(mass.read())
    for rows in data:
        g = lift(rows)
        assert all(len(nbhd) == 12 for nbhd in g)
        assert transport(g)
    print("Two-step transports on", len(data), "signed lifts: OK")
    for rows in [
        data[0],
        data[-1],
        next(r for r in data if sum(x.bit_count() for x in r) == 55),
    ]:
        assert direct(lift(rows))
    for sizes in [(6, 8), (6, 6, 2, 2), (12, 2), (4, 2)]:
        g = cart(*sizes)
        assert direct(g) and transport(g)
        nbhd = g[0]
        hist = sorted(sum(len(g[v] & g[y]) - 1 for y in nbhd - {v}) for v in nbhd)
        print("clique product", sizes, "L", hist)
    # A malformed minor still has even row/column sums; retain co-Eulerian but lose flatness.
    rows = list(data[0])
    rows[0] ^= 12
    rows[1] ^= 12
    g = lift(rows)
    assert not direct(g) and not transport(g)
    assert all(len(a & b) % 2 == 0 for a, b in combinations(g, 2))
    print("Even-codegree switch rejected by both tests")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    controls()
