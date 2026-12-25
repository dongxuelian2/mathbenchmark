# Santa 2026 · The Elf Calculator

[Evaluation](https://www.kaggle.com/competitions/santa-2026/overview/evaluation) · [Leaderboard](https://www.kaggle.com/competitions/santa-2026/leaderboard) · [Checkpoints](checkpoints.csv)

Minimize the total number of arithmetic instructions across 1,000 puzzles with 48 registers each. A valid result covers every target in every puzzle. Kaggle uses one leaderboard. A locally replayed solution gives an exact score once the validator agrees with the official rules. Record rank only after a scored submission.

## First run

Use `s01` for the first independent attempt. Save each validated solver revision with its measured cumulative usage. Capture the first valid program set, then aim for 50k, 100k, 250k, 500k and 1M tokens. Keep the same score when additional effort yields no improvement. For an open continuation, preserve the same run ID and cumulative counters, switch tracks and document public inputs.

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

The first-party ledger starts empty. No competitor's score is counted as our own.
