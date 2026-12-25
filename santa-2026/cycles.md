# Sharper counts from short cycles

Both the [six-term test](paths.md) and the [finite-pin test](pins.md) forbid a nontrivial signed combination of full edges that eliminates the helper variables and uses at most six terms with multiplicities. In the first case this follows after row deletion. In the second case the subset has been checked directly. The following degree calculation improves both bounds under precisely this hypothesis.

## How short cycles restrict each other

Count parallel edges separately. Write $k$ for the number of vertices, $q$ for the number of edges and $p$ for the number of double pairs. A cycle of length at most six cannot cancel its start variable after one traversal. If it did, the signed sum of its edge labels would be a forbidden relation. Consequently it gives a formula for **twice** the value of its start vertex.

This observation has three consequences.

1. Two distinct cycles meeting at a vertex must have total length greater than six. Equate the two expressions for twice that vertex. The combination is nonzero because the edge sets differ. Thus triangles are vertex-disjoint. No triangle or four-cycle meets a double pair.
2. Two distinct double pairs cannot be joined by an edge. The two expressions of length two and twice the joining edge would eliminate both endpoints in six terms.
3. An ordinary neighbor $w$ of a doubled vertex $v$ contributes only one short path for the pair $v,w$. The direct edge is unique, and a second simple path of length two or three would give a triangle or four-cycle meeting the double pair.

Split the vertices into $A$, the $2p$ endpoints of double pairs, and $B$, the $b=k-2p$ others. Write $a_i$ for the degrees in $A$ and $b_j$ for those in $B$. Degrees count copies. Let

$$
e=\sum_i(a_i-2),\qquad w=\frac{\sum_j b_j-e}{2}.
$$

These count edges between $A$ and $B$ and edges internal to $B$, respectively. A vertex of $B$ can meet at most one endpoint of any double pair. Thus $2\le a_i\le b+2$, $0\le b_j\le b-1+p$, $e\le bp$, and $0\le w\le\binom b2$.

Fix a double pair $u,v$ and omit the two copies of its edge. The neighborhoods reached in one or two steps from the two endpoints are disjoint trees out to that depth, in the sense that the non-backtracking paths of lengths one and two all have distinct endpoints outside the pair. Two paths from the same endpoint to the same vertex would yield a cycle of length at most four meeting the pair. If paths from opposite endpoints met, one could prepend either copy of the double edge to one of them. This would give three simple paths of length at most three between the other endpoint and the meeting vertex. A path through the opposite endpoint is excluded already by the triangle restriction.

In particular the degrees of the ordinary neighbors of the pair sum to at most $k-2$. Over all pairs the sum is at most $p(k-2)$. A lower bound is the sum of the $e$ smallest entries in the multiset containing $\min(b_j,p)$ copies of each $b_j$. Reject a sequence if there are too few entries or if this lower bound is too large.

## Counting the paths

Let $d$ range over all degrees. Write $c$ for the number of triangles. They use three distinct internal edges and three ordinary vertices of degree at least two, so

$$
c\le c_*=\left\lfloor\frac{\min(w,|\{j:b_j\ge2\}|)}{3}\right\rfloor.
$$

The number of simple paths of lengths one to three, up to reversal, is exactly

$$
q+\sum_d\binom d2-2p+
\sum_{uv\ {\rm edge\ copies}}(d_u-m_{uv})(d_v-m_{uv})-3c.
$$

Here $m_{uv}$ is the multiplicity of the middle edge. The last subtraction removes the three extensions around each triangle whose outer vertices coincide. These are all such extensions since a triangle cannot touch a doubled vertex. At most two paths join each unordered pair, and the $e$ pairs in consequence 3 lose one each. This bounds the display by $k(k-1)-e$.

To bound the product sum from below, pair the values $a_i-2$ in opposite sorted order. Twice the sum of these products is a lower bound for the double edges by rearrangement. Each pair must have sum at most $b$ since it cannot share an ordinary neighbor. If pairing opposite extremes fails that sum cap, no pairing can pass. Indeed the largest value must fit with some partner, and exchanging its partner with the smallest value preserves feasibility.

For the simple edges use a second list. Include $a_i-2$ copies of $a_i-1$ and $b_j$ copies of $b_j-1$. Pair opposite extremes again. Allowing any pairing here only decreases the minimum, even if some pairs violate adjacency constraints.

## Finite maximization

For each $p$ from zero through $\lfloor k/2\rfloor$, enumerate the two nondecreasing degree lists of the specified lengths and ranges. Require even total degree $2q$ and the two-step inequality $\sum_d d^2\le2k(k-1)+4p$. Apply the tests above, using $c_*$ in place of $c$ and the two product lower bounds. For the marked case, take the largest $h'$ such that $h'\le b$ and

$$
h'+\sum_{j=1}^{h'} b_j\le k.
$$

Marks avoid double edges, and their closed neighborhoods are disjoint. Using the smallest degrees relaxes the choice of marked vertices. The table gives the maximum $q$ and the maximum $q+h'$ separately. A degree sequence passing all tests still need not correspond to any graph.

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Edges | 0 | 0 | 2 | 3 | 4 | 6 | 7 | 9 | 11 | 13 | 15 | 17 | 19 | 21 | 23 | 25 | 27 | 30 |
| Edges and marks | 0 | 1 | 2 | 4 | 6 | 7 | 9 | 11 | 13 | 15 | 17 | 20 | 22 | 24 | 27 | 29 | 32 | 34 |

In the six-term valuation test replace the earlier edge or marked bound with the corresponding row. In the finite-pin test use the second row for both ordinary pins and any extra marks certified by early growth.
