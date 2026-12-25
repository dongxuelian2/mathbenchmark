# How much do one or two new integers buy?

Two programs can use the same integers with completely different recipes. Changing the recipe of a single internal value can affect many downstream costs. This motivates a neighborhood in which we limit only the number of **new values**, while allowing every instruction to change.

Take the initial values $S$ and the set $V$ containing $S$ and the distinct results in a pruned program. Let $T$ be the real goals, $H=V\setminus(S\cup T)$, and $L$ the value limit. Price a graph by its number of distinct non-input values. This is the unlimited-storage model. At the end we still have to schedule the graph on 48 registers and replay it.

## The exact feasibility oracle

For a permitted set $A\supseteq S$, start at $S$ and repeatedly add the legal results in $A$ of operations on available values. Call the stable set $C(A)$. If $T\subseteq C(A)$, the first entering recipe of every reached value gives a graph in topological order. Conversely, induction over any program inside $A$ puts all its results in the closure. Thus reachability of all goals is an exact test, including when possible recipes contain cycles.

For $a=0,1,2$ new integers $X$, a strict improvement using exactly $a$ of them must omit at least $a+1$ helpers. We can check

$$
T\subseteq C\big((V\setminus D)\cup X\big),\qquad
D\subseteq H,\quad |D|=a+1.
$$

This suffices even when some other permitted values are never used. It is enough to find any success. First exhaust the smaller neighborhoods on the same $V$.

## Parallel single omissions

Use one bit per $h\in H$. At an old value $z$ store $B_z$, the bits for which $z$ is reachable with just that $h$ forbidden. Input masks are full. For every legal old instruction $z=f(u,v)$ apply

$$
B_z\gets B_z\cup\big((B_u\cap B_v)\setminus\{z\}\big)
$$

until stable. The intersection over targets gives all removable singletons. We can reuse the masks when adding values, updating only the entries that change. If a group of omissions works, every member must pass its single-omission test under the same additions. The converse need not hold. We test the groups themselves by full closure.

## One new value

The first new value $x$ must be a legal result on two old values. Group such results by $x$ and keep all distinct unordered supports $\{u,v\}$. An equation on three distinct positive integers for these instructions is reversible. Given $x$ and one endpoint, the other can be made in one step. A repeated old input may produce $x$ without allowing this reversal. Include the possible uses $x+x$ and $x^2$ in $V$ separately. Self-division produces 1 from any initial value.

For an omission $h$ that failed on $V$ alone, the following are necessary.

1. At least one support of $x$ is already reached under $h$.
2. Some use of $x$ can add an old vertex outside the current closure, different from $h$. Any other old operand of this use must already be reached.

Otherwise no first use can change the old closure. Both filters operate on masks. Restore the old closure after each wave of added vertices, including any new uses of $x$, to compute the exact singleton mask. A strict gain requires at least two surviving bits. Test every pair until one succeeds. A single bit can also give a same-cost substitution, useful for changing the operands available to future goals.

## Two new values

Choose the first new value $x$ as before and call the other $y$. Prune useless values and consider two cases.

**No instruction involves both.** Each needs an old production and a useful old output, with the repeated-input cases treated as above. For a fixed single omission, suppose neither item alone suffices. One of them must be producible from the old closure and extend it at once. The other must at least be able to produce some old vertex missing from the initial closure, different from the omitted vertex. For this latter test we do not require its partner to be ready yet. Include also the bits for which either item alone suffices. This gives a superset of the bits to test jointly.

**An instruction involves both.** For a relation on $x,y$ and an old $v$, reversibility makes $y$ one of the outputs of $x$ with $v$. Enumerate these, grouping on $y$. Also include $y=2x$ and $y=x^2$. The reverse repeated-input cases $x=2y$ and $x=y^2$ are available in the swapped order when $y$ can be made first. If the link is used to produce $x$ from $y$ then $y$ necessarily precedes $x$.

Retain all links of each pair, including a possible production of one item from two copies of the other. Keep $y$ if it has an old support or gives an old output from two copies, even if it has only one link. Otherwise it needs a link to be produced and a different link for its first useful old output. Using the same old partner for both would only regenerate an already available value.

For any failed old singleton omission, look just before the **first new old result** is added. Up to this point the two new values can use only the old closure, each other and the links just listed. If neither an individual use nor a joint use can now add a previously missing permitted old value, discard that bit. For surviving bits propagate both new values, all old instructions and all link directions to a fixed point. Test triples from the resulting mask by full closure. This gives a complete strict-improvement test in the two-value neighborhood when both cases run to completion. An early success allows another round on a different graph. A bound on rounds gives no assertion of local optimality beyond completed unsuccessful tests.

## Checks and use in search

For one addition, 13,807 small queries agreed with direct enumeration, including 621 strict gains. For two additions, after settling the one-value case, 1,207 comparisons against exhaustive search over 1,209,069 augmented sets agreed, including 323 strict gains.

During constructive search, require only goals already reached and keep a sample of same-cost substitutions as possible operands. Some proposals require several substitutions that cannot coexist. Insert the needed recipes, recheck the closure and prune from all the required goals. Charge the actual cost of the resulting graph. The price of zero used for proposing an operand is tentative.

## Rebuilding a group of goals

Cut a set of goals away from a completed graph and retain the ancestors of all other goals. While rebuilding, let $C_i$ consist of the missing values of the old derivation for a remaining goal $i$, stopping as soon as a reached value is found. Assign a nominal independent construction price $p_i$. The best mixture of these options has price

$$
\min_{J\subseteq R}\left(\left|\bigcup_{i\in J} C_i\right|+\sum_{i\in R\setminus J}p_i\right).
$$

A cut computes this minimum. Add an arc of capacity $p_i$ from the source to each remaining goal. Add a unit arc to the sink from each missing old value, including the goals. For every old dependency add an arc of sufficiently large capacity from the result to the required operand. The source side chooses $J$ and pays for its union once. The other goals pay their independent prices. The search blends this estimate with the two pure choices and keeps the option of completing every partial graph using the old program. Only the completed, scheduled cost is compared with the incumbent.

## Deferring the quotient

For a pending goal $t=dq+r$, a state can keep $0<q<t$ as a new obligation. The state contains a program for the real goals assuming all pending values are available as additional inputs. To remove an obligation, set aside the operations that depend on it and build a replacement from the remaining sources. Then restore the saved operations in order. Each accepted step decreases the sum of the pending values. The final replay starts at the real inputs.

In two trials on the same 30 puzzles, early versions used 7,927 and 7,107 steps, including 1,001 and 530 repeated results. Charging for the lifetimes of provisional inputs and limiting the number of deferred operations reduced these counts to 6,496 and 6,483 steps with 13 and 23 repeated results. The earlier incumbent used 6,269. Parameters also differed across trials, so this is a diagnostic comparison.

The search was more useful when confined to groups cut out of an existing program. On 72 puzzles with a starting cost of 12,059, group reconstruction reached 12,032 and the deferred variant 12,038. Taking the better program on each puzzle gave 12,027.
