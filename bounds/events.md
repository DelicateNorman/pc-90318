# Selection functions and disjoint pairs

The affine space $\mathcal A$ has dimension $p-2$. For a column $v$ write $\ell_v$ for its selection bit, i.e. the parity of the intersection of its footprint with the list of blocks. By a direction we mean the linear part of this function. Functions with the same direction are equal or opposite; opposite functions correspond to complementary footprints and thus disjoint supports. Indeed the single-block cuts recover the footprint.

The directions span the dual of the translation space of $\mathcal A$. A translation annihilated by all directions is an even block list whose union pairs to zero with every column of $V$. Its indicator is constant by (1), representing the zero translation.

A disjoint pair witnesses a nontight cut exactly where both selection bits equal one. Call the nonempty events of this form **witnesses**. Their union is $\{H>0\}$ by (3). Each is an affine hyperplane or has codimension two. By the normal space of an event we mean the space of linear forms constant on it.

We first dispose of $p=4$. With no full footprint, each exterior column touches exactly two blocks. For blocks $P,Q$ of sizes $a,b$ restrict the columns of footprint $\{P,Q\}$ to these blocks, giving matrices $Y,Z$. Then
$$
              YY^t=I_a,\quad ZZ^t=I_b,\quad YZ^t=J .
$$
For the first identity apply (1) to the single-block cut $Q$ and restrict to $P$; likewise for the second. The third follows from the pair counts. The intersection of the row spans has dimension at most one: pairing with rows of $Y$ is injective on their span and has image of dimension one on the span of $Z$. Thus this footprint has at least $a+b-1$ columns. Summing gives $d\ge3r-6>2r+2$.

From now on $p\ge6$, so at least four independent directions occur.
