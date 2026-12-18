# Small blocks require many exterior vertices

Assume $r\ge16$ and $d\le30$ in odd order. No block can have size three or five.

**Size three.** The active component in (2) has the three pairs as its column supports. An exterior column touching the block can take only one point, since a pair cannot be contained. Each point needs $r-1-2=r-3$ exterior incidences. Thus $d\ge3(r-3)\ge39$.

**Size five.** The following classification also appears in [the Lean project's local models](https://github.com/truth-mines/flat-coeulerian-graphs/blob/2be2ec453d90f9e22e77e57380ae07693d59bc02/FlatCoEulerianGraphs/LocalModels.lean). Inner supports in the block are pairs or four-sets; all five are distinct and intersect pairwise oddly. If there are no pairs they are all five four-sets. If there are pairs, these form a star or a triangle, since they must intersect pairwise. A four-set must omit a point common to all pairs. A triangle is therefore impossible. One pair permits at most two four-sets, and two or more pairs permit at most one. Thus there must be all four pairs of a star and the four leaves as the remaining support.

In the all-four-sets case an exterior column can take only a singleton from this block. A triple or the whole block would intersect a four-set positively and evenly, and nonzero even sizes are excluded by p. 16. Thus $d\ge5(r-5)\ge55$.

In the star case the centre needs $r-5$ exterior incidences and can never occur there with a leaf. Each leaf needs $r-3$ exterior incidences; at most three leaves can occur at once. Thus the number of exterior columns touching this block is at least
$$
           (r-5)+\left\lceil 4(r-3)/3\right\rceil\ge29.
$$
With $d\le30$ the block misses at most one column. Missing none contradicts p. 17 and missing one contradicts p. 16. This finishes both cases.
