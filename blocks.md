# Odd blocks on the neighbourhood

Here we rederive structural facts used in the [Lean project on flat co-Eulerian graphs](https://github.com/truth-mines/flat-coeulerian-graphs/blob/2be2ec453d90f9e22e77e57380ae07693d59bc02/FlatCoEulerianGraphs/MainTheorems.lean). Work on the original graph. In the p. 3 construction **with $w=x$**, partition $I=N(x)$ into row blocks $P$ from the active components and singleton blocks from isolated rows. Let $p$ be the number of blocks. All sizes are odd, so $p$ is even. The column support of any nonzero inner column ($b\in I$) is contained in one block and has even size.

Let $D$ be the vertices at graph distance exactly two from $x$, $d=|D|$. Their sets $S_b$ will be called exterior columns. They meet each block in zero or an **odd** number of labels.

To prove this, take a nontrivial block and its square component matrix $C$, and restrict an exterior column to it, obtaining a vector $z$. Every coordinate of $C^t z$ indicates nonempty intersection with the corresponding inner column: positive intersections are odd. Thus at any row $i$ with $z_i=1$, $(CC^tz)_i$ is the degree of that row modulo two, namely zero. But $CC^t=I+J$ gives $1+|z|$ there. Singletons need no argument.

We say a column touches a block if the intersection is nonempty. Every exterior column touches a positive even number of blocks. Each block is touched by oddly many exterior columns: each row has $r-1$ occurrences and inner columns contribute evenly to its block total. Any two different blocks are touched together oddly often, by summing the pair counts across them. Likewise any three different blocks are touched together evenly often, by summing triple counts. In these last two sums no inner column contributes.

Thus a block cannot be missed by just one exterior column. That column touches some other block, whose odd total would then differ by one from the odd joint count.
