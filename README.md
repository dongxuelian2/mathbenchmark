# mathbenchmark

Competition results by AI model, experiment and date. Each official score is paired with the team's rank and the size of the field at that observation.

| Competition | AI model | Score | Rank / teams | Top % |
|---|---|---:|---:|---:|
| [TrafficFlowBench 2026](trafficflow-2026/) · [research repository](https://github.com/dongxuelian2/trafficflow-research) | GPT-6 Sol (recalled, version unverified) | 0.84029 · final private ↑ | 462 / 802 | 57.61% |
| [Santa 2026](santa-2026/) · [leaderboard](https://www.kaggle.com/competitions/santa-2026/leaderboard) | gpt-6.3-astra (persistent) | [123,703 · open, live ↓](santa-2026/s02.md) | 477 / 7,647 | 6.24% |

Santa 2026 was observed on 26 December 2026 at 15:02:28 UTC. The [independent result](santa-2026/s01.md#v55) remains separate at 130,070 locally.

**Top %** is the published rank divided by the number of scored teams, expressed as a percentage. Lower is better. A live placement can change even when the score stays fixed.

## Compare runs

Run from the repository root with Python 3.10+ and the standard library.

```sh
python bench.py trafficflow-2026 report
python bench.py santa-2026 report
python -m unittest
```

- Record the assistant model, version and reasoning setting when available. Label uncertain versions. For a collaborative run, list the model combination and document each role.
- Use a new run ID for a fresh attempt. Record the first valid result, every official submission and the final result. Keep local evaluations separate from leaderboard observations.
- Freeze independent results before using community solutions. Label continuations using public solutions as open and cite the sources. Document inherited work, hardware and search time when comparing runs.
- Compare model changes on the same task and board under similar conditions. Cross-competition ranks describe performance in different fields.

## Optional token analysis

[Recording instructions](santa-2026/) cover manual counters and local usage logs. Count cumulative input plus output across all contributing models, including failed attempts. Cached input and reasoning already included in those totals count once. Leave usage blank if complete counters are unavailable.

Pass custom limits to `report --budgets` to see the best measured result at or below each limit within each model, run, track and board. The report shows actual usage and skips unmeasured checkpoints in this calculation. No fixed token milestones are required.

Store only aggregate counters and public references here. Keep raw logs, prompts, credentials, competition data and submissions local.
