# A complementary pair

Suppose at some $x$ the family contains a set $S$ and its complement $\bar S$ in $I$. Work in the component over $x$ of the bipartite double cover: replace every vertex by two parity copies and cross the parity at each edge. The tests persist, as the two-step and triple counts within a side are unchanged and the other comparisons are empty. The family at $x$ is unchanged. This component covers $G$ with one or two sheets.

Use the distance layers from the chosen copy of $x$. Layer one is $I$, layer two consists of the $f=|\mathcal F_x|$ indices, and let $W$ be layer three. Every other family member meets **both** $S$ and $\bar S$ oddly: containment in one would give positive even intersection.

For $w\in W$, each nontrivial component of the p. 3 incidence matrix for $x,w$ must contain one of the two complementary columns. Otherwise all its oddly many columns pair to one with $S$, contradicting their zero sum. It cannot contain both, since the columns of a component meet. In fact $w$ cannot be adjacent to both complementary indices even in separate components: any further column of either component would touch both. Each nontrivial component has at least three columns by its positive even row weights and odd size.

Thus each $w$ has exactly one active component and sees exactly one of the two indices. Counting their neighbours outside $I$ gives
$$
                       |W|=(r-|S|)+(r-|\bar S|)=r .
$$
Each $w$ sees at most $r-1$ vertices of layer two, since its active component is odd. Counting edges between the two layers gives
$$
          rf-r(r-1)=r(f-r+1)\le r(r-1).
$$
Hence $f\le2r-2$.
