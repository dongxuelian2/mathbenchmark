# Charging helpers from anywhere in a program

The [prefix bound](prefix.md) pays separately for the first few results of a program and then counts edges and marks on the remaining vertices. It loses its next step as soon as **one** possible prefix ends in a target or contains a forbidden value or pair. Yet that prefix may force the program to produce a suitable replacement later.

We can choose the vertices to charge after seeing the program. This changes what must be proved from a statement about every prefix to an existence statement inside each complete program.

## The deletion lemma

Write $S$ for inputs, $T$ for the targets missing from $S$, $n=|T|$ and $F=S\cup T$. Retain the first production of each distinct value, with no register limit. The distinct values outside $F$ are the helpers. A program with $k$ helpers costs at least $n+k$.

Fix a nonempty set $U\subseteq T$ certified by the [pin tests](pins.md) and the [signed relation test](walks.md) with $r\ge4$. Here we use distance at least three between marks. For $j\ge1$ let $Z_j$ contain the positive magnitudes of signed sums of one to $j$ **distinct** labels in $U$. Write $Z_j^{(-i)}$ for the same set with label $i$ excluded. The original pins $P_i$ include the full permitted progressions of division numerators.

Declare a helper $x$ **forbidden** if any of the following conditions hold.

- It is in any $P_i$.
- $2x\in Z_4$.
- $2x=|\pm2a\pm b\pm c|$ for three distinct labels in $U$.
- $x=|v\pm z|$ for some $v\in P_i$ and $z\in Z_3^{(-i)}$.

Two distinct helpers $x,y$ conflict if $x+y$ or $|x-y|$ belongs to $Z_4$. A set $A$ is compatible if it contains no forbidden helper and no conflicting pair.

**Claim.** If a solution contains a compatible set $A$ of $H$ helpers, the remaining $k-H$ helpers support all $|U|$ labels as edges or marks under the original distance-three assumptions.

To see this, use the equations at the actual first productions of the targets. The old pin rules still apply, including their prerequisite exclusions. An old mark cannot be among the removed vertices. A signed edge cannot lose both endpoints. If it loses just one endpoint $e$, retain its label $a$ as a new mark at $|a\pm e|$.

1. A double edge with labels $b,c$ touching that new mark would give $2e=|\pm2a\pm b\pm c|$.
2. Two new marks coinciding or connected by a path of one or two edges would put $|\pm e\pm f|$ in $Z_4$. Their owners and the path labels are distinct. Their signed sum is nonzero by the relation test. If $e=f$, this is the test on $2e$.
3. A new mark at distance at most two from an old mark of owner $i$ would put its removed endpoint in $|v\pm Z_3^{(-i)}|$.

All other restrictions survive deletion. The old prerequisite exclusions use the order of target production. The new argument places no restriction on where in that order the selected helpers were produced. In particular a helper chosen late in the program can be charged in place of one that failed the prefix test.

Let $B_r(j)$ be the upper bound on the number of labels supported on $j$ vertices from the [walk calculation](walks.md), with any independently proved refinements. If **every** solution contains such an $A$, then its instruction count is at least

$$
n + H + \min\{j\ge0:B_r(j)\ge |U|\}.
$$

A certificate for the existence of $A$ and the extremal graph calculation are separate parts of this inequality.

## A monotone relaxation

For compatible $A$ let $D(A)$ include every target, every forbidden helper, and every helper conflicting with some member of $A$. Define $C(A)$ as the least set containing $S\cup A$ closed under legal arithmetic instructions **whose result belongs to** $D(A)$. Operands may coincide. Every result must be a positive integer within the puzzle limit. All these sets are finite.

If $A\subseteq A'$ then $D(A)\subseteq D(A')$ and $C(A)\subseteq C(A')$. Enlarging the list of chosen helpers can turn a previously expensive value into a free one.

Start at $A=\varnothing$ and branch on the distinct results $x\notin C(A)$ of a single legal instruction on $C(A)$. Each such $x$ is a compatible new helper. If the closure already contains every target at some state of size less than $H$, the test is inconclusive. Stop a branch successfully once it has $H$ helpers.

**Proof of the test.** Suppose a complete solution has no compatible set of size $H$. Maintain $A$ inside this solution. Whenever a target is missing from $C(A)$, take the first instruction in the solution whose result lies outside $C(A)$. Its operands lie in the closure. Its result would already be present if it belonged to $D(A)$. Thus this instruction supplies a legal next choice, also inside the solution. This process must reach a complete closure before size $H$, since otherwise it builds the excluded set. Ruling out every such closure proves the lower bound.

A free closure can combine values from incompatible continuations. This only enlarges the relaxation. A complete closure supplies no upper bound.

### Visiting each set once

Keep offered results in the order in which they first become attainable. Choosing entry $i$ prevents earlier unchosen entries from ever being **chosen** on that branch. Preserve the entries themselves. If one of them starts conflicting with a chosen value, it must be admitted for free, and all instructions using it must be reconsidered.

For any attainable compatible final set $A^*$, choose its earliest currently offered unchosen member. If the current set is a proper subset of $A^*$, take the first missing member in an original construction of $A^*$. The smaller closure used for that instruction is contained in the current one. The missing member remains compatible and therefore remains eligible. Thus the greedy order always completes and permanently skips no needed choice. It is the only branch that can finish with this exact set. This argument also works for ordinary attainable sets by omitting the free closure.

## A faster test for the first obstruction

There is an intermediate test between requiring a perfect prefix and exploring the full relaxation. Enumerate attainable sets of at most $H$ distinct non-input values. A defect consists of one target, one forbidden helper or a conflicting pair. If there is any defect before size $H$, leave this test inconclusive.

A solution with fewer than $H$ results is now impossible because it must reach a target. Consider the first $H$ results of a solution as an unordered set $Q$. In the defect-free case charge all of $Q$. Otherwise, in its canonical order the first $H-1$ results form a compatible set $A$. Give away all of $Q$, then close $S\cup Q$ using $D(A)$. If a target is missing, the same first-exit argument gives one further compatible helper from the solution. It is enough to verify this for every defective $Q$. A different canonical recipe for members of $Q$ does not change the fact that the actual solution contains them.

For efficiency, let $s$ count results with no consumers so far. An additional instruction introduces a result and consumes at most two such values, so $s$ can decrease by at most one. In a minimal witness for a defect, every final unused result belongs to the one or two designated endpoints. Otherwise delete that result and obtain a shorter witness. Thus with $j$ instructions remaining one may prune when $s>j+1$ in the unary pass, or $s>j+2$ in the pair pass.

If the last step leaves a previously unused result with no consumer, that result must be the other member of a pair. With no such survivor, test every earlier result against the last one. A minimal unary witness ends with no previous unused result. These tests cover all first defects, since any defective set of size $H$ is minimal when no smaller defect exists.

## Checks and limitations

The finite checker treats any unfinished closure or search as inconclusive. It constructs the extra prohibitions from the inherited label masks, using fresh factor lists and residue classes for the division progressions. A label test on an inherited superset continues to hold after taking a subset. The proof also depends on the original pin and relation hypotheses for that mask.

For a separate small-instance check we generated the signed words directly, expanded the permitted division lists, and enumerated ordinary sets or entire layers of paid sets, merging duplicates. On 10,231 completed comparisons the monotone test agreed with the layer enumeration. For successful cases we also compared the number of distinct states. A separate test of the first-obstruction procedure included defects caused by targets and by pairs. These are implementation checks. The bounds themselves use the complete finite tests for the retained instances.
