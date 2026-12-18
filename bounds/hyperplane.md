# Could a whole hyperplane be tight?

Suppose all cuts in an affine hyperplane $L\subset\mathcal A$ are tight. Group the columns whose selection functions are nonconstant on $L$ by the direction of their restriction to $L$. These directions span a space of dimension $p-3$, so there are at least $p-3$ groups. Split each group into $A,B$ by its two possible opposite functions on $L$. In each cut on $L$, one side is selected and the other omitted.

There are no $K$ links (off-diagonal ones) across two different groups: any two such columns are selected together somewhere on $L$, since different nonzero directions over the binary field are independent. Nor are there links within a side, or from a group to any column selected everywhere on $L$.

Fix a group. For a cut on $L$ selecting $A$, (4) therefore shows
$$
                C^t C=I_B,\qquad C=K[A,B] .
$$
Indeed for columns of $B$ the only possible nonzero rows within the selected set are in $A$, and $K[B,B]=I_B$ by the opposite choice of cut. Interchanging sides gives $CC^t=I_A$. In particular the two sides have the same size $m$. Neither is empty and every column of $C$ has weight at least three by p. 4. Hence $m\ge4$: at $m=3$ all such columns would coincide.

The two sides here are defined by restriction to $L$. Members of one side need not have the same selection function on the whole space. We next exploit the two possible extensions. Columns constant on $L$ are not required to satisfy any additional condition.
