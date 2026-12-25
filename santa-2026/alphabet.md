# Testing a shared set of small constants

[Inferring factors](search.md) gives approximate descriptions $t=dB+r$ with $B=x$ or $xy$. A separate question is how the coefficients and offsets might be related across many goals. Suppose we build a candidate factor $x$ by reading its binary digits from left to right, doubling the current value at every digit and adding one at each set bit. This path gives a particular list of intermediate integers. The hypothesis is that a **single** such list helps to explain several goals, even those whose fitted product does not contain $x$.

## Short affine expressions

Let $C_x$ contain 1, 2, the starting values and the intermediate binary values through 60,000, including the starting and ending prefix when in range. Test the transformations

$$
z\longmapsto z+c,\qquad z\longmapsto z-c,\qquad z\longmapsto cz
\quad(c\in C_x).
$$

Search for words of length at most four sending formal input $z$ to $dz+r$. Represent a word by its slope and intercept. An outer word $(a,b)$ after an inner word $(e,f)$ gives $(ae,af+b)$. Enumerate words up to length two. For each possible outer pair, check $a\mid d$ and $a\mid(r-b)$ and look up $(d/a,(r-b)/a)$. This recovers the length of a shortest word within the limit. The formal test allows intermediate integers outside the calculator range. Every actual program still has to pass the value checks.

To choose the pairs to test, fit one candidate factor set $X$ per puzzle by the product and remainder model. Try $B$ from single factors and pairs with repetition, with $B\ge100$. Use $d=\lfloor(t+\lfloor B/2\rfloor)/B\rfloor$ between 1 and $10^8$ and $r=t-dB$. Keep $70|r|\le B$ and require a score of at least 9 under

$$
\log_2\frac{B}{1+2|r|}+1.5\,\mathbf1_{\{d=1\}}+2\,\mathbf1_{\{r=0\}}.
$$

Use one highest scoring fit for each qualifying goal.

## Conditional prediction check

Use puzzles with at least 20 targets, no starting value over 100, at least six fitted pairs and at least two candidate factors in $[100,10^6]$. Keep the factor set and the fitted pairs fixed. Shuffle the pairs within each puzzle and split them by alternating entries. Select $x$ on one half by maximizing the sum of $5-\ell$ over matched words of minimum length $\ell\le4$. A miss scores zero. Evaluate on the other half and reverse the roles. The comparison column averages uniformly over other candidate factors for that split.

| Held-out statistic | Selected prefix | Mean over alternatives |
|---|---:|---:|
| Fits with a word of at most four operations | 6,786 | 4,397.18 |
| Fraction of 10,059 fits | 67.46% | 43.71% |
| Sum of word scores | 15,216 | 9,460.97 |

The halves selected the same candidate on 355 of 489 puzzles. The exercise tests transfer of the **prefix choice**, conditional on fits that use the full puzzle. It cannot establish the data generation process or generalization to unseen puzzles. Nor does the hit rate include the price of producing the constants. In the construction experiment at [v48](s01.md#v48), making a selection of binary prefixes into temporary goals saved only 11 steps over the incumbent on 378 puzzles.

## Sharing paths across goals

A fixed set $D$ of already paid constants gives a useful restricted model. Include the integer values of interest as vertices. Allow an operation in which one operand is in $D$ and the other is a vertex. When the variable input and result are distinct and outside $D$, the calculator admits the reverse step with the same constant. Contract $D$ to a root and add a unit edge from it to each legal one-step result on $D$. Ignore any reverse transition back to the root.

With only these operations, each newly reached value costs one. Its predecessor edge points back to an earlier value. After contracting $D$, a solution selects a connected subgraph containing the root and targets. Conversely, orienting a tree from the root gives one operation per non-root vertex. Thus in the fixed finite graph with unlimited storage the minimum number of steps is the number of edges in a minimum Steiner tree containing these terminals.

For edge costs and terminals $A$, write $f(A,v)$ for the cheapest tree joining $v$ to $A$. Initialize a singleton by distance to that terminal. For larger $A$ use

$$
f(A,v)=\min_w\left[\operatorname{dist}(v,w)+
\min_{\varnothing\ne J\subsetneq A}
\left(f(J,w)+f(A\setminus J,w)\right)\right].
$$

In a minimum tree, walk from $v$ to the first branch or terminal. There the terminal set splits, with a singleton at the split itself allowed. This proves one inequality. Conversely a union of the two subtrees and a shortest path contains a feasible tree, proving the other. Compute the outer minimum with a multi-source shortest-path pass. Use the root as $v$ in the final query. Components after removing the root can be treated separately.

The trial graph explored two steps from each target and each proposed product, retaining meetings and connections to the root. Some trials also charged two steps for a transition using a new one-step constant, or offered a priced fallback for an uncovered target. Such prices are estimates. A new constant can serve several edges, and a fallback is still an obligation. The search constructed all required inputs and checked the completed graph.

The subset recurrence was used for components with $j\le9$ target terminals and $|V|3^j\le26,000,000$. Larger components attached a nearest pending terminal by a shortest path to the current tree. On 6,000 small weighted test graphs, the subset recurrence agreed with enumerating vertex subsets and computing a minimum spanning tree. Nearest-terminal attachment missed the optimum on 156. These checks concern the finite graph problem only.
