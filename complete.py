"""Local completion and the degree-12 obstruction. No isomorphism packages."""

from collections import Counter
from hashlib import sha256
from itertools import combinations
import mass

pc = int.bit_count


def ok(a, b):
    return not a & b or pc(a & b) % 2 == 1


def solutions(basis):
    N = len(basis)
    mark = 1 << N
    labels = range(N + 1)
    first = tuple(x | mark for x in basis)
    budget = sum(pc(x) - 2 for x in first)
    allowed = [
        x
        for x in range(1, mark)
        if pc(x) % 2 == 0 and pc(x) - 2 <= budget and all(ok(x, y) for y in first)
    ]

    def choose(pool, count, left):
        if count == 0:
            yield ()
            return
        for i, x in enumerate(pool):
            if len(pool) - i < count or pc(x) - 2 > left:
                break
            other = [y for y in pool[i + 1 :] if ok(x, y)]
            for tail in choose(other, count - 1, left - (pc(x) - 2)):
                yield (x,) + tail

    def visit(rows, pool):
        lists = [[] for i in labels]
        need = [N] * len(labels)
        left = [budget] * len(labels)
        for x in rows:
            for j in labels:
                if x >> j & 1:
                    need[j] -= 1
                    left[j] -= pc(x) - 2
        if min(need) < 0 or min(left) < 0:
            return
        if not any(need):
            yield tuple(sorted(rows))
            return
        live = []
        for x in pool:
            js = [j for j in labels if x >> j & 1]
            if all(need[j] and left[j] >= pc(x) - 2 for j in js):
                live.append(x)
                for j in js:
                    lists[j].append(x)
        j = min((i for i in labels if need[i]), key=lambda i: len(lists[i]) - need[i])
        if len(lists[j]) < need[j]:
            return
        remainder = [x for x in live if not (x >> j & 1)]
        for batch in choose(lists[j], need[j], left[j]):
            yield from visit(
                rows + batch, [x for x in remainder if all(ok(x, y) for y in batch)]
            )

    yield from visit(first, sorted(allowed, key=pc))


def classify(rows, N=mass.N):
    full = (2 << N) - 1
    labels = range(N + 1)
    # Check every complete leaf redundantly.
    mass.require(len(rows) == len(set(rows)))
    mass.require(all(0 < x < full and pc(x) % 2 == 0 for x in rows))
    mass.require(all(ok(x, y) for x, y in combinations(rows, 2)))
    L = []
    for j in labels:
        star = [x for x in rows if x >> j & 1]
        mass.require(len(star) == N)
        L.append(sum(pc(x) - 1 for x in star))
    mass.require(L[-1] == max(L))
    if min(L) == N:
        return "minimal"
    if any(full ^ x in rows for x in rows):
        return "complement"
    thin = [x for x in rows if pc(x) == 2]
    for x, y in combinations(rows, 2):
        if not x & y:
            continue
        inside = [z for z in thin if not z & ~(x | y)]
        if any(not a & b for a, b in combinations(inside, 2)):
            return "disjoint pairs"
    mass.require(N == 11 and L.count(19) % 2 == 1)
    return ("remaining", tuple(sorted(L)))


def all_data():
    bases, total = mass.certified(mass.read())
    print(len(bases), "basis representatives covering", total, "unordered bases")
    leaves = [(i, fam) for i, r in enumerate(bases) for fam in solutions(r)]
    mass.require(len(leaves) == len(set(leaves)))
    print(
        len(leaves),
        "marked completions",
        sha256(repr(sorted(leaves)).encode()).hexdigest(),
    )
    for k, n in Counter(classify(f) for i, f in leaves).items():
        print(k, n)
    return leaves


if __name__ == "__main__":
    all_data()
