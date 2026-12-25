# Exhausting a small helper budget

Consider a puzzle with $n$ missing targets. Relax the register limit and collapse repeated writes by value. [Closing the targets](math.md) as soon as their inputs are present reduces the question of length $\le n+K$ to one of at most $K$ distinct helpers. In this note a helper is a non-initial, non-target value. The upper bound always comes from a separate program that fits the actual registers.

## Enumerating sets once

Given a closed state, list all new helpers immediately obtainable. Fix a deterministic order on this list. Pick a next helper and forbid earlier candidates for the rest of this branch. After adding it, close the targets again.

For completeness, take any possible set of helpers from a successful continuation and choose the first member currently obtainable. At least one exists unless the state is already complete. Moving this member to the front preserves every later computation because the available set only grows. None of the skipped candidates can belong to that continuation's set. Induction gives one canonical path per attainable set. The order may depend on the state.

## The last two helpers

Suppose there are at most two helpers left, with values $x,y$. For a necessary test, take all starters, the chosen helper prefix and **all other targets** as known when considering the first write of a target $t$. Let $U$ consist of the targets still impossible under that relaxation. For each $t\in U$ define $P_t$ as the set of values of one new helper that, with those known operands or with itself, would allow this write. Find them by inverting the four operations, including doubling and squaring. Let $M(x)=\{t:x\in P_t\}$.

For $x>y$ let $G(x,y)$ contain the legal members of $\{x+y,x-y,xy,x/y\}$. The pair must satisfy

$$
U\subseteq M(x)\cup M(y)\cup G(x,y).
$$

This condition alone can have dependency cycles. A surviving candidate still has to pass real arithmetic closure in a permitted order.

- If $G(x,y)$ covers two distinct demands, enumerate the pair by the two operations. A product allows divisor enumeration. A sum and difference give the two half-sums. A sum or difference $s$ with ratio $d>1$ gives $y=s/(d\pm1)$ and $x=dy$. Retain only positive legal integers.
- Otherwise at least $|U|-1$ demands require a single-helper mark. When $|U|\ge4$, some helper $x$ must carry at least two marks. Enumerate the corresponding intersections. For any $t\in U\setminus M(x)$, the other helper must be in $P_t$ or solve $t\in G(x,y)$. Enumerate these possibilities, testing the full cover condition.
- For two or three demands with at most one joint use, at least one of any two selected demands requires a single mark. Try its possible marked helpers, then proceed as above.
- Use the ordinary exhaustive suffix search if there is no further demand to guide the choice or if there is at most one demand at the start. This also handles the possibility of finishing with fewer helpers.

The tests are deliberately optimistic about target operands. Two putative first writes requiring one another cannot both be the actual first writes. This can optionally narrow the intersection test. A new helper must never use the target itself as the earlier operand of that target's first write.

## Independent checks

A small test compared the accelerated decision routine with unrestricted enumeration on 3,500 generated instances. It agreed on all 3,228 feasible and 272 infeasible queries.

For one scored puzzle with eight missing targets, a 16-instruction witness allowed us to ask whether seven helpers could suffice. Two implementations exhausted the search. One extended a queue of obtainable values and solved the two-equation cases algebraically. The other recomputed candidates in descending order, used a separate closure routine and scanned possible operands for the double hits. They obtained the same prefix counts.

| Helpers fixed | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Attainable prefixes | 1 | 34 | 1,098 | 38,634 | 1,527,745 | 67,837,961 |

The root counts once even when workers split the first branch. The two runs took about 1,037 seconds of wall time on two workers and 930 seconds of CPU time on one worker, respectively. Neither found a continuation using at most two more helpers. The lower bound is therefore $8+8=16$, matching the feasible program. This proof applies to that puzzle alone. A truncated run on a different puzzle carries no such conclusion.
