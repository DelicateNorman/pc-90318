# A bound from odd cuts

Let $V$ consist of the $d$ exterior columns, and call the set of blocks touched by a column its footprint. Take the union of any odd number of blocks with indicator $u$. Retain the columns pairing to one with $u$ and call this submatrix $W$. Thus we are testing whether the footprint meets the chosen list of blocks oddly.

With $\mathbf1$ denoting an all-ones vector,
$$
              WW^t=I+u\mathbf1^t+\mathbf1u^t .                 \tag{7}
$$
Indeed the entry $i,j$ is the sum over $k$ in the chosen union of the counts of $i,j,k$ together in columns. No inner column contributes to the sum, since it has even weight on the union. On the diagonal we obtain the parity of the union size using the odd pair and single counts, hence one. Off the diagonal only $k=i$ or $k=j$ can contribute since distinct triples occur evenly. This proves (7).

The kernel of the right side is precisely the span of $\mathbf1,u$: both are killed and every kernel vector belongs to this span. Moreover $W^t\mathbf1=0$ and $W^t u=\mathbf1$ on the selected columns. There is at least one such column by (7). Consequently
$$
       \operatorname{rank}W=r-1,\qquad \#\text{columns of }W\ge r-1.
$$
If the count equals $r-1$, all selected columns pair to one with each other off the diagonal. Indeed $W\mathbf1=WW^tu=\mathbf1$ by (7), and multiplying (7) by $W$ gives $W(W^t W)=W(I+J)$. Now use injectivity.

Choose a uniform random odd list of blocks. A nonempty proper footprint is retained with probability $1/2$, by toggling two blocks, one in it and one outside. A full footprint is always retained. Thus **if $d<2r-2$ there is a full footprint**. We next include equality for odd-order graphs.
