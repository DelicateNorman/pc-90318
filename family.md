# Intersection families

Fix $x$ and use $I=N(x)$ as $r$ labels. For $b\ne x$ form
$$
           S_b=N(b)\cap I.
$$
Keep the nonempty sets as the family $\mathcal F_x$. The index $b$ may itself belong to $I$; we include these indices. The following are elementary consequences of the two tests.

* Each set has even size between 2 and $r-2$, by the pair rule and no twins.
* Distinct indices give disjoint sets or odd intersection, by the triple rule applied to $x,b,b'$. Thus there are no repeats.
* Each label lies in $r-1$ sets. Each pair lies in oddly many and each triple in evenly many: subtract the common neighbour $x$.
* In particular if a two-set belongs to the family, no other member can contain that pair.

Let $B$ be the matrix with columns the members and rows the labels. Then $BB^t=J$ and $\operatorname{rank} B=r-1$. Indeed if the weighted sum of rows with coefficients $c_i$ vanishes, multiply coordinatewise by the indicators of two labels $j,k$ and sum. The pair and triple counts give $c_j+c_k=0$. All rows sum to zero by even column weights. The full columns of $A$ indexed by $I$ likewise have rank $r-1$, since deleting the $x$ entry gives the transpose family with possible zero rows and their sum remains zero.

For an edge $xi$ let $L(x,i)$ count simple undirected four-cycles containing it, with chords allowed. Counting $x,i,b,j,x$,
$$
  L(x,i)=\sum_{S\ni i}(|S|-1)
   =\sum_{j\in I-\{i\}}\big(|N(i)\cap N(j)|-1\big)
   \ge r-1 .                                                    \tag{3}
$$
This is symmetric under exchanging the endpoints. We call equality a **minimal edge**.
