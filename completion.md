# Completing the families

Run complete.py. Append bit $d$ to each row on a line as the marked label. This gives all sets containing the mark. Let
$$
                 K=L(x,i)-d=\sum_{S\ni i}(|S|-2).
$$
Its value is known from the line. Every label must occur exactly $d$ times and must receive total charge at most $K$, where a set charges $|S|-2$ to each of its labels.

**Pool.** Begin with every nonempty even subset of the unmarked labels compatible with the initial members. Compatibility means disjointness or odd intersection. A subset of charge exceeding $K$ is unnecessary. Repeated sets are impossible since a set would meet itself positively and evenly.

**Recursion.** Compute the outstanding occurrence counts and charge budgets. Discard negative states. Remove any choice that would exceed a count or budget, and abort if there are fewer choices for a deficient label than the number it needs. If all counts are full, output the sorted family.

Otherwise choose a deficient label, using fewest spare choices to speed up the search. Choose its entire remaining list in increasing pool order, enforcing mutual compatibility and the budget of that label. Commit that list. Remove all other choices containing the label and all choices incompatible with anything just committed. Recurse.

Every completion determines a unique list at this step. The charge test in the list generator may break at the first excessive charge because the pool is sorted by cardinality and filtering preserves order. All pruning rules are necessary conditions. This proves that no possible marked family is lost. The computation only needs a superset of the graph-realizable families.

There are 141 outputs, counting separately the completions for the chosen marked row representatives. These are neither counts of graphs nor counts of unmarked isomorphism classes. A separate C++ search that adds one member at a time yields the same sorted list including the representative index.
