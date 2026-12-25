# Santa 2026 · The Elf Calculator

[Evaluation](https://www.kaggle.com/competitions/santa-2026/overview/evaluation) · [Leaderboard](https://www.kaggle.com/competitions/santa-2026/leaderboard) · [Checkpoints](checkpoints.csv)

Minimize the total number of arithmetic instructions across 1,000 puzzles with 48 registers each. A valid result covers every target in every puzzle. Kaggle uses one leaderboard. A locally replayed solution gives an exact score once the validator agrees with the official rules. Record rank only after a scored submission.

## Independent run

| Run | First local score | Best local score | Proven lower bound | Puzzles solved to optimality |
|---|---:|---:|---:|---:|
| [s01](s01.md) | 327,022 | [130,070](s01.md#v55) | 43,518 | 17 / 1,000 |

All scores here were verified locally. No submission or official placement is recorded. See the [run notes](s01.md), [construction methods](search.md) and [lower-bound arguments](math.md).

The first validated program set used 7,121,477 cumulative tokens. The default budgets all precede this measurement. To see the observed curve, include larger budgets.

```sh
python bench.py santa-2026 report --budgets 8000000 16000000 32000000 64000000 128000000 169000000
```

## Continuing the benchmark

Carry forward the run ID and costs when continuing the same search. If consulting other entrants' solutions, first freeze the independent result and switch to the open track. Use a fresh run ID for a new experiment.

### Recording a checkpoint

Replace the shell variables below with observed values. Run from the repository root. The command appends a row and prints an updated report.

```sh
python bench.py santa-2026 add --run s01 --track independent \
  --model "$MODEL" --logs local/s01/*.jsonl --score "$STEPS" \
  --board live --rank "$RANK" --teams "$TEAMS" --ref "$SUBMISSION_ID"
```

- **Logs.** Supply the complete set of disjoint per-turn JSONL files for this run up to the checkpoint. The reader sums `usage.input_tokens` and `usage.output_tokens` from `turn.completed` events. Each event must report a delta. Only counters enter the CSV.
- **Manual counters.** Replace `--logs local/s01/*.jsonl` with `--counts "$INPUT" "$OUTPUT"` for cumulative provider totals. If coverage is incomplete, use `--unknown` until reconciled.
- **Local evaluation.** Use `--board local`, omit rank and teams, and put the solver commit or run reference in `--ref`. Only log verified programs.
- **Time.** The default timestamp is the current UTC time. Supply `--at` with an ISO 8601 timestamp when transcribing an earlier observation.

```sh
python bench.py santa-2026 report
```
