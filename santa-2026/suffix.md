# Exhausting the last four helpers

[Open run](s02.md) · [Canonical helper sets](exact.md) · [First-write equations](math.md)

An upper bound of $m$ instructions and $n$ missing targets give a decision problem. Can the targets be obtained using **at most** $m-n-1$ distinct non-input, non-target values? Even with unlimited storage a negative answer proves optimality, once a valid $m$-step register program has been replayed.

Here are eight completed negative decisions. The prefix length is the helper budget minus four. Counts in the fourth column are the number of canonical sets at that length, before the accelerated suffix decision. The closure counts are calls to the full arithmetic check in the recorded runs. Early bounds and graph tests take place outside that check.

| Puzzle | Missing targets | Helper budget ruled out | Prefixes | Closure checks | Optimum |
|---|---:|---:|---:|---:|---:|
| 149 | 6 | 9 | 3,609,564 | 8,249,230 | 16 |
| 212 | 7 | 11 | 211,362,611 | 465,036,495 | 19 |
| 289 | 7 | 10 | 10,416,292 | 6,484,847 | 18 |
| 399 | 11 | 9 | 6,480,182 | 85,162,841 | 21 |
| 409 | 9 | 11 | 4,182,871,107 | 9,761,470,869 | 21 |
| 882 | 12 | 10 | 630,760,298 | 2,728,404,492 | 23 |
| 901 | 6 | 10 | 100,159,086 | 487,104,280 | 17 |
| 971 | 6 | 10 | 359,734,974 | 857,077,511 | 17 |

## A target can pay only once

Close reachable targets after every chronological helper choice. At a branch order all new helper candidates and forbid the earlier ones after choosing an entry. Given a possible continuation, its earliest currently available member can always be moved to the front. This enumerates each reachable helper set once. Check completion even if the budget has not been spent.

For the last few choices the space of legal integers is small enough to index potential target writes. For any such instruction collect the set of target values among its operands and result. At the first production of the result, it must be the **latest** member of that set. Thus a given support can pay for at most one new target. Reversing an equation does not give a second payment.

Classify a potential first write by its distinct helper operands.

- With no helper, charge a fixed target support at most once.
- With one helper $x$, the write either hits a target directly or needs another target first. Store a mask of direct targets and a list of possible two-target supports. Include using $x$ twice.
- With two distinct helpers, draw an edge carrying the target label. A pair can be listed directly by splitting a sum, translating a difference, factoring a product or enumerating multiples for a quotient. Keep only legal integers. For these instances there were at most two different labels on a pair.

Allowing unreachable operands overestimates the number of possible first writes, which is safe for pruning. For a fixed selected set, unite direct target masks, add the counts of mixed supports and the fixed allowance, and move incident edges to the one-helper lists of the remaining vertices. For an actual accepting decision run the full closure from the starts.

When all fixed supports consist of two targets, join their endpoints into classes. The first target ever produced within each class cannot be justified by a relation internal to that class. It suffices to demand one external first write per class, discounting internal explanations for that write. This is another relaxation.

## A small graph controls the suffix

With $r\le4$ places left, first handle the possible sets on which distinct pair labels outnumber vertices. On three vertices such a set must contain a parallel pair. On four it must contain a parallel pair or a triangle, since a simple triangle-free graph has at most four edges. Grow from those seeds and count distinct labels. Include smaller exceptional sets and their possible extensions. For four vertices a disconnected graph with more than four labels already needs an exceptional smaller part. This gives a finite exceptional list.

Outside that list every remaining subset carries at most as many distinct pair labels as vertices. Call a value heavy when its current one-helper allowance is at least two. Branch on its **membership** even when it cannot yet be computed. This permits sorting heavy candidates and excluding earlier alternatives without prescribing their execution times. Recompute the allowances after adding a member. A selected value can help in the final check only when it is actually produced. The all-light branch must also be explored.

In the light case, take one actual explanation for each charged first hit. A helper has at most one mark. Choose at most one edge of each charged target color. Write $v\le r$ for the number of helpers used. Each connected component has at most one cycle because every subset has at most as many chosen edges as vertices. If $a$ vertices are unmarked and $c$ components are trees, there are $v-a$ marks and $v-c$ edges. A demand of $D$ still-uncovered targets implies

$$
a+c\le 2v-D.
$$

This restricts the very small graphs to inspect. For example, if $D=2v$ all components must be cyclic and every vertex must be marked. At deficit one a tree can occur only if every vertex is marked. If a cycle of length $h$ occurs at deficit $\delta$, its edges and its possible marks must offer at least $2h-\delta$ distinct fresh colors. Count parallel pairs as cycles of length two. These restrictions only screen branches. Surviving membership choices still have to pass exact forward reachability.

The variants use different parts of this argument. An alternative check on 289 and 399 used ranks over the two-element field. Order targets by first appearance. The row for a first hit has a one at its head and can contain other targets only earlier in this order. These rows are triangular with full rank. Upper bounds on rank therefore give an independent rejection test.

## Checks

For 409 the first-choice partition had 15 branches. Their prefix counts agreed individually with a separate enumeration. Its suffix graph had 21 possible doubles, 148 triangles and 1,090 four-cycles. The search counted every branch before accepting the negative decision. The cycle implementation also agreed with direct small-instance enumeration on 980,242 supported decisions. These regression checks support the implementation. The proof for each row depends on the completed traversal for that row.

The unrestricted lower bound uses only completed exclusions. A shorter graph in a fixed library, a time-limited search, or a failure to find a register schedule cannot establish global optimality.
