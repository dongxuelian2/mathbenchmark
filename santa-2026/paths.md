# A stronger bound using short signed paths

This refines the [joint additive and multiplicative bound](math.md). It uses only the target integers, the free prefix bound and exact ranks. The argument applies to all puzzle families.

## Short relations and row deletion

Use the same prefix, threshold $M$, vector of $N$ high targets $t$, valuation matrix $V$ of rank $r$, and $k$ remaining helpers. Let $a$ and $b$ count additive and multiplicative first-hit rows, respectively. Thus $a+b=N$. Treat doubling as multiplication by 2, and ignore the prime 2 in $V$.

Define a rational row space

$$
C_j(B)=\operatorname{span}_{\mathbb Q}\{c\in\mathbb Z^N:\|c\|_1\le j,\ |ct|\le B\}.
$$

The spaces needed below have $j=4$ or $6$. Enumerate coefficient vectors for sums of at most $j/2$ signed unit vectors, allowing repetitions and zero. Sort them by their scalar product with $t$, **retaining ties**. Differences of adjacent vectors whose values differ by at most $B$ span $C_j(B)$. Indeed, every candidate splits into the difference of two such vectors. All adjacent gaps between its endpoints are at most $B$, so their differences telescope to the desired vector. The converse follows by the triangle inequality.

Choose a space $C$ as specified below. Consider additive combinations of first-hit equations that eliminate every helper and whose target coefficient vector lies in $C$. This is a linear space of combinations. Let its dimension be $e$. Delete $e$ additive rows at pivot coordinates for this space. No nonzero combination supported on the retained rows can eliminate the helpers and have its target coefficients in $C$.

If we prove that at most $f(k)$ additive rows survive, then $a-f(k)\le e$. By triangularity the target coefficient map is injective on the combined rows. The multiplicative equations give at least $b-k$ independent target relations in the left kernel of $V$, independent also of the $e$ additive combinations. Hence

$$
N-f(k)-k\le e+b-k\le \dim(C+\ker_{\rm left}V)=N-r+\dim(CV).
$$

Every feasible $k$ must satisfy **$r-\dim(CV)\le k+f(k)$**. A larger space $C$ remains safe if a rank computation is skipped.

## A signed multigraph

Take one vertex per helper and pad to $k$ vertices with isolated ones. A retained row using two helpers is a full edge with equation $\pm u\pm v=t_i$. A row using one helper marks its vertex, with equation $\pm u=t_i\pm d$, where $d$ is a free value through $M$ or another high target. A row with neither helper would already be a forbidden combination in $C_4(2M)$. Two marks at the same vertex are also forbidden, by subtracting the two equations after matching signs.

Write $q$ for the number of full edges, $h'$ for the number of marks and $d_i$ for the full degrees, with multiplicity. A simple path between fixed distinct endpoints gives an equation

$$
u\pm v=\sum_{e\ \text{on the path}}\pm t_e.
$$

Orient both paths from the same endpoint. Two distinct simple paths giving the same sign yield a nontrivial combination after subtraction, since their edge sets differ. Therefore there are at most two paths of length at most $\ell$ between any two distinct vertices when $C$ contains $C_{2\ell}(0)$.

### Four-term test

Take $C=C_4(2M)$ and $\ell=2$. There are at most two parallel edges, and double edges form a matching. Indeed, two double edges sharing a vertex would give four two-edge paths between their other endpoints. If $p$ counts double pairs, the total number of one- and two-edge simple paths is

$$
q+\sum_i\binom{d_i}{2}-2p = \tfrac12\sum_i d_i^2-2p\le k(k-1).
$$

Since $2p\le k$, Cauchy–Schwarz gives $q^2\le k^3/2$. With at most $k$ marks we can use $f(k)=k+\lfloor\sqrt{k^3/2}\rfloor$.

### Six-term test

Take $C=C_6(2M)$ and $\ell=3$. Two marked vertices must be at distance greater than two. Otherwise the path plus their marking equations gives at most six signed target terms and absolute free contribution at most $2M$. A marked vertex cannot touch a double edge. The two edge equations express twice its value with two target terms. Twice the marking equation gives a forbidden relation. Consequently

$$
h'+\sum_{i\ {\rm marked}}d_i\le k,\qquad p\le\lfloor(k-h')/2\rfloor.
$$

For each **copy** of an edge $uv$ of multiplicity $m$, there are $(d_u-m)(d_v-m)$ choices to extend at both ends. At most $2-m$ of them have equal outer endpoints by the two-path bound for $u,v$. Each simple three-edge path has a unique middle edge. Summing the counts for lengths one through three, the terms $q-2p$ cancel, giving

$$
\sum_i\binom{d_i}{2}+\sum_{uv\ {\rm edge\ copies}}(d_u-m)(d_v-m)\le k(k-1).
$$

This yields a small finite calculation. Enumerate nondecreasing integer degree lists from 0 through $k$ with even sum $2q$ and $\sum d_i^2\le 2k(k-1)+4\lfloor(k-h')/2\rfloor$. The degree cap follows from the double-edge matching. Require the sum of the smallest $h'$ degrees to be at most $k-h'$.

For the product term, make $d_i$ copies of $d_i-1$ at each vertex. A double pair decrements four positive entries by one. To lower-bound the sum of products, allow up to $4\lfloor(k-h')/2\rfloor$ decrements on distinct positive entries without any graph constraints. Apply them to the smallest positive entries. This minimizes the relaxed pairing cost. For fixed entries, pair smallest with largest by the rearrangement inequality. Moving a decrement from a larger entry to a smaller one spreads the two entries apart. If their original values differ, the already-decremented larger entry is still at least the smaller one, and in an optimal opposite-order pairing its partner is no larger. The change cannot increase the cost, including when the two entries are partners. Equal original values give the same multiset.

Discard a list when even this lower bound violates the displayed inequality. Maximize $q+h'$ over the remaining lists. A second test uses $C_6(0)+C_4(2M)$, which keeps the three-edge path bound but drops the extra restrictions on marks. Use the unmarked edge maximum plus $k$ for this test.

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Unmarked edge maximum in the relaxation | 0 | 0 | 2 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 | 21 | 23 | 26 | 28 | 30 |
| Marked maximum $f(k)$ | 0 | 1 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 17 | 19 | 21 | 24 | 26 | 29 | 32 | 34 |

These are safe upper bounds on the number of retained rows. They need not be realizable by signed graphs or by calculator programs. With at most 32 targets the table extends past the last rejection possible by either six-term test.

## Charging for the origin of helpers

A further test uses **all first writes above $M$**, including helper outputs. Deduplicate by first occurrence and continue to give away all smaller values. There are at most $k$ helper variables. Ignore only those additive instructions that form a helper by adding or subtracting two distinct helpers. Call the other helper outputs roots, and let their count be $c$. Doubling remains in the multiplicative group.

Apply the row-deletion argument to the $N+c$ included equations. The full matrix on target and helper columns is now a subset of the triangular first-write system. After eliminating helpers, the combined map into target coordinates is still injective. Included additive rows have at most two helper coefficients. The graph proof applies, but full edges can now carry small constants in place of target labels. Use $C=C_6(6M)$, since every forbidden relation uses at most six target or free terms counted with multiplicity. This gives the necessary condition

$$
r-\dim(CV)\le k-c+f(k).
$$

Lower-bound $c$ before the first high target. For a target $t$ the larger operand must be at least

$$
H(t)=\min\left(\lceil t/2\rceil,\ \min_{d\mid t,\ d\le\sqrt t} t/d\right).
$$

Subtraction and division cannot increase the larger operand. A record of at least $\min_t H(t)$ must therefore be available before some high target can be first. Keep optimistic upper bounds $(x,y)$ on the largest and second largest available values, starting with $(M,M)$. A root can update them to $(\max(x^2,2x),x)$. The ignored type can update them to $(x+y,x)$ only after at least two helper writes. Enumerate these two choices for at most $k$ steps, stopping each branch as soon as the required record is reached. The least root count among successful branches lower-bounds $c$. If no branch succeeds, $k$ is impossible.

Since $k$ can exceed the actual number of high helper variables, the graph may use isolated padding vertices. Smaller free outputs, repeated writes and register constraints cannot invalidate the test.
