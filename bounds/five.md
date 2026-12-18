# A sharper five-element estimate

Suppose a canonical block has size five. By [the five-element classification](https://github.com/DelicateNorman/pc-90318/blob/9bae3ac8c902dddfd53f0968be74f7cacfa4043f/small-blocks.md), the inner supports on it are all four-subsets or four pairs of a star and the four leaves. In the first case each exterior column takes at most one label of this block, giving $d\ge5(r-5)$.

In the star case, the centre cannot occur in an exterior column together with a leaf, as that pair is itself a support. A nonempty exterior projection on the five labels is therefore a singleton or three leaves. Let $T$ count the columns taking three leaves. Group them by omitted leaf into four groups. Each group has odd size, since the corresponding triple occurs evenly in the whole family, once in an inner column.

Project these $T$ columns **off** the block onto the remaining $r-5$ coordinates. Their Gram matrix has identity diagonal blocks and all-ones off-diagonal blocks. Indeed within a group they already share three labels, so the outside overlap is even; distinct groups share two, so the outside overlap is odd. Each projected column has odd weight.

The kernel consists of vectors constant on each group whose four constants sum to zero. To see this, each row equation equates its one coordinate to the sum over the other groups. Each group has odd size, so for constant values all equations reduce to the same one. Thus
$$
                   T-3\le r-5,\qquad T\le r-2.
$$
Counting the $r-5$ exterior occurrences of the centre and the $r-3$ occurrences of each leaf gives the number of touching columns as
$$
                (r-5)+4(r-3)-2T\ge3r-13 .
$$
At least two further columns miss the block by p. 2. Consequently $d\ge3r-11$ in the star case. Similarly for a block of size three the three inner pairs force $d\ge3(r-3)$ even without counting missed columns.
