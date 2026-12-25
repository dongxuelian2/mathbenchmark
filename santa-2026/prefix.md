# Removing a whole prefix from the helper graph

The [pin argument](pins.md) can count each early helper as a mark. Here we use the actual set of attainable values to remove those vertices from the graph entirely. Let $k$ bound the total number of distinct helper values. As before, use first occurrences in the unlimited-register relaxation and let $n=|T\setminus S|$.

## Two small sets of integers

Starting with $S$, enumerate all sequences of at most $h$ distinct new results, retaining all earlier values. At every step take two old operands, possibly equal, and apply any legal instruction. Skip a result already present. For the following test, stop without a certificate for this $h$ if any missing target occurs at or before step $h$, or the enumeration reaches its resource limit.

Let $E$ be all new results in these prefixes. Let $H$ consist of all **positive** values $e+f$ and $|e-f|$ where $e,f$ occur **together** as new results in at least one prefix. Include $2e$. The joint restriction matters. The two largest numbers individually attainable in $h$ steps might require incompatible chains of squarings.

Any solution for a nonempty set of missing targets must now begin with at least $h$ helpers. Delete exactly its first $h$ helper vertices from the signed graph for a previously checked nonempty label set $U$. Every retained label must pass the [eight-term test](eight.md) and the original pin conditions. In particular there are no zero signed sums of up to eight distinct labels.

## Checks after deletion

Write $Z_j$ for the positive magnitudes of signed sums of one to $j$ **distinct** labels in $U$. For each original pin $v$ require $v\notin E$. Also check all of the following.

1. $H\cap Z_4$ is empty.
2. $H$ contains no positive $|2a\pm b\pm c|$ with three distinct labels $a,b,c$.
3. No original pin $v$ has $v=|e\pm z|$ with $e\in E$ and $z\in Z_3$ made without the label owning this pin.

For the third check, test fixed pins by looking up $|v-z|$ and $v+z$ in $E$. For a whole progression of division numerators $ta$, group $E$ by residues modulo $t$. Test only the two residues of $\pm z$, checking the resulting numerator in $[2t,L]$ and, when needed, the two exclusions from $F$ in the [progression test](pins.md). The exclusion of pins in $E$ itself uses residue zero. Testing extra numerators only loses possible certificates.

Why do these checks suffice? An original mark cannot lie on an early vertex. Two early endpoints of an additive edge would put its label in $H$. Thus an edge between early and late vertices, labelled $a$, becomes a new mark at a late value $x=|a\pm e|$.

- A double edge incident to this new mark would give $2x=|\pm b\pm c|$. This puts $2e$ among the forbidden combinations in the second check.
- If two new marks coincide or have distance one or two, eliminating the late values puts a signed sum of two to four distinct labels in $\{\pm e\pm f\}$. Its absolute value cannot be zero by the label test. The first check forbids it.
- If a new mark and an old mark have distance at most two, the old pin has the form in the third check. Two old marks keep all their original restrictions.

Consequently **all** the selected labels are still represented by marks or edges on at most $k-h$ vertices. If $F(j)$ bounds their count on $j$ vertices, the resulting necessary condition is

$$
|U|\le F(k-h).
$$

Use the bound from [four-edge paths](eight.md), or the [walk bound](walks.md) when its relation test passed on a superset of $U$. The final instruction lower bound from this test is $n+h+\min\{j:F(j)\ge |U|\}$. The early vertices have been paid for and must not be counted again as marks.

## Enumerating only the witnesses we need

Keep a list of distinct results in the order they first become available. Each takes its first available recipe. Choosing a result skips all earlier unchosen entries permanently on that branch and appends any newly offered results. For an attainable set, always take its first available unchosen member. This cannot get stuck before the set is complete. Some next value in the original construction of the set is available, and its first recipe uses only values already chosen. This also fixes a unique branch for the set.

A witness for membership in $E$ has one designated output. A witness for $H$ has at most two. Take a shortest witness, put it in the order just described and consider the produced non-input values that have no consumers **so far**. Call their number $s$. A further instruction can consume at most two of them and introduces one new value, so it reduces $s$ by at most one. With $j$ instructions left we may prune when

$$
s>j+2.
$$

Such a prefix would force at least one unused final value outside the designated set, contradicting minimality. At depth $h$ the last result need only be paired with the other unused value, if one exists. Pairs first available at an earlier depth have already been recorded. The test for hitting a target also survives this pruning, by taking a shortest witness for the first target.

## Retaining a subset

A failed intersection above gives the labels used in that equality. Keep their indices as a set, including the owner of any original pin. A label set that avoids containing any such conflict passes all the tests. We remove labels until every conflict is hit, and may spend additional search to keep more labels. The check only needs a valid retained set. Optimality of the deletion choice is unnecessary.

In this step $F=S\cup T$ still contains **all** targets. Every missing target still costs one mandatory write. Only the count of equations represented on the smaller graph changes. A larger prefix $h$ can therefore strengthen the lower bound even after sacrificing some equations.
