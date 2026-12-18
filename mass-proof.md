# Certifying orbit coverage

Run mass.py. It checks the $d$ row weights, their range and every pairwise dot product. For each row set $R$ compute the order of its coordinate stabilizer $G_R$. The algorithm also checks inequivalence between representatives. Here are the details.

**Isomorphism decision.** Choose an ordering of the source rows. Match them bijectively, one at a time, with target rows of the same weight. For each column on either side keep its total weight followed by its pattern on the matched rows. Prune only when these column records have different multisets. Such a test is necessary, and on matching all rows it is sufficient: any bijection between columns with equal records works. The implementation appends a bit by doubling and adding, an injective encoding at each fixed depth. Before this search one may skip a comparison if the multisets of row weights and the multisets of intersections with rows of each weight disagree.

**Stabilizer.** Now match the row set to itself, with the preceding rows already fixed individually. Count the possible images of the next row which admit a completed match, including itself. Multiplying these orbit lengths gives $|G_R|$ by taking successive stabilizers. The final subgroup is trivial since all columns of an invertible matrix are distinct. This counts images, not witnesses for each image.

The sum of $d!/|G_R|$ over the 314 pairwise inequivalent representatives is exactly (5). Thus their disjoint orbits cover everything. There is no assumed bound on the stabilizer of a possible missing example.

The optional generator used weight-four transvections and coloured incidence graphs; the verifier uses neither. Only the supplied representatives and the Python standard library are needed.
