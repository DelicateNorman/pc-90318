"""Optional proposal generator. Only mass.py is used to certify coverage."""

from itertools import combinations
from collections import deque
import pynauty as na

pc = int.bit_count


def cert(rows, n):
    g = na.Graph(
        n + len(rows),
        vertex_coloring=[set(range(n)), set(range(n, n + len(rows)))],
        adjacency_dict={
            n + i: [j for j in range(n) if x >> j & 1] for i, x in enumerate(rows)
        },
    )
    return na.certificate(g)


def allbases(n):
    start = tuple(1 << i for i in range(n))
    found = {cert(start, n)}
    todo = deque([start])
    trans = [sum(1 << i for i in z) for z in combinations(range(n), 4)]
    while todo:
        rows = todo.popleft()
        yield rows
        for z in trans:
            b = tuple(sorted(x ^ z if pc(x & z) & 1 else x for x in rows))
            c = cert(b, n)
            if c not in found:
                found.add(c)
                todo.append(b)


if __name__ == "__main__":
    for r in allbases(11):
        print(*r)
