# The degree obstruction

Test the outputs in this order, stopping at the first applicable condition. The exact totals are:

\begin{center}
\begin{tabular}{lr}
\hline
Condition at the vertex & Count\\\hline
Some $L=11$ & 58\\
A complementary pair occurs & 63\\
Violation of the disjoint-pair rule (4) & 19\\
Remaining & 1\\\hline
\end{tabular}
\end{center}

The remaining family has $L=19$ on five labels and $L=35$ on seven. It actually occurs on $K_6\square K_8$; no attempt is made to rule out this family by itself.

Suppose the graph has odd order. No vertex can be in the complementary case by pp. 8–9, and (4) holds everywhere. Vertices in the first row of the table together have even cardinality, and their total number of incidences with edges having $L=19$ is even by p. 7. Every other vertex has **five** such incidences. The number of these other vertices is even, by handshaking on the edges selected by the symmetric statistic $L=19$. This is a contradiction.

For completeness, small.py supplies the same argument in degrees four and eight, using $d=3,7$ respectively. The numbers of unordered bases are 1 and 288, covered by 1 and 5 representatives. At degree four the only completion is minimal-edge incident; at degree eight there are three such completions and one more with a complementary pair. This independently recovers the smaller exclusions in Majid's Corollary 4.6 and our proposal. The programs verify the conditions at every leaf, not only the number of leaves.

By divisibility on p. 2, a counterexample must therefore have degree $r\ge16$. The rest of the proof is independent of computation.
