# Bounding the number of helpers by counting walks

The [pin test](pins.md) gives a set $U$ of labels. Each contributes a signed edge on two helper values or one mark. We can also include $h$ certified early marks. The following argument bounds $|U|+h$ on a graph with $k$ vertices, independently of any search for a program.

## A condition that can be checked on the labels

Let $r\ge3$ be an integer. For the column $t$ of selected labels, require that there is no nonzero integer row $c$ with

$$
ct=0,\qquad \|c\|_\infty\le2,\qquad \|c\|_1\le2r.
$$

We only need to check rows with $\|c\|_2^2\le4r-4$. In a signed cycle the coefficients have magnitude one. In a relation from two cycles the coefficients have magnitude one on both cycles and two on the joining path. The cycles together have at least four edges, since a loop is excluded and a double pair is a cycle of length two. This proves the squared length cutoff for the relations used below. Call this restricted test $R_r$.

## Why two consecutive lengths matter

Never traverse the very same edge copy backwards on the next step. Between any fixed **ordered** pair of vertices, even equal ones, there are at most **two** such walks of lengths $r-1$ and $r$ **combined**.

To prove this, transporting a value along a path has the form $x\mapsto \pm x+b$, where $b$ is a signed sum of edge labels. Any simple cycle of length at most $2r$ must have sign $-1$. Otherwise transport around it cancels the starting value, violating $R_r$.

Traverse one walk and then return along the reverse of a second. Their union is connected, and the resulting closed walk has length at most $2r$. Every bridge of the union has to be traversed at least twice.

- Three internally disjoint paths between two vertices give a cycle of positive sign by pairing two paths of the same sign.
- In the absence of such a triple, any two simple cycles are edge-disjoint and meet at most at a single vertex. Indeed, a path departing a cycle and returning at a different vertex gives such a triple with the two arcs of the cycle.
- If two cycles meet, each gives a formula for twice the value at the common vertex. Equating them violates $R_r$. If all cycles are disjoint, choose a closest pair. The joining path uses only bridges. Eliminate twice the value at one endpoint using the two formulas and twice the transport along the path. Its coefficient mass is at most the length of the closed walk.

Thus the union of **any two** walks in question has at most one cycle. For two distinct simple paths in such a union, the common tails cancel after matching endpoint signs. Only the single cycle remains, and its sign must be negative. Hence the two paths have different signs. There are at most two simple paths.

If a walk repeats a vertex, it already contains a cycle. The union argument also applies to this walk paired with itself. Its edges consist of that cycle and the two tree routes to the cycle, which may overlap. Any other walk with these endpoints stays in these edges. Leaving through a tree and returning would force an immediate reversal somewhere, and an additional cycle is forbidden. With distinct attachment points there are two directions around the cycle. For each direction the possible lengths differ by multiples of the cycle length, at least two. With the same attachment point there can be a direct tree route. Any walk using the cycle is at least two steps longer than that route. This proves the assertion for both consecutive lengths together.

## Entropy of the surviving graph

In one connected component, delete vertices of degree one until either a tree has been removed or a nonempty core of minimum degree at least two remains. Use $u$ vertices, $m$ edges and degrees $d_i$ in this core. Start with a uniform directed edge copy. At each step choose uniformly among continuations that avoid immediate reversal. Each directed edge remains uniform because all its possible predecessors enter its tail and each has the same transition probability.

Put

$$
X=\left(\prod_i(d_i-1)^{d_i}\right)^{1/(2m)}.
$$

The entropy of a length-$j$ walk is $\log(2m)+(j-1)\log X$ by the chain rule. A distribution on $N$ objects has entropy at most $\log N$. Thus there are at least $2m X^{j-1}$ such walks. Apply the two-length bound across all $u^2$ ordered pairs to get

$$
mX^{r-2}(1+X)\le u^2.
$$

The function $d\log(d-1)$ is convex for $d\ge2$, with second derivative $(d-2)/(d-1)^2$. At fixed $m,u$ the smallest product is attained by degrees differing by at most one. For $2m=du+a$, use $(d-1)^{d(u-a)}d^{(d+1)a}$ under the radical. Round the root **down** to a multiple of $2^{-18}$ by integer comparisons. This relaxation is nondecreasing in $m$. The largest surviving $m$ gives a bound $M_r(u)$.

## Restoring leaves and marks

Consider a connected component with $k$ vertices, core size $u$ and $x=k-u$ pruned vertices. In the nonempty-core case it has at most $M_r(u)+x$ edges. Suppose there are $a$ marks. Their closed neighborhoods are disjoint by the pin test. Each uses at least two vertices and a mark inside the core uses at least three since it cannot meet a doubled edge. At least $b=\max(0,a-x)$ marks are inside the core. Require

$$
2a+b\le k.
$$

For a tree use $k-1$ edges and at most $\max(1,\lfloor k/2\rfloor)$ marks. This includes isolated vertices. Maximize edges plus marks over the tree case and $2\le u\le k$. Call this bound $J_r(k)$. Set $F_r(0)=0$ and

$$
F_r(k)=\max_{1\le j\le k}\left(J_r(j)+F_r(k-j)\right).
$$

The necessary condition is $|U|+h\le F_r(k)$. Taking the first $k$ that passes and adding the number of missing targets gives a lower bound. All tests may be reused on a subset of the labels with the same pin conditions.

## Exact checks on the puzzle integers

Use the rows of $[I\mid 16t]$ and the integer change of basis check from [the Gram argument](math.md). A candidate relation gives a row combination of squared length at most $4r-4$ whose last coordinate is zero. In this experiment $r\le14$. To check the whole ball, write $w_i>0$ for the squared lengths of the orthogonalized rows and $\mu_{ji}$ for the projection coefficients. All are rational and can be obtained by fraction-free elimination. The squared length in the new coordinates $z$ is

$$
\sum_i w_i\left(z_i+\sum_{j>i}z_j\mu_{ji}\right)^2.
$$

Enumerate integer $z_i$ from last to first. For the known suffix, bound the center $\sum_{j>i}z_j\mu_{ji}$ by an interval using both adjacent multiples of $2^{-24}$ for each coefficient, reversing endpoints for negative $z_j$. Round $w_i$ down on the same grid. Charge the rounded weight times the squared distance of $-z_i$ to the interval. Every charge is a lower bound, so pruning only when the accumulated charge exceeds $4r-4$ is safe. If any rounded weight vanishes, skip the test. At the leaves check the original equation, norms and nonzero condition using integers. Opposite signs can be paired by fixing the last nonzero coordinate positive. An interrupted traversal certifies nothing. Only completed absence checks raise the recorded bound.

For the final [s01](s01.md) bounds, a separate checker repeated all 924 walk tests used in the ledger of per-puzzle proofs. All 924 passed. These tests establish lower bounds. They do not, by themselves, show that a particular program attains the bound.
