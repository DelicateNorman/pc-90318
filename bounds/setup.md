# Data used from the first paper

Fix a counterexample, of degree $r\ge16$ divisible by four. It is a connected odd-order flat co-Eulerian graph in the minimal calculus. Work over $\mathbb F_2$ except in cardinality and averaging statements. Use $\mathbf1$ for all ones and $J$ for an all-ones matrix.

At a vertex $x$ label the $r$ neighbours. For $b\ne x$ take all nonempty supports $S_b=N(x)\cap N(b)$. They have positive even size; no two coincide or are complementary. Two distinct supports are disjoint or meet oddly. Each label occurs $r-1$ times, each pair oddly and each triple evenly. See [pp. 4 and 8–9](https://github.com/DelicateNorman/pc-90318/blob/9bae3ac8c902dddfd53f0968be74f7cacfa4043f/proof.pdf).

Following [the canonical local blocks](https://github.com/truth-mines/flat-coeulerian-graphs/blob/2be2ec453d90f9e22e77e57380ae07693d59bc02/FlatCoEulerianGraphs/BipartiteBlocks.lean), form the adjacency matrix between two copies of $N(x)$. Take the row sets of its connected components, including singleton isolated rows, as blocks. There are an even number $p\ge4$ of blocks of odd size. Each inner column ($b\in N(x)$) lies within one block and has even size. The $d$ remaining, exterior columns are indexed by the vertices at distance two. Write $V$ for their incidence matrix.

An exterior column takes zero or an odd number of labels from each block. Its **footprint** is the positive even-size set of blocks it touches. The number of exterior columns touching a prescribed block, pair of blocks or triple of blocks is respectively odd, odd or even, counting columns touching additional blocks too. See [pp. 16–17](https://github.com/DelicateNorman/pc-90318/blob/9bae3ac8c902dddfd53f0968be74f7cacfa4043f/proof.pdf) for proofs and the rank bound $n\ge2(r+p-2)+1$.

No two blocks together meet all exterior columns. Otherwise count touches of a third block by inclusion-exclusion with the first two. Its odd count would equal the sum of two odd pair counts minus an even triple count. Nor can a block miss exactly one column: use any other block touched by the missed column.
