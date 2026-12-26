# An integer bound for the cyclic part of the helper graph

[Open run](s02.md) · [Signed walks](walks.md) · [Mark separation](packing.md)

Start with the hypotheses of the signed walk bound. Each selected target is either a mark or a signed edge between two distinct helpers. Parallel edges are possible. The label test excludes a nonzero signed relation of mass at most $2r$, with coefficients of magnitude at most two and squared length at most $4r-4$. Only relations satisfying all three restrictions will be used here.

Prune the leaves from a connected component. In a nonempty core write $u$ for its order, $m$ for its edge count and $e=m-u$ for the excess. The walk bound uses the degree distribution. For small positive excess we can also use the topology, even when the original graph is large.

## A finite reduction

Suppress all degree-two paths and give each surviving edge the length of the path it replaced. Replace each vertex of degree greater than three by a tree of cubic vertices with the same incident half-edges. Edges inside that tree have length zero and preserve the transported value. This construction leaves the excess unchanged. The result is a connected cubic multigraph with $2e$ vertices and $3e$ edges, possibly with loops. The sum of its integer lengths is $m$.

Each edge transports a value by an affine function of slope $+1$ or $-1$. The product of slopes around a cycle is independent of the starting point and orientation. Changing the local sign convention at vertices makes a spanning tree positive. Only $e+1$ sign choices on chords remain, giving $2^{e+1}$ assignments.

The following constraints on the lengths are necessary.

1. Every simple cycle has length at least two. Artificial zero edges form a forest. A cycle with just one real edge would require a loop at an original helper.
2. Every positive cycle has length at least $2r+1$. Closing the transport gives a relation with one coefficient of magnitude one per real edge. Distinct real edges have different labels.
3. Consider two vertex-disjoint cycles of lengths $a,b$ with a simple joining path of length $p$ meeting them only at its ends. Then
   $a+b+2p\ge 2r+1$.
   This follows from the second constraint if either cycle is positive. For two negative cycles, each closed transport specifies twice the value at its attachment point. Eliminate those two values by transporting along the joining path. The relation uses the two cycles once and the path twice. Their real edge supports are disjoint even if contracting zero edges identifies the attachment points. At mass at most $2r$ its squared length would be $a+b+4p\le4r-4$ since $a+b\ge4$.
4. Consequently $a+b+p\ge r+3$ by adding $a+b\ge4$ to the third inequality and rounding up.

These constraints are deliberately necessary only. A putative length assignment need not realize any legal assignment of integers to the helpers.

## Reproducing the finite bound

For excess one the possibilities are three parallel edges and two loops joined by a bridge. Generate the next level in two ways.

- Subdivide two edges and join the new vertices. Allow two subdivisions of one edge.
- Subdivide one edge and attach a new vertex with a loop by a bridge.

To see completeness, remove a non-loop edge on a cycle and suppress both of its now degree-two endpoints. Connectivity is preserved. If every non-loop edge is a bridge, remove a pendant loop and its stem, and suppress the resulting degree-two vertex. These inverse operations suffice above excess one. Identify isomorphic multigraphs only by exact relabeling. This gives 2, 5, 17, 71 and 388 possibilities for excesses one through five.

For each graph enumerate the signs and the simple cycles and joining paths. To certify $\sum_i \ell_i\ge B$, it suffices to rule out total length $B-1$. A shorter nonnegative integer vector can be padded to that total without violating any length inequality. For inequalities $A\ell\ge b$, any nonnegative **integer** row $w$ gives the test

$$
w b > (B-1)\max_i (wA)_i.
$$

When this holds the proposed total is impossible. A linear relaxation suggests weights, but the comparison uses exact integers. Otherwise branch on $\ell_i\le j$ or $\ell_i\ge j+1$. In the fixed-total slice the former is $\sum_{s\ne i}\ell_s\ge B-1-j$. Both children must be excluded. A timeout cannot certify a cell.

The thresholds below passed all **301,664** graph, radius and sign checks. Each entry is a proven lower bound on $m$, with no requirement that it be attainable.

| $e$ \ $r$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
| 2 | 11 | 12 | 14 | 15 | 17 | 18 | 20 | 21 | 23 | 24 | 26 |
| 3 | 14 | 16 | 18 | 20 | 23 | 24 | 27 | 28 | 31 | 32 | 35 |
| 4 | 17 | 20 | 23 | 25 | 28 | 30 | 33 | 35 | 39 | 40 | 44 |
| 5 | 19 | 23 | 27 | 30 | 33 | 36 | 39 | 42 | 45 | 48 | 52 |

One may stop at the first impossible excess for a fixed order bound. From any larger excess, repeatedly delete a non-bridge edge and prune new leaves. This decreases the excess by one without increasing the order or introducing any forbidden relation. The minimum-edge test and the balanced-degree entropy bound can only get harder at smaller orders with the same excess. For the entropy bound, the geometric-mean estimate grows as the average degree grows, and $u^2/(u+e)$ decreases with decreasing $u$.

## Restoring the marks

Use $d=1$ for separation at least three, or $d=2$ for the stronger [radius-two hypotheses](packing.md). In a connected component with $k$ vertices and a nonempty core of size $u$, give weight one to each core vertex and two to every other vertex. The closed $d$-balls of marked vertices are disjoint. Each ball uses at least $d+1$ vertices and weight at least $2d+1$.

For a core mark this follows from the core paths in the separation argument. A noncore mark has weight two itself. At radius one it has a neighbor. At radius two a ball with at least two noncore vertices needs only three vertices in total. If the mark is the sole noncore vertex of its ball, its neighbor is in the core and has two distinct core neighbors, since a parallel pair one step from a mark was excluded. This gives weight at least five.

The number of marks is thus at most

$$
\min\left(\left\lfloor\frac{k}{d+1}\right\rfloor,
          \left\lfloor\frac{2k-u}{2d+1}\right\rfloor\right).
$$

There are $k+e$ edges after restoring leaves. For a tree use $k-1$ edges and at most $\max(1,\lfloor k/(d+1)\rfloor)$ marks, allowing small components. Maximize the label count over possible core sizes, then over component partitions as in the walk bound. With the retained masks and prefix hypotheses from [s01](s01.md), this calculation raised the sum of lower bounds by 103 on 102 puzzles before taking maxima with the other methods.
