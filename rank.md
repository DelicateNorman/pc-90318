# Two earlier bounds in matrix form

**All-touching obstruction.** If some block is touched by all exterior columns, $n$ is even. Indeed $d$ is then odd by p. 16. There cannot be a vertex $w$ at distance three. Otherwise an active component for $x,w$ exists along a shortest path. Each of its columns is indexed by a neighbour of $w$ meeting $I$, hence lies at distance two from $x$. Each column pairs to one with the chosen block, contradicting the zero sum of the odd number of columns. Connectedness now gives $n=1+r+d$ even.

In particular $p=2$ forces even order, since a positive even number of touched blocks is required. Thus $p\ge4$ in odd order.

**Rank.** Let $C=A[I,I]$. It has rank $r-p$ by (2): each active square has rank its order minus one by even margins, and each isolated row contributes zero. Reordering rows and columns independently suffices. The full columns on $I$ have rank $r-1$ by p. 4. Restricting their span to the $I$ coordinates therefore has kernel dimension $p-1$. The entire column space restricts with rank $r-1$ by symmetry, whence
$$
         \operatorname{rank} A\ge r+p-2,\qquad
               n\ge 2(r+p-2)+1\quad\text{in odd order}.         \tag{6}
$$
The latter follows from $A^2=0$. In particular $n\ge2r+5$.

These results correspond to the all-touching, two-block and rank bounds of [BipartiteBlocks](https://github.com/truth-mines/flat-coeulerian-graphs/blob/2be2ec453d90f9e22e77e57380ae07693d59bc02/FlatCoEulerianGraphs/BipartiteBlocks.lean) and [RankBounds](https://github.com/truth-mines/flat-coeulerian-graphs/blob/2be2ec453d90f9e22e77e57380ae07693d59bc02/FlatCoEulerianGraphs/RankBounds.lean). We have used the statements and checked the arguments needed here directly; we make no claim to have rebuilt the formalization.
