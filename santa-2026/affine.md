# Counting short paths with exact division

[Open run](s02.md) · [Original pin argument](pins.md) · [Prefix elimination](prefix.md)

A quotient target $t=x/y$ can have many possible numerators. Marking just the numerator gives a long list of possibilities, so two different targets can appear to use the same mark. Retaining $x=ty$ as an edge preserves the relation between the operands. The price is that paths now have slopes other than $\pm1$.

This note gives a separate lower bound that uses only paths of lengths one and two. It can tolerate some paths between marked vertices.

## From a program to a graph

Keep first occurrences of values and forget the register bound. Let $S$ be the starts, $T$ the targets outside $S$, $F=S\cup T$ and $L$ the legal maximum. As in the [prefix test](prefix.md), choose $h$ such that no first target can occur within the first $h$ non-input writes. Enumerate all these prefixes, retaining their individual helper values and coexisting pairs. Set aside those $h$ helpers. A program with $k$ further helpers costs at least $|T|+h+k$.

Choose labels $U\subseteq T$, excluding 1 and targets obtainable from $F$ without themselves. Inspect the actual first production of each label.

- Addition or subtraction on distinct remaining helpers gives an edge with $y=x+t$, $y=x-t$ or $y=t-x$.
- For designated quotient labels, two distinct remaining helpers for exact division give an edge $x=ty$.
- Every other case marks a remaining helper at a constrained point. With one fixed operand, invert the last operation. For doubled or squared operands use the half or integer square root. For a product of two helpers mark the larger factor, enumerating the smaller divisor. For other quotients mark the numerator, including all legal multiples.

Use each label only once. Exclude a label if an old possible mark could be one of the early helpers, or if both ends of a potential edge could occur in the same early prefix. For an edge with just one early endpoint, mark the remaining one by substituting that early value into the equation. When available, retain the compulsory fixed operand or early value with each candidate mark. Disallow mutually dependent target productions and requirements for incompatible early values. Exclude simultaneous marks on the same remaining helper. These exclusions are checked on the selected labels before counting.

## Checking the path hypothesis

For every pair of distinct remaining vertices require **at most two simple paths in total** of lengths one and two, counting parallel edge copies separately. The following is a finite test on $U$ for this requirement.

Orient the endpoints so $x<y$. Compose one or two of the maps

$$
x+t,\quad x-t,\quad t-x,\quad tx,\quad x/t
$$

using distinct labels for a two-step path and allowing the last two maps only on designated labels. Each composition gives a line $cy=ax+b$ with $c>0$. Restrict the input interval by the intermediate and endpoint bounds. Require positive integer values, exact divisions, distinct vertices on each path and no vertex in $F$. These tests may be postponed until evaluating an intersection. A pair of paths sharing a label can coexist only if it denotes the same edge. For distinct two-step paths this requires a common first edge or a common last edge.

Reject the support of compatible coincident lines conservatively. Absent such a coincidence, lines of slopes $+1$ and $-1$ alone cannot give a triple point. For each remaining line intersect it with the nonparallel lines, using exact integer comparisons. Group legal intersections by their input coordinate on that line and check triples of mutually compatible paths. Forbid a set of labels supporting such a triple. Ignoring some restrictions on actual paths can only cause extra rejections. The retained masks passed these tests.

## How many short paths can touch marks?

Each candidate mark has a point and an owner in $U$. Only one candidate per owner can be occupied. List the possible direct edges and two-step paths between distinct candidate points, and whether a mark can touch a doubled edge. Exclude conflicts of label usage. Deduplicate a path between fixed points by its set of edge labels, since the actual graph has only one edge for each such label. Keep at most the two heaviest path weights for each pair by the path hypothesis.

For each possible number $a$ of occupied marks, bound the induced weight three ways.

| Bound | Direct | Two steps between distinct marks | Doubled edge at a mark |
|---|---:|---:|---:|
| $C(a)$ | 1 | 1 | 0 |
| $W(a)$ | 2 | 1 | 1 |
| $E(a)$ | 1 | 0 | 0 |

Choose an order by repeatedly removing a point of smallest remaining weighted degree. Charge each pair to its earlier point. For one point take the maximum possible charge to each later owner, then the largest $j-1$ of these numbers and the point's own doubled-edge allowance. Let the maximum over points be $P(j)$. The first occupied point among $j$ pays at most $P(j)$. Thus $B(j-1)+P(j)$ is a valid upper bound when $B(0)=0$. Also sum the largest $j$ per-owner maxima of the unrestricted outgoing loads. Use the smaller of these two bounds recursively. Isolated points have zero load. The order affects the tightness only.

## Necessary integer inequalities

Write $b=|U|-a$ for the edge count, $p$ for the number of parallel pairs, $m$ for the sum of degrees on marks, $u$ for the edges joining two marks, and $D$ for the number of owners that could touch a doubled edge. The path hypothesis makes parallel pairs vertex-disjoint. Otherwise two such pairs would give four paths between their other endpoints. Hence

$$
2p\le\min(b,k-a+\min(a,D)),\qquad
0\le u\le E(a),\quad 2u\le m,\quad b-m+u\ge0.
$$

The total number of short simple paths is

$$
b+\sum_v\binom{d_v}{2}-2p
=\tfrac12\sum_v d_v^2-2p.
$$

A parallel pair contributes an invalid return at each of its two ends, explaining the subtraction. With both endpoints marked use $C(a)$ in place of the unrestricted count $a(a-1)$.

For a second count set $x_v$ equal to the indicator of a mark at $v$ plus the number of incident edges to marked vertices, with multiplicity. In $\sum_v\binom{x_v}{2}$ each direct edge between marks contributes twice, a two-step path contributes once and a return contributes one per doubled incidence at a mark. This is at most $W(a)$. The sums of $x_v$ on marked and unmarked vertices are $a+2u$ and $m-2u$, respectively.

Let $H(q,s)$ be the minimum sum of squares of $q$ nonnegative integers of sum $s$. For $s=qt+r$ it is $qt^2+(2t+1)r$. Set $H(0,0)=0$ and $H(0,s)=+\infty$ for $s>0$. Balancing the two vertex groups separately gives

$$
H(a,m)+H(k-a,2b-m)
\le 2[k(k-1)-a(a-1)+C(a)]+4p,
$$

$$
H(a,a+2u)+H(k-a,m-2u)\le a+m+2W(a).
$$

Enumerate the small integer counts, giving $p$ its greatest permitted value. The first feasible $k$ is a lower bound, since every actual program has to pass. Rebuilding the tests from the puzzle integers on the 195 retained instances gave 1,859,099 path descriptions and 128,674 candidate contacts. This raised the sum of bounds by 536 after the [cyclic core test](kernel.md) and the small exact searches.
