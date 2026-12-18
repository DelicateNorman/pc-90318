"""Independently include degrees 4 and 8 in the certificate."""

from collections import Counter
import complete
import mass

for size, lines in [
    (3, ["1 2 4"]),
    (
        7,
        [
            "1 2 4 8 16 32 64",
            "7 11 13 14 16 32 64",
            "7 11 19 35 61 62 64",
            "14 49 81 97 118 122 124",
            "31 47 55 59 61 62 64",
        ],
    ),
]:
    bases, total = mass.certified(lines, size)
    cnt = Counter(
        complete.classify(f, size) for r in bases for f in complete.solutions(r)
    )
    print(size + 1, "regular:", total, "unordered bases,", dict(cnt))
