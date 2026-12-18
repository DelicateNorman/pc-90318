# Closing the fourth layer

The row span of $B$ on p. 4 has dimension $r-1$. The restricted dot product has rank one since $BB^t=J$, so its radical has dimension $r-2$. This radical is contained in the orthogonal complement of the row span. Hence $f\ge2r-3$. Also $f$ is even: summing intersections of all columns with $S$ gives $|S|(r-1)$, while the parity of the sum is that of $f-2$. Consequently $f=2r-2$.

Equality on p. 8 forces each $w$ to see $r-1$ columns on $r-1$ active rows, omitting exactly one label $i\in I$. Its neighbours in layer two are **all** the indices with $i$ absent, since $f-(r-1)=r-1$. The omitted label identifies $w$: two such vertices omitting the same label would share at least $r-1$ neighbours, hence $r$ by even codegree, contradicting the no-twins property. Write $w_i$ for the resulting bijection.

For distinct $i,j$, the number of indices omitting both is
$$
       f-2(r-1)+|\{b:i,j\in S_b\}|,
$$
which is odd. Thus $w_i$ and $w_j$ must share their unique remaining neighbour. There is just one vertex in layer four and all its neighbours are in $W$. The component has size
$$
                   1+r+(2r-2)+r+1=4r .
$$
In particular $n$ is either $4r$ or $2r$ and is even.

This argument uses only one complementary pair. The full family of such graphs can be described without enumeration, as follows.
