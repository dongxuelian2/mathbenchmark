# Santa 2026 · Mathematical notes for s01

[Rules of the calculator](https://www.kaggle.com/competitions/santa-2026/data) · [Scoring](https://www.kaggle.com/competitions/santa-2026/overview/evaluation) · [Run notes](s01.md)

## What a short program pays for

Write $S$ for the set of initial values, $T$ for the targets, $L$ for the value limit and $n=|T\setminus S|$. Mark the first write of each missing target. A program of length $m$ has exactly $n$ marked writes and $m-n$ other writes. This accounting includes recomputation after eviction. It suggests attacking two costs separately, the number of auxiliary values in the arithmetic graph and the number of extra evaluations needed to schedule it.

With unlimited storage, identical values can be identified with their first occurrence. Remove all instructions that cannot reach a target. Conversely, any topological order of the resulting directed acyclic graph gives a valid program with enough storage. All graph nodes must lie in $[1,L]$, even when a later operation would cancel an overshoot.

For a fixed order, let $F_i$ be the set of values already produced that have a consumer strictly after instruction $i$. A new result without a later consumer still needs a destination at its own step. The minimum register count for this order, with a single evaluation per node and distinct initial values, is

$$
\max\left(|S|,\ \max_i \left(|F_i|+\mathbf{1}_{\{\text{result }i\text{ has no later use}\}}\right)\right).
$$

Necessity follows from the cut. Sufficiency follows by freeing both sources at their last use **after reading them and before writing**. With duplicate starting values use the number of initial slots in the first term and retain only one representative of each value afterwards. Order optimization can minimize the largest cut. If an order still exceeds 48, an evicted value must be explicitly regenerated and charged.

## A uniform upper bound

For $L\ge92$, construct 1 by self-division, the integers through 46 by adding 1, and 92 by doubling 46. These 47 writes leave one slot for an accumulator. For $x>46$, write $x=92q+r$ with $-45\le r\le46$. Evaluate the quotient recursively, multiply by 92 and apply the signed correction. The quotient is positive and bounded by $\lceil x/92\rceil$. Since $\lceil10^{18}/92^9\rceil=3$, at most nine levels suffice.

If the rounded product exceeds $L$, use the lower quotient and split the positive remainder into 46 and a remainder at most 45. This can happen only at the outermost level since any inner input is at most $\lceil L/92\rceil$. All products and corrections now stay within the allowed interval. For $2\le L<92$ use $d=\lfloor L/2\rfloor$ and base $2d$ with digits through $d$. For $L=1$ every target is present initially.

Thus **$47+19n$ writes suffice**. This fits the 4,096 instruction limit for $n\le213$, well above the largest scored target count. The baseline also tries smaller bases, omits unused digits and uses available starting values.

## Two ways to share a construction

**Reversible edges.** Given a retained set $D$, join two targets $x,y$ when some $d\in D$ allows either to be computed from the other in one operation. Examples include $|x-y|=d$, $x+y=d$, $xy=d$ and $x=dy$. Positivity and exact division make these edges reversible. One root suffices for each component. Traverse a spanning tree to pay one write per remaining target, which is optimal once the root is available. A candidate auxiliary label is worth more if it joins many previously separate components. The arithmetic cost of each label and the register cost of retaining it must still be paid.

**Common factors after small corrections.** If $t_i=b q_i+r_i$ then $b$ divides the gcd of any two corrected targets. Generate candidates from pairs, rescore on the entire set and allow a quotient to be another shared factor. The gcd can be a multiple of the useful factor. This is a source of candidate graphs with no optimality guarantee.

For independent targets, invert one operation against known values. A useful two-step transition is $t=dq+r$, where both $d$ and $|r|$ may themselves cost a gate. Other representatives of the residue class may be cheaper than the smallest signed residue. A forward table and backward search meet at exactly equal integers. A heuristic prioritizes the amount by which the bit length falls per paid instruction. The actual objective is always the replayed length.

## Exact closure for small instances

Allow unlimited registers. At each state, repeatedly add every target reachable by a legal operation on two known values. This closure is monotone and costs exactly one mandatory write per new target. Any program can move those first occurrences forward and omit their later copies. Breadth-first search therefore needs to branch only on the next **non-target** value. Depth $k$ at the first successful closure proves a lower bound $n+k$. If the witness fits in 48 slots it proves optimality for the calculator as well. A truncated search certifies only the levels it has ruled out.

## Growth bound

Let $G(x)=\min(L,\max(2x,x^2))$. Starting at the largest initial value, allow a free jump to each target at most $G(x)$ in increasing order, updating the record $x$ after each jump. If any target is left, spend a helper write to jump to $G(x)$, then repeat. This gives an upper envelope on every attainable record because subtraction and division cannot increase the maximum. Add the number of paid jumps to $n$. Giving away target writes here means they were already paid for in $n$.

## A joint bound for both operation types

The same helper may occur in many additive and multiplicative formulas. The following test counts its possible contribution to both. It is a relaxation and does not model register pressure.

Take a prefix ending immediately after $h$ unmarked writes. For $h=0$ use just the initial state. Let $M$ bound every value in the prefix, using the growth envelope up to that point. Consider only the $N$ missing targets $t_1,\ldots,t_N>M$, which cannot have appeared yet. Treat every positive integer through $M$ as free. Suppose there are at most $k$ further unmarked writes. Assign one variable per such write above $M$. Each high target has one first-hit equation. An operand is a free number, a helper, or an earlier high target.

Group addition and subtraction together. Put doubling with multiplication, allowing the free factor 2. For the multiplicative equations, take prime exponents at all primes $p>\max(M,2)$ that occur in any high target. Let $V$ have target rows and these prime columns. Division becomes subtraction. For additive equations, use the integer values themselves.

In either group, bring all high targets to the left. Every row of target coefficients has a unit at the current target, with any other entries confined to earlier targets. Consequently the **combined** rows of both groups are independent by triangularity. Within each group the matrix of helper coefficients has at most $k$ columns. Eliminating helpers gives at least $N-2k$ independent target relations across the two groups. The multiplicative relations belong to the left kernel of $V$.

### Why the additive relations can be chosen short

The additive helper matrix has at most two nonzero entries per row, each signed unit. Repeated equal operands have already been handled by doubling. Its left kernel is spanned by minimal dependent sets of rows, by successively eliminating a nonzero coordinate. A zero row is a one-row relation. For any other minimal dependence, draw the rows as signed edges between helpers, with a half-edge for a row having just one helper.

The support is connected. Every vertex has degree at least two, counting a half-edge once. With $v$ vertices it has at most $v+1$ rows by minimality. Along a degree-two path the magnitudes of the dependency coefficients are equal. The degree sum now leaves only these cases.

- A cycle, or a path between two half-edges, has unit magnitudes.
- With one half-edge, a cycle can have a path to that half-edge. Assign unit magnitude on the cycle. The path carries magnitude two since cancellation at its attachment would give a smaller dependence.
- With no half-edges and two excess degrees, there are two cycles meeting at a vertex or joined by a path, or three paths between two vertices. The last case contains a smaller dependent cycle since two paths have the same relative sign between their endpoints. For the two cycles assign unit magnitudes, with magnitude two on the joining path when present.

Thus the primitive coefficients have magnitude at most two, and the sum of magnitudes on half-edges is at most two. In the resulting target relation $c$, the distinct first-hit positions contribute at most $4(k+1)$ to its squared norm. Remaining target operands have total coefficient mass at most two, contributing at most 8 in cross terms and 4 in squared norm. The same bounds cover a zero helper row. Free operands contribute at most $2M$ in absolute value. Hence

$$
\|c\|_2^2\le4k+16,\qquad |c\,t|\le2M.
$$

### An integer certificate

For a positive integer scale $s$, take $B=[sI\mid t]$ with $t$ a column. Choose an integer unimodular matrix $U$ and put $C=UB$. A standard basis reduction routine proposes $U$. Check $|\det U|=1$ and $C=UB$ exactly. Write $D_i$ for the leading principal minors of $CC^\top$, with $D_0=1$. Choose $d$ so that for every $i>d$,

$$
D_i > \big((4k+16)s^2+4M^2\big)D_{i-1}.
$$

For a nonzero integral combination of the rows of $C$, let $i$ be its last nonzero index. Projection orthogonal to the earlier rows gives squared length at least $D_i/D_{i-1}$. Thus every short relation $c$ above is in the span of the first $d$ rows $U_d$ of $U$. After mapping all relations through $V$, the multiplicative relations vanish. Comparing dimensions yields the necessary condition

$$
\operatorname{rank}(V) \le 2k+\operatorname{rank}(U_d V).
$$

Ranks and minors are taken over the rationals with exact integer arithmetic. Failure rules out $k$ remaining helpers. When high targets exist, any successful program must get past the prefix. Add $n+h$ to the certified minimum number of remaining helpers. Maximize valid lower bounds **within each puzzle** before summing. This avoids charging a helper twice.

## How hard is a uniformly random target set?

This is a separate model, **not a bound on the scored instances**. Fix $s$ starting values. Choose $n$ distinct targets uniformly from a population of size $N$. A counting argument helps explain why the random and structured regimes behave differently.

With unlimited storage, traverse the first-occurrence graph depth first, in any order of the target roots. On the first visit to an operation, emit its operands and then the operation in postfix order. Otherwise emit a reference to a starting value or a previously completed operation. The final stack is the ordered list of targets. A repeated operand needs to be emitted only once, followed by a unary doubling, squaring or self-division. For two different operands use sum, absolute difference, product or exact larger-over-smaller quotient. Both orders of visiting the children give the same result.

Count a superset of descriptions by the number $j$ of completed operations and stack height $b$. Start with weight one at $(0,0)$. Each transition multiplies the weight by the indicated factor and adds it to the destination.

| Token | Condition | Next state | Factor |
|---|---|---|---:|
| Reference | Always | $(j,b+1)$ | $s+j$ |
| Unary | $b\ge1$ | $(j+1,b)$ | 3 |
| Binary | $b\ge2$ | $(j+1,b-1)$ | 2 |

The binary weight is four operation choices times $1/2$. With $q$ binary nodes the graph has $2^q$ child orders. Their descriptions are distinct because decoding recovers the ordered operand identities. Each has weight $2^{-q}$. The $n!$ orders of the distinct targets are also distinguishable from the final stack. The count allows illegal arithmetic, duplicate values and arbitrarily many registers, all safe overcounts.

For a budget $m$, discard heights above $n+m-j$ because the remaining operations cannot reduce them to $n$. Sum the weights at $(j,n)$ for $0\le j\le m$, obtaining $W$. Then

$$
\Pr(\text{length}\le m)\ \le\ \frac{W}{N(N-1)\cdots(N-n+1)}.
$$

For $s=4$, $n=30$, exact integer evaluation gives the following largest budgets for which this bound stays at or below $2^{-40}$.

| Population $N$ | $10^{12}$ | $10^{15}$ | $10^{18}$ |
|---|---:|---:|---:|
| Budget $m$ | 111 | 141 | 169 |

The bound holds for any fixed population of the given size. Correlated targets or initial values chosen using the targets can violate the sampling assumptions.
