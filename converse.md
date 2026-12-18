# Why every such lift works

Conversely, start with any binary orthogonal $O$ of size $r-1$ and form $H$ as on p. 10. Rows and columns of $O$ have odd weight, so $M=O+J$ has even margins and
$$
                    MM^t=M^tM=I+J .
$$
The normalized matrix rule is unchanged under choosing any other row $p$ and column $q$ to be the zero row and column. In fact the new entries are
$$
       H'_{ij}=H_{ij}+H_{pj}+H_{iq}+H_{pq}.
$$
The differences of rows from row $p$ still have even weight. Two distinct such differences with indices different from $p$ have dot product one by expanding, including if the old zero row is involved. Adding constant rows does not change these dot products since $r$ and the weights are even. The same holds for columns.

Every pair on the same side from different indices has even codegree, since differences of sign rows or columns have even weight. Opposite members of one pair have no common neighbour. The graph is connected: the nonzero minor rows have even weights at least two (they pair oddly with others) and at most $r-2$. Thus either vertex over the first left index sees a common neighbour with both members of each other left pair.

Check (1) with endpoints on opposite sides, the only possibility for a three-step walk. Renormalize at their indices. For adjacent endpoints the two selected bits agree. Any two other distinct row neighbours share an odd number of columns in the neighbourhood incidence matrix: that part has rows given by the complement of the minor, with an extra initial one, and its minor is orthogonal. Equivalently this gives the triple rule for three neighbours of the first endpoint including the last one. For nonadjacent endpoints the bits differ, and the matrix is the minor $M'$ with an isolated initial row and column, so (2) holds. Thus the lift passes both tests and contains complementary members. This is a construction up to isomorphism, not a uniqueness statement about its matrix.
