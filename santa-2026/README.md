# Santa 2026 · The Elf Calculator

[Evaluation](https://www.kaggle.com/competitions/santa-2026/overview/evaluation) · [Leaderboard](https://www.kaggle.com/competitions/santa-2026/leaderboard) · [Checkpoints](checkpoints.csv)

Minimize the total number of arithmetic instructions across 1,000 puzzles with 48 registers each. A valid result covers every target in every puzzle. Kaggle uses one leaderboard. A locally replayed solution gives an exact score once the validator agrees with the official rules. Record rank only after a scored submission.

## Results

Kaggle scored [s02](s02.md) at **123,703**. The live rank was **477 / 7,647** (top 6.24%) on 26 December 2026 at 15:02:28 UTC, submission 60505335.

| Run | Track | First local score | Best local score | Proven lower bound | Puzzles solved to optimality |
|---|---|---:|---:|---:|---:|
| [s01](s01.md) | Independent | 327,022 | [130,070](s01.md#v55) | 43,518 | 17 / 1,000 |
| [s02](s02.md) | Open | 123,761 | [123,703](s02.md#n32) | 44,822 | 25 / 1,000 |

The independent run had no official submission. Its [construction methods](search.md) and [lower-bound arguments](math.md) are the starting point for s02. The [public comparison](portfolios.md) gives a verified per-puzzle merge at 123,724. Keeping two independent improvements saved another two steps. [Recombining the arithmetic graphs](exchange.md) saved 19 more.

The open run improves lower bounds by counting [cyclic cores](kernel.md), [affine paths](affine.md) and [compatible helpers](compatible.md). [Exact suffix searches](suffix.md) certify eight additional optimal lengths.

Both runs recorded gpt-6.3-astra (persistent). The first independent replay used 7,121,477 cumulative tokens. The open continuation carries forward the independent costs. Use explicit budgets to compare the measured checkpoints.

```sh
python bench.py santa-2026 report --budgets 8000000 64000000 169000000 200000000 400000000 600000000 750000000
```

## Continuing the benchmark

Use a new run ID for a fresh experiment. Carry forward the run ID and measured costs for a continuation. Record the model shown by the client, its version and reasoning setting when known. If several models collaborate, list them together and describe their roles in the run notes.

Capture the first valid solution, each submission and the final result. Keep the rank, team count and observation time together. When using public solutions, switch to the open track and cite the inputs.

### Recording a checkpoint

Replace the shell variables below with observed values. Run from the repository root. The command appends a row and prints an updated report.

```sh
python bench.py santa-2026 add --run s01 --track independent \
  --model "$MODEL" --score "$STEPS" \
  --board live --rank "$RANK" --teams "$TEAMS" --ref "$SUBMISSION_ID"
```

- **Optional usage.** Omit usage flags when counters are unavailable. Add `--logs local/s01/*.jsonl` to supply the complete set of disjoint per-turn JSONL files for this run up to the checkpoint. The reader sums `usage.input_tokens` and `usage.output_tokens` from `turn.completed` events. Each event must report a delta. Only counters enter the CSV.
- **Manual counters.** Add `--counts "$INPUT" "$OUTPUT"` for cumulative provider totals. Leave incomplete totals blank.
- **Local evaluation.** Use `--board local`, omit rank and teams, and put the solver commit or run reference in `--ref`. Only log verified programs.
- **Time.** The default timestamp is the current UTC time. Supply `--at` with an ISO 8601 timestamp when transcribing an earlier observation.

```sh
python bench.py santa-2026 report
```
