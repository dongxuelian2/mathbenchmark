# Which public programs matter?

[Run s02](s02.md) · [Search after merging](exchange.md)

The unit of comparison is a **source snapshot**. A notebook at two observed versions contributes two snapshots. Multiple files or multiple alternative programs in one snapshot do not give that source extra votes. The capture closed on 26 December 2026 with the comparison computed at 14:34 UTC. It covers accessible artifacts found in the searches. Some published notebooks have no retrievable outputs. Reported lengths alone do not qualify as programs.

| Origin | Snapshots | Distinct references | Some replayable rows | Complete coverage | Shortest single CSV |
|---|---:|---:|---:|---:|---:|
| Kaggle Code | 982 | 897 | 803 | 801 | 123,728 |
| Kaggle Datasets | 421 | 347 | 348 | 337 | 123,728 |
| GitHub | 80 | 73 | 21 | 21 | 123,726 |
| Total | 1,483 | 1,317 | 1,172 | 1,159 | 123,726 |

Count each distinct artifact once by content, while keeping all its source memberships. The 2,894 file observations reduce to 2,046 artifacts, including 1,655 distinct complete CSVs with 1,005 length vectors. The library contained 159,627 distinct validated programs across the puzzles. A partial artifact can matter for a particular puzzle without receiving a total score.

## Score and alternative constructions

For each source, take its best available length on each puzzle. Keep the actual programs at all tied minima. The table compares selected sources using the same metric. The last column counts distinct pairs of puzzle and paid-value set among globally shortest **public** rows, excluding the one set per puzzle selected for the public merge. It measures alternatives available to the synthesis step.

| Snapshot | Within-source total | Rows at public minimum | Extra tied value sets |
|---|---:|---:|---:|
| [yunchuan153](https://github.com/yunchuan153/santa-2026-follow/blob/cd197c74a8528a71590625f431ddc3471e6cc483/best_from_public.csv) | 123,726 | 998 | 0 |
| [Alex Chilton, v1536](https://www.kaggle.com/code/alexchilton/rudolph-the-red-nosed-register-allocator/versions/1536) | 123,728 | 997 | 241 |
| [ozertuu, v322](https://www.kaggle.com/datasets/ozertuu/santa-2026-sota-portfolio-programs/versions/322) | 123,728 | 997 | 13 |
| [adiltajdar, v1](https://www.kaggle.com/code/adiltajdar/santa-2026-recombination-v4/versions/1) | 123,730 | 995 | 241 |
| [jone520, v2](https://www.kaggle.com/datasets/jone520/santa-2026-123731-programs-and-search-source/versions/2) | 123,731 | 994 | 394 |
| [ghazarosbarseghyan91, v242](https://www.kaggle.com/datasets/ghazarosbarseghyan91/santa-2026-program-pool/versions/242) | 123,748 | 984 | 3,736 |
| [hanifnoerrofiq, v39](https://www.kaggle.com/code/hanifnoerrofiq/santa-2026-elf-calculator-verified-portfolio/versions/39) | 123,764 | 970 | 13 |
| [Valentin Proux](https://github.com/valentinproux/santa-2026-elf-calculator/tree/12bf2ca6c0853cb5cec863ce170edfffb5dfeeaf) | 123,806 | 939 | 177 |
| [michaeljan](https://www.kaggle.com/code/michaeljan/notebooka0e9b85060) | 123,809 | 940 | 17 |
| [xaxipirulazo, v12](https://www.kaggle.com/datasets/xaxipirulazo/santa-2026-frontier-lineage-bank/versions/12) | 123,850 | 919 | 3,735 |
| [Thecnfor](https://github.com/Thecnfor/santa-2026/tree/7b3c99d7f690bf21a93f5ef9c567dd1d055623dc) | 124,145 | 749 | 1,774 |
| [jtheyogi, v14](https://www.kaggle.com/datasets/jtheyogi/santa-2026-apex-lineage-bank/versions/14) | 124,925 | 541 | 563 |

A paid-value set takes the first definition of each integer and follows dependencies back from the targets. A graph additionally records the operation and operands for each retained integer, normalizing operand order for commutative operations. An instruction stream also records register names and order. We compare the **executed** lengths before these projections. Storage can make a repeated computation necessary.

## How many sources are necessary?

For each demand $d$ let $A_d$ be the set of sources containing it. A portfolio $X$ works if $X\cap A_d\ne\emptyset$ for every demand. Each family of pairwise disjoint $A_d$ gives a lower bound on $|X|$. Conversely an actual cover is an upper bound. For all four objectives the two numbers agreed.

| Required coverage | Demands | Disjoint witness | Cover found |
|---|---:|---:|---:|
| A shortest public program per puzzle | 1,000 | 3 | 3 |
| Every tied paid-value set | 11,103 | 29 | 29 |
| Every tied arithmetic graph | 14,638 | 56 | 56 |
| Every tied instruction stream | 27,178 | 96 | 96 |

For score alone the winning file from yunchuan153 needs exactly two changes. Puzzle 101 saves one instruction from michaeljan and puzzle 552 saves one from Valentin Proux. Within the capture these are the only suppliers of those respective minima. Neither supplies the minimum on puzzle 497, which needs a third source. This proves the three-source result and gives **123,724**. All 11,103 tied paid-value sets were represented in subsequent search inputs. The search effort per set varied.

## Credit without counting copies

Collapse identical length vectors, including missing entries, to 610 profiles. Let $b_i$ be the independent [s01](s01.md#v55) length and $g_{ij}=\max(0,b_i-\ell_{ij})$, taking a missing entry as zero savings. For each integer level $q\ge1$ give one unit of credit to the first profile in a random order with $g_{ij}\ge q$. The expected contribution of profile $j$ is

$$
\sum_i\sum_{q=1}^{g_{ij}}\frac{1}{|\{s:g_{is}\ge q\}|}.
$$

This is the average marginal saving over all profile orders. Its sum is 6,348, the difference between the independent score and the merge that may also keep independent rows. Shared upstream work and correlated profiles make it unsuitable for assigning authorship.

For diversity, collapse sources by the sets of tied paid-value sets they supply. This gives 695 profiles. Divide each of the 10,103 alternative sets equally among its suppliers in this second population. Under this measure xaxipirulazo v12 receives about 3,157.14 units. Two successful reductions, on puzzles 318 and 475, started from programs present in this bank. Discarding a source for its total score alone would have lost this route to both improvements.

A full length vector and a table of scores do not reveal how a program was obtained. These comparisons evaluate the available outputs. Comparing the underlying solvers with identical compute would require a separate controlled experiment.
