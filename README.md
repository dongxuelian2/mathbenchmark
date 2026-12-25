# mathbenchmark

How far does a fixed token budget take us on a mathematical modeling problem? Each checkpoint pairs cumulative model usage with a validated score and, when available, a dated leaderboard position.

| Competition | Objective | Best recorded result | Rank / teams | Top % | Tokens |
|---|---|---:|---:|---:|---:|
| [TrafficFlowBench 2026](trafficflow-2026/) · [research repository](https://github.com/dongxuelian2/trafficflow-research) | Maximize total | 0.84029 private | 462 / 802 | 57.61% | Unknown |
| [Santa 2026](santa-2026/) · [independent run](santa-2026/s01.md) | Minimize instructions | [130,070 local](santa-2026/s01.md#v55) | — | — | 168,498,190 |

TrafficFlowBench preserves the historical competition result. Santa records a measured token curve using local validation. Each competition directory contains its own checkpoint CSV.

## Read the results

Run from the repository root with Python 3.10+ and the standard library.

```sh
python bench.py trafficflow-2026 report
python bench.py santa-2026 report --budgets 50000 100000 250000 500000 1000000
python -m unittest
```

For a budget **B**, take the best validated score observed at or below **B** within the same run, resource track and board. Each row shows the actual tokens used by the selected checkpoint. Ties retain the earliest logged observation. A blank result means no measured checkpoint qualified. The table describes observed performance, with no extrapolation beyond the runs.

## Measurement protocol

1. Start a fresh run when work on the problem begins. Include planning, implementation, reviews, failed attempts and all participating models. Keep repository setup separate. Use a new run ID for a fresh start.
2. Record **cumulative input + output tokens**. Count cached input once within input and reasoning once within output when included by the provider. Use a consistent model identifier, including version and effort where available. Record compute time and hardware in the run notes linked by `ref` so extra search time remains visible.
3. Save the first valid score and checkpoints around **50k, 100k, 250k, 500k and 1M** tokens. Retain flat and worse attempts. Use actual counters even when a turn crosses a budget. Missing usage stays unknown and is excluded from budget comparisons.
4. Freeze the **independent** result before consulting other entrants' code or solutions. The **open** track can build on public work permitted by the competition. Carry forward the full token cost of any inherited work. Cite the sources and record the imported baseline separately.
5. Record the score, official rank and scored team count together. **Top % = 100 × rank / teams**. Keep the published rank for ties. A live rank can change even with a fixed score. Compare runs on a common board snapshot where possible.

See [Santa recording instructions](santa-2026/) for the one-command workflow. Store only aggregate counters and public references here. Keep logs, prompts, credentials, competition data and submissions local.
