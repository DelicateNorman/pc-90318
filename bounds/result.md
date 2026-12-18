# Parity cuts and the 53-vertex bound

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 18 December 2026 / [PC-90318](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90318)

**Theorem.** Any counterexample to [Majid's Conjecture 4.7](https://arxiv.org/pdf/2611.39915v1#page=15) has at least **53 vertices**. This improves 49 in our [first paper](https://github.com/DelicateNorman/pc-90318/blob/9bae3ac8c902dddfd53f0968be74f7cacfa4043f/proof.pdf). We retain its degree bound $r\ge16$. The improvement here is analytic.

**Main lemma.** At any vertex of an odd-order counterexample, let $d$ be the number of vertices at distance two. Unless one of them touches every canonical block of the neighbourhood,
$$
                            d\ge 2r+3.
$$
In particular the graph then has at least $3r+5$ vertices, using odd order. This is a conditional bound, not a claim that a column touching all blocks is impossible in every degree.

The central observation is that the columns selected by any tight parity cut ($w=r-1$) distinguish **all** exterior columns. The cuts that are not tight are the union of affine events witnessed by pairs of disjoint supports. If $d$ is too small, those events leave either a whole hyperplane of tight cuts or just a few possible selection functions. The first alternative demands too much matrix rank, the second too few columns.

We prove the main lemma on pp. 2–11. A separate bound for blocks of size five and a count at small order finish the proof on pp. 12–13. Programs included with this note check intermediate deductions but are not needed for this extension. The finite certificate for the degree bound is in the first paper.
