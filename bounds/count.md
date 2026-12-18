# Too few columns

Every occurring direction belongs to one of two disjoint normal planes by pp. 8 and 10. There are at most six such nonzero directions. Fix one, represented by a linear form $a$ in the coordinates on p. 10. There are two possible selection functions, $a$ and $1+a$. On the one event whose normal space contains $a$, just one of these functions equals one. The opposite function vanishes there, and it cannot be involved in the other event since it is nonconstant on it.

Thus the latter sign, which never witnesses, occurs at most once. As on p. 8, choose a tight cut omitting it. Its columns can be disjoint only from columns of the opposite sign, and two of them would have the same restriction in (4).

To bound the other multiplicity take uniform averages against $(-1)^{a(z)}$. Put $m_0,m_1$ for the counts of functions $a,1+a$. All functions with different nonzero directions average to zero against this character, so
$$
        \left|\mathbb E\,H(z)(-1)^{a(z)}\right|
                 =\frac{|m_0-m_1|}{8}.
$$
Here $w$ is the sum of selection bits and $H=(w-r+1)/4$. By (5) the absolute average is $1/4$: the character is constant on one event of density one quarter and balanced on the other. Hence the two multiplicities differ by two. Since one is at most one, their sum is at most four.

We obtain $d\le6\cdot4=24$. But the average width is $d/2\ge r-1\ge15$. This contradiction completes the proof of the main lemma.
