"""Reject losses of coverage, duplicates/disguised duplicates and invalid vectors."""

import mass

lines = mass.read()
first = list(map(int, lines[1].split()))


def shift(x):
    return ((x << 1) & 2047) | (x >> 10)


relabeled = " ".join(str(shift(x)) for x in reversed(first))
assert relabeled not in lines
for name, bad in [
    ("missing", lines[:-1]),
    ("repeated", lines + [lines[-1]]),
    ("equivalent", lines + [relabeled]),
    ("even row", ["3 " + " ".join(lines[0].split()[1:])] + lines[1:]),
    ("odd nonorthogonal", ["7 " + " ".join(lines[0].split()[1:])] + lines[1:]),
    ("out of range", ["2048 " + " ".join(lines[0].split()[1:])] + lines[1:]),
    ("short", ["1 2"] + lines[1:]),
]:
    try:
        mass.certified(bad)
    except ValueError:
        print(name, "rejected")
    else:
        raise RuntimeError("accepted malformed certificate")
