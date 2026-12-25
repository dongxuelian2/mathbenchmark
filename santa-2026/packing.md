# Disjoint two-step neighborhoods of marks

Keep the graph of [selected labels](pins.md) after [removing the first $h$ helper values](prefix.md). Its marks are of two kinds. An old mark belongs to the original set of pins $P_i$. A new one at $x=|t_i\pm e|$ results from deleting an early endpoint $e$ of an edge. We can sometimes ensure that the closed balls of **radius two** around all marks are disjoint. The trade-off is that the stronger conditions may require deleting some labels.

## Finite tests

Use the sets $E,H$ of single early values and joint signed sums defined for [prefix deletion](prefix.md). For $j>0$ write $Z_j$ for the positive magnitudes of signed sums of between one and $j$ distinct retained labels. In each test omit the owners of **all** pins involved from the sums. For a check on two marks use distinct owners. Require the previous short-relation, pin and prefix tests as well.

1. For old pins $v,w$, forbid equality and forbid either $v+w$ or $|v-w|$ in $Z_4$. Skip the pair only if the two pins require each other's targets.
2. For an old pin $v$, forbid $v=|e\pm z|$ for $e\in E$ and $z\in Z_5$.
3. Forbid $H$ from containing a signed sum in magnitude of two to six distinct labels.
4. For each old pin $v$ forbid $2v$ from being the magnitude of a signed sum of two to four distinct labels or of $2a\pm b\pm c$ for three distinct labels. Require this same exclusion for each candidate $v=|t_i\pm e|$ of a new mark.

For the last test on a new mark, take a positive forbidden magnitude $z$ first. If $z$ is even look for $|t_i-z/2|$ and $t_i+z/2$ in $E$. Progressions of old pins can be tested by [congruences](pins.md). An equality witness identifies a conflict on its labels and pin owners. Delete labels to hit the conflicts. An unfinished check contributes no improvement.

## Why these tests work

Along a simple path of length at most four, one endpoint is the other up to sign plus a signed sum of distinct edge labels. Eliminate the endpoints.

- Two old marks violate test 1.
- For two marks of different kinds, include the new mark's owner in the sum. This violates test 2.
- For two new marks, include both owners. The result is a signed sum of two to six distinct labels with magnitude $|e\pm f|$. It cannot be zero by the relation test and is forbidden by test 3 since the two early values coexisted.

The same reasoning handles coincident vertices. Thus different marks must be at distance at least five. Every cycle of length two to four has negative transport sign by the [walk argument](walks.md). At each vertex on such a cycle twice its value is a signed sum of the labels on the cycle. A double edge one step from a mark gives the same relation with an extra term $\pm 2a$ from the connecting edge. Test 4 excludes all these cases at marks.

## Counting the balls

In a connected component of $k\ge3$ vertices, each closed ball of radius two uses at least three vertices. At a mark in the 2-core take two core neighbors and continue one more step from each inside the core. The continuations exist by minimum degree. A collision among the five vertices would force a double edge at distance at most one or a triangle or quadrilateral through the mark. Consequently each core mark uses at least five vertices.

If the nonempty core has $u$ vertices and the component has $a$ marks, at least $b=\max(0,a-(k-u))$ marks belong to the core. Use

$$
3a+2b\le k,\qquad
\#\text{edges}\le M_r(u)+k-u.
$$

A two-vertex component with a core consists of a doubled pair and cannot have a mark. For a tree allow $k-1$ edges and at most $\max(1,\lfloor k/3\rfloor)$ marks including the cases $k=1,2$. Apply the same component maximization and partition recurrence as in [the walk bound](walks.md). Pay for the $h$ deleted helpers separately.

The first pass with these conditions increased the sum of local lower bounds from 43,208 to 43,518. It improved 190 instances, by one step on 75, two steps on 110 and three steps on five. No constructive program is inferred from attaining a graph count.
