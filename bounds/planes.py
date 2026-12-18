"""Independent 4-dimensional test of the two-plane step and normal-plane alternatives."""

from itertools import combinations, product
from collections import Counter
from functools import reduce
from operator import xor


if not __debug__:
    raise RuntimeError("enable assertions")


def parallel(p):
    a = next(iter(p))
    return frozenset(x ^ a for x in p)


# Four distinct points form an affine two-plane precisely at xor zero.
space = range(16)
planes = [frozenset(p) for p in combinations(space, 4) if not reduce(xor, p)]
assert len(planes) == 140
normals = set(map(parallel, planes))
assert len(normals) == 35
base = frozenset((0, 1, 2, 3))
trans = frozenset((0, 4, 8, 12))
union = base | trans
assert {p for p in planes if p <= union} == {base, trans}
# For every pair meeting at exactly one point, only they lie in their union.
valid = 0
for a, b in combinations(planes, 2):
    if len(a & b) == 1:
        assert sum(c <= a | b for c in planes) == 2
        valid += 1
print("affine planes", len(planes), "single-point pairs", valid)


def parity(v):
    return v.bit_count() % 2


def affine(mask, b):
    return sum(1 << x for x in space if parity(mask & x) ^ b)


# Verify quadratic moment constraint independently for all Boolean quadratics.
basis = [affine(i, 0) for i in [1, 2, 4, 8]]
mon = [65535] + basis + [a & b for a, b in combinations(basis, 2)]
Q = [0]
for m in mon:
    Q += [t ^ m for t in Q]
assert len(set(Q)) == 2048
for q in Q:
    assert not parity(q)
    assert all(not parity(q & v) for v in basis)


def packed(p):
    return sum(1 << x for x in p)


# Add at most one unit to the union. Exactly one such budget fits.
options = [x for x in range(-1, 16) if (packed(union) ^ (0 if x < 0 else 1 << x)) in Q]
assert options == [0]
H = [int(x in base) + int(x in trans) for x in space]
freq = {
    m: sum(h * (-1) ** parity(m & x) for x, h in enumerate(H)) for m in range(1, 16)
}
assert Counter(freq.values()) == {0: 9, 4: 6}
print(
    "quadratic functions",
    len(Q),
    "extra unit at",
    options[0],
    "nonconstant spectrum",
    dict(Counter(freq.values())),
)

# A plane is determined by two independent normals; a pairwise intersecting
# family not on a common line is contained in a binary 3-space.
n = 0
for a, b, c in combinations(normals, 3):
    if min(len(a & b), len(b & c), len(c & a)) < 2 or len(a & b & c) != 1:
        continue
    hull = {x ^ y for x, y in product(a, b)}
    assert len(hull) == 8 and c <= hull
    assert all(d <= hull for d in normals if all(len(d & g) >= 2 for g in (a, b, c)))
    n += 1
print("triples with pairwise but no common line", n)
