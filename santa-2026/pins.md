# Pinning a helper to a finite set of integers

This test for a short program uses the same [signed graph inequality](paths.md) as the additive bound. It also accounts for multiplication and division on that graph. For the necessary conditions below, start with an unlimited supply of registers. Deduplicate the arithmetic graph by first writes. Distinct helper vertices are the intermediate **values** outside the initial set $S$ and the target set $T$. If a program has $m$ instructions it has at most $k=m-|T\setminus S|$ such vertices.

## From instructions to marks

Set $F=S\cup T$. Select a subset $U$ of missing targets. Throughout this argument, every member of $F$ remains a possible operand even if its label has been excluded from $U$. Discard any label that can be produced by two members of $F$ other than itself. Consider the first write of a remaining label $t$.

- Two distinct helpers with addition or subtraction give a signed edge on those vertices, labelled by $t$.
- With just one helper and one $d\in F\setminus\{t\}$, mark the helper. Its value is one of $|t-d|,t+d,td,t/d,d/t$. Keep only valid integers through $L$ outside $F$. Record $d$ as a prerequisite for this possibility.
- Doubling or squaring a helper pins its value to $t/2$ or $\sqrt t$ respectively. Self-division only makes 1, which is already possible from two copies of a starting value.
- For a product of two helpers, mark the larger operand. Enumerate $t/y$ over divisors $y\le\sqrt{t}$, requiring both factors outside $F$.
- For exact division of two helpers, mark the numerator. Enumerate $ty$ for $2\le y\le L/t$, requiring both operands outside $F$. The case $y=1$ would already need $t$.

Call the resulting candidate values $P_t$. Keep a prerequisite only when all routes producing the same pin require the same prior operand. In particular, two pins requiring each other's targets cannot both describe first writes. The other cases deliberately allow dependencies that may turn out to be impossible. Initially capping $L/t$ at 160 only limits which labels enter $U$. A label outside this range is skipped entirely, so the lists for retained labels are complete.

## A checkable subset

Accept $U$ if it satisfies all of the following tests.

1. There is no nonzero signed relation of length at most six on $U$, with repetition allowed. Cancel opposite equal terms and check uniqueness of all signed sums of up to three terms, including zero.
2. For distinct $i,j,\ell\in U$ and $v\in P_i$, require $2v\ne\pm j\pm\ell$ for every sign choice.
3. At a mark of label $i$, list $|v+u|$ for every $v\in P_i$ and $u\in\{0\}\cup\{\pm j:j\in U\setminus\{i\}\}$. Record the support $\{i\}$ or $\{i,|u|\}$. Equal list values with disjoint supports are forbidden, except when the two pins require each other's targets.

In the third test the first term is a **label**, so $i$ itself denotes its target integer. The experiment starts with all eligible labels, removes labels hitting many obstructions, and reruns the full test on the remaining set. Any passing subset is a valid witness.

By the first test, for a pair of distinct vertices at most two simple paths of length at most three can connect them. Three paths would include two with the same endpoint sign, giving a nonzero relation on their distinct edge sets. The second test prevents a double edge from touching a marked vertex. The two equations of a double edge must have different relative signs, so eliminating the other endpoint would express twice the marked value with the two labels. The third test rules out two marks on one vertex, adjacent marks, and marks at distance two. For a path of two edges, both lists would contain the value of the middle vertex.

Every selected label thus contributes either one edge or one mark under exactly the degree restrictions of the [six-term test](paths.md). If $f(k)$ bounds the number of edges plus marks on $k$ vertices, it follows that

$$
|U|\le f(k).
$$

There is no extra allowance for multiplicative rows here. The marking options for a full multiplication or division already paid for that equation.

## Marks forced by early growth

Select $B\ge 0$ so that every label in $U$ and every positive pairwise difference of labels exceeds $2B$. Also require every pin $v\in P_i$ to exceed $B$. For a sum $s$ of one or two signed labels distinct from one another and from $i$, require $|v-s|$ to be zero or greater than $B$.

Suppose the [record growth bound](math.md) ensures the first $h$ non-target vertices all have values at most $B$. Use $h=0$ for an empty subset. Otherwise a selected target exceeds the early record, so the graph must reach the specified prefix. Mark each of those early vertices as well.

- None could have a pin mark. A path of one or two edges between two early vertices, or a double edge incident to one, would violate the $2B$ test.
- A path of at most two edges to a pin would make the early value $|v-s|$. The zero case is harmless because helpers are positive.

The augmented marks satisfy the same restrictions. With isolated vertices allowed as padding, the resulting necessary condition is

$$
|U|+h\le f(k).
$$

One can choose $B$ by sorting signed sums and checking nearest distinct values. All comparisons and divisibility tests use integers. These certificates bound the instruction count of any program regardless of its register schedule.


## Removing the label cutoff

For small $t$ the list of possible division numerators can be long. Keep it as a progression $x=ta$ with $2\le a\le \lfloor L/t\rfloor$. For this case neither operand belongs to $F$. If one does, the fixed lists above already handle the instruction. The same three tests now apply without a cutoff on the labels.

Let $z$ be zero, a single label, or the magnitude of a signed sum of two distinct labels. Use only labels other than the owners of the pins. For a fixed pin $v$ and a progression $ta$, a short connection requires $ta=|v\pm z|$. Grouping the fixed pins by residue modulo $t$ makes these tests inexpensive. For two progressions $ta$ and $ub$, a necessary equality is

$$
ub=|ta\pm z|.
$$

With $g=\gcd(t,u)$ this requires $g\mid z$. In that case solve $(t/g)a\equiv\pm z/g\pmod{u/g}$ and intersect the resulting progression with the allowed interval for $a$. Modulus 1 permits every integer. Check the second operand and the exclusions from $F$ for the surviving choices. If a list of candidates is not exhausted, conservatively declare a conflict. Test $2ta=z$ separately for the double-edge condition.

For the early marks it is safe to include all multiples in the interval, even if one of the operands belongs to $F$. The minimum positive distance from a signed sum to that progression is found at its nearest allowed multiples, including the adjacent ones when there is an exact equality. Positive sums suffice because the zero offset is tested too. This gives an integer check on all small-helper exclusions. A final pass on the retained labels is necessary, since a run of tied signed sums may have changed after deletions.
