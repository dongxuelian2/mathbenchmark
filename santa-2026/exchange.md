# Combining arithmetic programs

Two programs with the same length can offer very different opportunities. One can make a useful number early, another can make a target without the branch that consumes that number, and neither program by itself has to be shorter. This suggests working with the *values that can be made available* before choosing a register order.

Throughout this note, arithmetic is exact and restricted to the legal positive interval. Inputs $S$ are free. Write $T$ for targets outside $S$. The number of distinct paid values is a relaxation of the instruction count. Equality requires a schedule that fits the registers and never has to remake a value.

## Closure and cost

Let $V$ contain the paid values of a pruned program and include every member of $T$. For any proposed set $W$, form all legal rules $a,b\longrightarrow c$ on $S\cup W$. Start at $S$ and insert a rule's result once its two inputs are present. Call the fixed point $C(W)$.

- $T\subseteq C(W)$ is necessary and sufficient for a program using only these values when storage is unlimited. Store a witnessing rule on first insertion. Its two operands precede the result, so the induced graph is acyclic.
- Choosing one rule for each value in isolation can create circular dependencies.
- A forward program gives such a graph by keeping first occurrences, then following required operands backwards from $T$. A repeated result in the original program can be essential to the register schedule.

For a local replacement record the sets $D\subseteq V$ removed and $A$ of fresh values admitted. With unlimited storage the new cost is at most $|V|-|D|+|A|$ once closure reaches all targets. Backward pruning may give a better one.

For a family of proposals the right charge uses **unions**. If they remove the same old operand, credit it once. If they need the same new result, pay for it once. Include any reconstructed old values back in the set before computing its size. Then redo closure on this whole set. Single replacements can be incompatible, and sometimes a replacement needs a second one to become useful.

### A one-deletion test

Call $W$ accessible when all its members are reachable. Suppose $W$ is accessible and $T\subseteq W$. If some proper subset suffices, a single helper can be removed while keeping the remaining set accessible.

Indeed, take an accessible proper subset $U$ covering the targets, shrinking to the reachable part if necessary. In an order constructing $W$, take the last $h$ outside $U$. First construct $U$, then replay the earlier results outside $U$ in their original order. This constructs $W\setminus\{h\}$ without $h$.

This gives an exact test for a fixed accessible universe of the same cardinality as the incumbent. If closure covers the targets but omits some members of the proposed universe, that already gives a saving. Otherwise try single deletions. Assign one bit to each deletion and propagate all experiments simultaneously. At a rule take the intersection of the two operand masks and clear the bit for the result itself. Iterate using unions. A common surviving bit across the targets suffices for a smaller program. This says nothing about universes that have yet to be proposed.

## How much of each parent should survive?

Take two parent graphs $A,B$ and a set $K$ of mandatory common paid values containing $T$. A decision for each $x\in K$ chooses either parent's calculation of $x$, stopping on reaching inputs or other members of $K$. Let $A_x,B_x$ be the private values encountered in these two backward searches. For the subset $X\subseteq K$ choosing the first parent, consider the objective

$$
|K|+\left|\bigcup_{x\in X} A_x\right|+
      \left|\bigcup_{x\notin X} B_x\right|.
$$

This model charges private copies on the two sides separately and temporarily ignores cycles between common values. There is an exact minimum cut for this model.

1. Place a selector for each $x$ on the source side for $A$ and the sink side for $B$.
2. Each private value on side $A$ has an arc to the sink of capacity one. Add arcs of large capacity from each selector to the private values it needs on $A$.
3. Each private value on side $B$ has a unit arc from the source. Add large arcs from those private values to each selector that needs them on $B$.

Take the large capacity greater than the total number of private copies. For fixed selectors the cheapest cut pays each required private copy once, which proves the formula. Implications can follow the original private graph instead of listing every ancestor separately. Coalesce equal integers after selecting, then test closure and prune. The cut objective itself is neither a certificate of feasibility nor a lower bound on unrestricted programs.

A maximum flow gives two additional tools. First, all minimum source sides are sets containing the source, excluding the sink and closed under the positive residual arcs. The smallest and largest such sets, and versions conditioned on a selector, produce diverse equal-cost proposals. Second, in this directed construction each source-to-sink flow path uses exactly one selector. Giving a selector's value for free removes its private obligations. The other flow paths remain feasible. The decrease in the private part of the minimum is therefore at most the original flow through that selector. This screens out many unpromising recomputations within the model.

## Temporarily supply one result

Pick a value $t\in V$. Make $t$ available at the start, keeping it in the accounting as a value we still owe. A set $D\subseteq V\setminus(T\cup\{t\})$ is removable under this assumption if the targets are reachable from $S\cup\{t\}$ within $S\cup(V\setminus D)$. A fixed dependency tree gives one such set. Alternative recipes can give larger ones.

Removability is downward closed. Start with the singletons that can be removed separately. If their union works, it is the unique largest answer. Otherwise shrink a failing subset by restoring values while failure persists. Every feasible set must restore at least one member of the resulting conflict. Branch on which member is the first restored, retaining earlier ones as compulsory deletions. At a fixed universe exhaustive branching gives all maximal removable sets. Search limits only reduce the supply of proposals.

For $|D|=d$, a formula of at most $d$ operations ending in $t$ needs at most $d-1$ other results. Hence it saves at least one step in the distinct-value model, provided its leaves can be obtained in time. The missing operation in this accounting is the previously charged production of $t$.

Two extensions matter in practice.

- **Conditioning the replacements.** With $t$ free and $D$ removed, enumerate equal-cost exchanges in that reduced program. Some fail completely on the original graph. To use their values as leaves, perform a second closure without $t$ and without the deleted values. This test filters candidates. The final joint closure always starts from the true inputs, with all replacements and the proposed formula present.
- **Changing the removal budget.** For a replacement $(D_0,A_0)$ first fix the new universe. Compute the maximum removable sets again for every candidate $t$. If an additional $D_1$ can be removed, then the effective budget for rebuilding a retained $t$ is $|D_0|+|D_1|-|A_0|$, where $D_1$ lies in the new universe. A change of cost zero at one output can raise the budget at another. The order of these two searches can matter.

If $t$ itself is new, charge its production too. The safe rule in every case is to count the final union and reconstruct an actual derivation.

## Sharing the arithmetic search

For a fixed desired result, different programs and cuts lead to menus of candidate leaves $K_i$. Arithmetic identities depend on the numbers. Whether their leaves can be paid for depends on the particular program. Separate these questions.

A search on a bag of numbers $B$ can serve every menu. For each formula take its actual external leaves $L$. Try the formula in each context with $L\subseteq K_i$, choose providers for its new leaves, test the joint cost and rebuild the program. A menu need not fit inside $B$ for a particular hit to transfer.

A binary expression with $d$ operations has at most $d+1$ leaf positions. For a menu with $q$ numbers and an intersection of size $b$, the proportion of ordered lists of $d+1$ leaves retained by a bag is $(b/q)^{d+1}$. This motivates selecting bags by their incremental coverage of the menus. It is a heuristic for formulas with dependencies, repeated inputs and value limits. It does not give a success probability.

A second heuristic concerns the internal ranking of supplied values. If $x$ can be bought using exchanges of sizes $s_i$, one useful priority is

$$
\frac{1}{\min_i s_i}+\sqrt{\sum_i s_i^{-2}}.
$$

This gives weight to both a cheap provider and the availability of alternatives. Repeated descriptions are correlated. The ranking is an empirical choice, and the numerical success of a particular weighting is assessed by replay.

### A small algebraic shortcut

For a five-operation formula of the form $t=|\pm kq\pm r|$, with $k$ available, $r$ of cost at most one and $q$ of cost at most two, first test $r\equiv\pm t\pmod{k}$. Only then form the positive possibilities $q=|t-r|/k$ and $q=(t+r)/k$ when integral and legal. To test $q$, invert the last operation against an available operand, and look in the table of one-step values. Include repeated-operand doubling and squaring. Recover the full formula, enforcing the original bounds on the intermediate product as well.

Larger searches use the same separation of identities and payment, with a wider set of expression shapes. A retained representative per numerical value can miss another recipe with cheaper leaves. Bounded menus, bounded witness lists and any omitted expression shapes make those searches heuristic.

## Acceptance

For every promising graph, construct an order, allocate the 48 registers, write a concrete instruction stream and replay it. Read both operands before overwriting the destination. A target only has to occur once. Some shorter arithmetic graphs fail the storage test. Only a validated program can update the run score.
