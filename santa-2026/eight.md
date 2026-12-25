# Counting paths of length four

For this refinement, take a [pinned subset](pins.md) and retain only labels having **no nonzero signed relation of length at most eight**, with repetitions allowed. In other words, the retained set $U$ passes the uniqueness test for signed sums of up to four labels after cancellation. Deleting labels preserves the previous pin and early-growth conditions because the operand set $F$ has not changed. The calculation below uses the same marks and degree conventions as [the short-cycle count](cycles.md).

## Geometry of short cycles

There are at most two simple paths of length at most four between any two distinct vertices. Otherwise two of the paths have the same relative sign and their difference gives a forbidden relation. A cycle of length at most eight gives an expression for twice its start vertex as a signed sum of its labels.

Distinct cycles of lengths $r,s$ cannot meet if $r+s\le8$. Nor can disjoint cycles be joined by a path of length $\ell$ if $r+s+2\ell\le8$. Transport twice the value at one end of the joining path to the other and eliminate it using the two cycles. The resulting combination is nonzero because the cycles have distinct edge sets.

Write $A$ for the vertices on double pairs and $a=|A|$. Write $B$ for the other $b=k-a$ vertices. An ordinary vertex is adjacent to at most one doubled vertex, by the distance restriction. Vertices in $A$ have degree at most $b+2$. The sets of vertices on double pairs, triangles and four-cycles are pairwise disjoint, including between cycles of the same type.

An edge leaving a double pair or a triangle is the **only** simple path of length at most four between its endpoints. A second one would give a cycle of length at most five meeting the original cycle. Such edges cannot join two of these short cycles. Relative to the path capacity $k(k-1)$ this saves at least

$$
\sum_{i\in A}(d_i-2)+\sum_{i\ {\rm on\ triangles}}(d_i-2)
$$

units, where $d_i$ denotes degree with multiplicity.

## Counting extensions

Let $P_j$ count unoriented simple paths of length $j$. The first two lengths satisfy

$$
P_1+P_2=\tfrac12\sum_i d_i^2-a.
$$

For $P_3$ first count arbitrary extensions from a middle edge $ij$, using $(d_i-m_{ij})(d_j-m_{ij})$ choices per copy, where $m_{ij}$ is the multiplicity. Subtract three per triangle for coincident outer endpoints.

For $P_4$ start at a middle vertex $i$ with unordered incident edge copies leading to **distinct** neighbors $j,l$. The raw number of extensions of this pair is $(d_j-m_{ij})(d_l-m_{il})$. If $j,l$ are adjacent, we must exclude paths that immediately use the third edge of the triangle at either end. Their number is $d_j+d_l-3$ by inclusion and exclusion. Also exclude coincident outer endpoints, which cost four extensions per four-cycle. No triangle or four-cycle has a doubled vertex.

Combining the two lengths costs $2\sum_{i\ {\rm on\ triangles}}d_i-6c_3+4c_4$ exclusions, with $c_j$ the number of cycles of length $j$. After using the saved capacity on edges leaving triangles, this is just $\sum_{i\ {\rm on\ triangles}}d_i+4c_4$. An upper bound is $\sum_{i\in B,\ d_i\ge2} d_i$ by disjointness.

## Removing the unknown adjacencies

A degree list is enough to lower-bound the **raw** extension counts. Choose an integer cap $z\ge1$ and replace each nonnegative factor $d_i-m_{ij}$ by its minimum with $z$. Set

$$
u_i=\min(z,\max(0,d_i-1)),\qquad v_i=\min(z,\max(0,d_i-2)).
$$

Let $R_i$ be the sum, over edge copies out of $i$, of the capped weights at the **other** endpoint. For $i\in A$ let $\pi(i)$ be its double partner and $\delta_i=u_i-v_i$. The capped raw three-edge count is

$$
\tfrac12\sum_i u_i R_i-\sum_{i\in A}\delta_i v_{\pi(i)}.
$$

The first term counts each edge from both ends with a factor of one half. Correcting the two copies in a double pair replaces the weight $u_i$ with $v_i$. When $z\ge\max_i d_i-1$, all $\delta_i$ on $A$ equal 1, so summing over partners just permutes the terms. In this case set $c_i=v_i$ for $i\in A$. Otherwise set $c_i=z\delta_i$. In either case $\sum_{i\in A}c_i$ bounds the subtracted correction from above.

The capped raw four-edge count is

$$
\tfrac12\left(\sum_i R_i^2-\sum_i d_i u_i^2\right)
  +\sum_{i\in A}(u_i^2-2v_i^2).
$$

Indeed, squaring and subtracting the individual squares gives the pair products at each middle vertex. Two incident copies of a double edge see the smaller weight $v$ at their neighbor, giving the correction $u^2-v^2$ to the square term. The pair formed by these same two copies leads to just one neighbor and must also be removed, costing another $v^2$. Summing over partners preserves this last sum of squares.

There is a lower bound on the total weight entering the vertices,

$$
\sum_i R_i\ge R_*=\max\left(0,\sum_i d_i u_i-2\min\left(a,\sum_i(u_i-v_i)\right)\right).
$$

Each of the $a$ endpoints can lose at most two units from the two copies, and only when its two possible weights differ. Let $H_k(s)$ denote the minimum sum of squares of $k$ nonnegative integers with total $s$, achieved by making them differ by at most one. Applying this to $2R_i+u_i$ gives

$$
4\sum_i(R_i^2+u_i R_i)
\ge H_k(2R_*+\sum_i u_i)-\sum_i u_i^2.
$$

The equal-arm corrections, the savings for edges leaving double pairs and the triangle and four-cycle allowance all combine into a sum over $A$. Define

$$
J_i=u_i^2-2v_i^2-c_i+d_i+(d_i-2).
$$

Here $d_i$ removes doubled endpoints from the sum of degrees of possible triangle and four-cycle vertices. The last term counts edges leaving double pairs. Use $J_*$ equal to the sum of the $a$ smallest such quantities among **all** vertices of degree at least two, computing $c_i$ as if the vertex were a double endpoint. Then a necessary inequality is

$$
\begin{aligned}
4\sum_i d_i^2 - 8a - 8\sum_{d_i\ge2}d_i
&+ H_k(2R_*+\sum_i u_i)-\sum_i u_i^2\\
&-4\sum_i d_i u_i^2+8J_* \le 8k(k-1).
\end{aligned}
$$

## Degree test

For $k=0$ the maximum is zero. Otherwise enumerate nondecreasing degree lists from 0 through $k$ with even sum $2q$ and $\sum_i d_i^2\le2k^2$. Enumerate even $a$ from zero through the number of vertices of degree at least two. Apply the stronger two-step bound $\sum_i d_i^2\le2k(k-1)+2a$. If $a>0$ require the degree cap $b+2$, and require the sum of the $a$ smallest eligible $d_i-2$ to be at most $b$. This last condition follows because each ordinary vertex can touch at most one doubled vertex.

Require the displayed inequality for every cap from 1 through $\max(1,\max_i d_i-1)$. Let $h'$ be the number of marks including early marks. Require $h'\le b$ and $h'+\sum_{i=1}^{h'}d_i\le k$ by separation of marks. Maximize $q+h'$ over surviving lists. The resulting upper bound on the number of selected labels plus early marks is as follows.

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Edges and marks | 0 | 1 | 2 | 4 | 6 | 7 | 9 | 11 | 13 | 15 | 17 | 19 | 21 | 23 | 25 | 27 | 29 | 31 | 33 |
