"""Certify complete coverage of the unordered orthonormal bases in odd dimension."""

from itertools import combinations
from collections import defaultdict
from math import factorial, prod
from pathlib import Path

N = 11
pc = int.bit_count


def require(test):
    if not test:
        raise ValueError("basis certificate failed")


def signature(r):
    return tuple(
        sorted((pc(x), tuple(sorted((pc(y), pc(x & y)) for y in r))) for x in r)
    )


def column_counts(r):
    return tuple(sum(x >> j & 1 for x in r) for j in range(len(r)))


def compatible(a, b):
    return sorted(a) == sorted(b)


def extend(cols, x):
    return tuple(2 * c + ((x >> j) & 1) for j, c in enumerate(cols))


def prefixes(r):
    prefix = [column_counts(r)]
    for x in r:
        prefix.append(extend(prefix[-1], x))
    return prefix


def iso(source, targets, patterns, depth, cols):
    """Ordered source row prefix already assigned. Can we extend it?"""
    if not targets:
        return True
    for y in targets:
        if pc(y) != pc(source[depth]):
            continue
        more = extend(cols, y)
        if compatible(more, patterns[depth + 1]) and iso(
            source, targets - {y}, patterns, depth + 1, more
        ):
            return True
    return False


def stabilizer(r):
    patterns = prefixes(r)
    size = 1
    for i, x in enumerate(r):
        # Images of x under symmetries fixing all earlier rows.
        count = 1
        suffix = set(r[i:])
        for y in r[i + 1 :]:
            if pc(y) != pc(x):
                continue
            more = extend(patterns[i], y)
            if compatible(more, patterns[i + 1]) and iso(
                r, suffix - {y}, patterns, i + 1, more
            ):
                count += 1
        size *= count
    return size


def certified(lines, width=N):
    data = []
    groups = defaultdict(list)
    total = 0
    for line in lines:
        r = list(map(int, line.split()))
        require(len(r) == width and all(0 < x < 1 << width and pc(x) % 2 for x in r))
        require(all(not pc(x & y) % 2 for x, y in combinations(r, 2)))
        # Rarer weights first, a heuristic that does not affect exhaustiveness.
        freq = [pc(x) for x in r]
        r.sort(key=lambda x: freq.count(pc(x)))
        key = signature(r)
        for old in groups[key]:
            require(not iso(r, set(old), prefixes(r), 0, column_counts(old)))
        groups[key].append(r)
        data.append(tuple(sorted(r)))
        size = stabilizer(r)
        q, rem = divmod(factorial(width), size)
        require(rem == 0)
        total += q
    group = prod(2 ** (2 * i - 1) * (4**i - 1) for i in range(1, (width + 1) // 2))
    require(total * factorial(width) == group)
    return data, total


def read():
    return Path(__file__).with_name("bases.txt").read_text().splitlines()


if __name__ == "__main__":
    data, total = certified(read())
    print("basis representatives", len(data), "unordered bases", total)
