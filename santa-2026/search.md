# Constructing a short arithmetic graph

[Run notes](s01.md) · [Program model and elementary bounds](math.md)

The objective counts writes, including any repeated evaluations needed at 48 registers. The search uses a graph indexed by the integer result of each operation. The cost of combining two plans is the cardinality of their union of paid values when their definitions are compatible. This makes the benefit of a common subexpression depend on **all** its uses.

## Exact local synthesis

Let $D$ be the set of values already available, $s=|D|$, and $P$ the union of $D$ and all legal one-instruction results on $D$. Retain a witness for each new value. A value in $D$ costs zero even if it also has a nontrivial representation. All intermediate results have to be in $[1,L]$.

For a goal $t$ and fixed operand $d$, the other operand belongs to

$$
I(t,d)=\{|t-d|,\ t+d,\ td,\ t/d,\ d/t\}.
$$

Only positive integers through $L$ count. Check the direction of the actual operation. For repeated operands the candidates are $t/2$ and $\sqrt t$, with 1 obtainable by self-division. Querying these candidates in $P$ settles budgets up to two. Self-division presumes a nonempty initial set.

With three paid instructions, an expression tree either combines one old operand with a two-step result or combines two one-step results. This costs $O(s^2)$ expected time after indexing $P$ with a hash table. Include a repeated last operand explicitly. Each accepted plan is replayable in topological order.

### The one shape missed by a tree

A first result $x$ can feed **both** later instructions. If it feeds only the middle instruction twice, the two-step query already covers the repetition. The remaining case has a middle result $w$ and final result $t$ both using $x$. With a known second operand $y$ in the middle instruction, the two requirements are

$$
w\in\{x+y,\ x-y,\ y-x,\ xy,\ x/y,\ y/x\},
\qquad
w\in\{t-x,\ x+t,\ x-t,\ t/x,\ tx,\ x/t\}.
$$

Each choice is a fractional linear function of $x$. Equating a pair and clearing denominators gives a polynomial of degree at most two. A polynomial identity here would give $t=y$, already known. For each $y$ test the integer roots in $P$ and check the full program, including intermediate divisions. This adds only $O(s)$ root tests in the fixed-width arithmetic model.

If the middle instruction also reads $x$ twice, then $w$ is $2x$, $x^2$ or 1. The only potentially new cases beyond values known in two steps are among $3x,2x^2,x^2\pm x,x^3,x\pm1$. For example, from 5 a legal sequence produces 25, then 30, then 750. A tree that computes 25 separately in the two places would pay for it twice.

This gives an exact three-instruction test for a fixed retained bank with sufficient free storage. We compared the full variant with explicit enumeration on 100,032 queries, including inputs near the calculator's value limit. The faster beam search uses incomplete variants that can miss matches. The four-instruction tree extension splits the last gate's budget as $0+3$ or $1+2$ and costs $O(s^3)$ expected time. It provides no completeness claim for four-instruction graphs with general sharing.

## Measuring progress toward a large target

Use a transition $t=dq+r$ or $t=r-dq$ with $d$ and the absolute correction drawn from $P$. The second form is useful when the correction exceeds the target. Check the product against $L$ before allowing a subtraction. The price includes the multiplication, any correction, and the distinct new operands outside $D$. Query the exact short-expression table on $q$.

For a fixed $d$ an offset need only lie in the correct residue class, so index available offsets by their residues. In a different search, order the one-step table and look for sums, differences and products near $t$. A monotone walk on the two sorted axes finds close pairs without checking every pair individually. The error must itself be synthesized.

The reduction in $\log_2(t)$ per paid gate is a ranking heuristic. Once a new target has been connected, retain several competing graphs at that depth, using paid cost, remaining bit lengths and the size of the live register set to rank them. Different searches perturb the initial operands, the bit cost, the available bank and the order of target evaluation. They share only replayed incumbents at the portfolio stage.

## Inferring common operands

### Families of near multiples

Suppose $t_i=d_i b+r_i$ with positive integer $d_i$ and $|r_i|\le R$. Each proposed coefficient gives an interval for $b$,

$$
\left\lceil\frac{t_i-R}{d_i}\right\rceil\le b\le
\left\lfloor\frac{t_i+R}{d_i}\right\rfloor.
$$

With the members, coefficients and signs fixed, a proxy cost
$\log b+\sum_i\log(1+|t_i-d_i b|)$
is concave between consecutive zero crossings. Its minimum over any such integer interval occurs at an endpoint. A compact list of guesses therefore comes from interval boundaries and the integers around each $t_i/d_i$. This argument concerns the proxy. For actual selection, estimate instruction costs, accounting for already present values. Strong approximations to target ratios give additional coefficient pairs. The beam can pay extra for the first member of a cluster and credit cheaper continuations that its base enables.

### Products with latent factors

The products of several hidden numbers form a symmetric rank-one matrix. Three approximate entries $a=xy+e_1$, $b=xz+e_2$ and $c=yz+e_3$ suggest $x\approx\sqrt{ab/c}$. More precisely, for $|e_i|\le R$ and $a,b,c>R$,

$$
\frac{(a-R)(b-R)}{c+R}\le x^2\le
\frac{(a+R)(b+R)}{c-R}.
$$

On a cycle of exact positive products the logarithms satisfy successive equations $u_i+u_{i+1}=\log t_i$. An odd cycle fixes the initial logarithm. An even cycle leaves one degree of freedom if consistent. Squares and triangles are the two shortest odd cycles. Use their rounded estimates and nearby integers as proposals. For larger multipliers also try squares after dividing by a small coefficient. Then, knowing $x$, nearby integers to $t_i/x$ propose more factors. If $x>2R$ at most one integer $y$ satisfies $|t_i-xy|\le R$.

The search rewards a proposed $x$ for having several small centered remainders among the targets. It then considers simultaneous choices $X$ of factors. A candidate representation $a$ of target $t$ requires a set $S_a$ of selected factors, with a cost estimate $c_a$ for residual operations. With baseline estimate $b_t$ and activation prices $p_x$, the objective is

$$
\sum_{t\in T}\max\left(\{0\}\cup\{b_t-c_a:S_a\subseteq X,\ a\text{ represents }t\}\right)
-\sum_{x\in X}p_x.
$$

Try changes of one or two factors, since two factors can be valuable only together. Add the selected values as temporary goals. After construction remove their goal status and prune the whole graph from the true targets. The final program pays for precisely the guesses it uses, subject to register allocation. Neither the data generator nor the hidden factors need to be known. All approximate reconstructions are checked by integer operations.

## Rewriting without double-counting savings

If a private intermediate contributes to just one expression, an alternative expression of the same length can expose a different intermediate at no net cost. Keep the alternative dormant until a subsequent operation wants to use it. Two such choices can conflict or create a dependency cycle. Resolve the joint definitions by a depth-first traversal from the required results. Reject a cycle, re-intern equal values and charge the resulting graph.

For a larger change, contract each private path into its next target or multiply-used result. Removing one shared value then creates several simultaneous obligations. Freeze the part independent of that value. Rebuild the obligations and restore suspended expressions whenever both operands become available. The objective uses the size of the new graph after pruning.

A related way to select a set of goals for rebuilding is a maximum-weight closure problem. Give each removable operation weight one. To claim its removal, require the selection of every goal depending on it, each with a negative estimated rebuilding price. In a cut network, positive nodes receive their weights from the source, negative nodes send their absolute weights to the sink and implications have capacity greater than the sum of positive weights. A minimum cut selects a closed set of maximum weight. The cut optimizes this estimate. Replaying the rebuilt program decides whether the move actually saves instructions.

## A finite library as a consistency problem

For each value in a proposed finite library introduce a selection variable. A selected value outside $S$ must have a chosen recipe. Each such recipe implies selection of both inputs. Require all goals and minimize the number of selected non-input values. Compute a quick necessity test by closing the recipe system once for each forbidden value, using a bit per experiment. A forbidden value that prevents reaching a goal must be selected. A recipe for $z$ cannot be its first production if either parent is unreachable when $z$ is forbidden.

Local recipe consistency still permits instructions that require each other. For a candidate selection, repeatedly close the initial set using legal recipes on the selected values. If a goal is unreachable, let $C$ be the selected but unreachable values. Every executable selection containing any member of $C$ has a first production into $C$, with both operands outside $C$. Add the corresponding disjunction of entering recipes, conditional on retaining a member when necessary. Smaller cycles give additional constraints of this form. If closure succeeds, the order in which the values entered it gives a topological witness.

We used a core-guided MaxSAT search and then the register scheduler. An unsatisfiable restricted library, a failed schedule or a timeout gives no lower bound on the unrestricted calculator.

## Mixing two programs by minimum cut

Take two complete, pruned graphs $A$ and $B$ on the same puzzle. Initially treat each non-input node as a separate paid copy in each graph. Let $a_x$ be the copy for value $x$ in the first graph and $b_x$ the one in the second, whenever present. In a cut with source $s$ and sink $t$, activate $a_x$ on the **source** side and $b_x$ on the **sink** side.

- Give $a_x\to t$ and $s\to b_x$ unit capacity.
- For every operand dependency of $x$ on $y$, add $a_x\to a_y$ or $b_y\to b_x$, as appropriate, with a capacity larger than the total number of paid nodes. Inputs require no arc.
- For each missing goal $x$ add a large arc $b_x\to a_x$. It crosses the cut precisely when neither copy is active.

The minimum cut minimizes the number of paid copies for this model. Concatenating the selected subsequences in their own orders, interning values on the first occurrence and pruning unused results gives a graph at most this large. Its scheduled cost can be higher owing to register pressure.

An extension promotes some common values to compulsory goals. A promoted value costs a fixed unit, and its two recipe nodes have zero price. Either may be selected by the goal arc. Remove implications going from a consumer to the requirement for a particular copy of that value, since the other graph can supply it. This allows more sharing. It can also make definitions circular. Close the selected operations forward from the inputs, and discard a candidate if any real goal is missing. The cut is exact for its copy prices. Neither the promotion heuristic nor the resulting graph is claimed to be globally optimal.

On 10,168 small test cases, direct enumeration of root assignments gave the same minimum model price as the cut. The reachability check rejected 215 cyclic mixtures. Mixing diverse complete solutions had only a small marginal benefit in this run.

## Finding factors from remainders

A square or a triangle is sometimes absent. For an integer scale $x$ write $r_i=t_i-x\lfloor(t_i+x/2)/x\rfloor$ with integer rounding of the quotient. For a uniform residue modulo $x$, the exact chance that $|r_i|\le a$ is $\min(1,(2a+1)/x)$ for nonnegative integers $a$. A repeatedly surprising remainder gives evidence for $x$. Related scales and targets are correlated, so this statistic is used only for ranking.

The search kept peaks over a range of integer scales. It discounted a single outstanding match and also looked for quotients of comparable order. Propagating integer quotients and trying small multiples and divisors helps distinguish $x$ from $2x$ or $x/2$. The joint pricing model above then compares alternatives using $x$ alone or a product of two candidate factors. The score of a program depends only on the executed instructions.

### Completing a set of factors

Given $x$ in the current set, try $t=dxy+r$ with a small $d$. If $|r|<dx/2$, rounding $t/(dx)$ determines $y$ uniquely. Refit the entire set after proposing $y$. In particular, a new value can explain targets together with several different old values. A replacement can pay for itself even if its own list of near multiples is short.

For one version of the fit take $B$ in $X\cup\{xy:x,y\in X\}$, set $d$ to the nearest integer to $t/B$ and $r=t-dB$. Reject zero quotients, products over the limit or residuals with $35|r|>B$. A heuristic credit in bits is

$$
\max\left(0,\log_2\frac{B}{1+2|r|}-6.85+\mathbf1_{\{d=1\}}\right).
$$

Sum only the best credit for each target. Charge each factor $\gamma(\log_2 x+3.5+4\mathbf1_{\{x>10^6\}})$, with $\gamma$ varied across trials. This price discourages a separate factor for each target. The constants are search parameters. They are absent from the score and proofs.

When $d=ac$, one more useful identity is

$$
t=(aB+s)c+u,\qquad u=r-cs.
$$

A divisor $c$ and nearby integers to $r/c$ give candidates for $s$. Rank the choices by the number of paid operations and the estimated cost of constructing the distinct operands. Consider activating a small number of recurring coefficients or corrections jointly. The estimate may overcharge, for instance when the same intermediate occurs in several paths. Keep only programs that replay with the actual limits.

## Using an operand before finding its program

Temporarily include some unsolved targets and inferred factors in the initial bank. Build an expression for a different target, then remove the temporary assumptions. Keep any operation whose arguments are available. Suspend the rest, with edges to the missing operands. A later stage has to supply those operands before the suspended operations can fire. One way to check the final result is to start at the real initial values and close the proposed recipes forward. A proposed cycle with no entry never fires. Prune unused branches and compile only graphs that reach every target.

On smaller instances a different search grows the set of helpers directly. Close reachable targets after every new helper as in [exact closure](math.md). Reversible target edges estimate how many further writes will be able to cover mandatory targets, and testing one extra helper gives a second measure of progress. Retaining only a beam of states makes this a construction heuristic. Proof by exhaustion uses a separate, untruncated computation.
