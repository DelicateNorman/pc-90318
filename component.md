# Odd square components

Recall the matrix argument in Majid's Proposition 4.3. For **nonadjacent** $x,w$ (including $x=w$), draw adjacency between two disjoint copies of $N(x)$ and $N(w)$. Write $C$ for the rectangular incidence matrix. In each component containing an edge, the restriction $D$ satisfies
$$
             DD^t=I+J,\qquad D^tD=I+J,                         \tag{2}
$$
where $J$ denotes an all-ones matrix of the appropriate size. Both dimensions are equal and odd.

In fact, every row and column has even weight by the pair rule: e.g. a column vertex $b\in N(w)$ cannot be $x$. Fix this $b$, and use $c=w$ in (1). As $v$ goes through the rows incident to $b$, the expression at each $y\in N(x)$ is $(I+CC^t)_{vy}$. Consequently the rows of $I+CC^t$ agree along any connected component. The diagonal is one. This gives the first equation, and reversal gives the other. Since the row and column sums vanish, multiplying by the all-ones vector gives odd dimensions. The rank of $D$ is at least either dimension minus one and at most each minus one. Thus the two dimensions agree.

Conversely these equations on the nontrivial components suffice for (1) at nonadjacent endpoints, by the same row argument. At adjacent endpoints $x,w$, the triple and pair rules suffice. Indeed $w\in N(x)\cap N(b)$; if $y=w$ the bit is one everywhere, and if $y\ne w$ it is zero everywhere, including at any coincident intermediate, by direct substitution.

For an active component, distinct row vertices have a common column and distinct column vertices have a common row. Also its columns, as full vectors on $N(x)$, sum to zero. These support consequences will be used in addition to parity.
