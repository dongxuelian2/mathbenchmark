# Recording a benchmark run

- Read the task README and existing checkpoints before work. Use the current run ID for continuations, or a fresh ID for a new experiment.
- Record the first validated solution, each meaningful budget checkpoint and the final result. Include unsuccessful search costs. Use the provider's cumulative counters or complete per-turn logs as described in the README. Use unknown when counters are unavailable.
- Keep independent work separate from work informed by community solutions. When continuing into the open track, carry forward all prior costs.
- Pair each official score with its rank, team count and observation time from the same leaderboard snapshot. Keep local scores separate. Record only our results in checkpoints.csv.
- Update the overview when a best official result changes. Keep source references, hardware and runtime with the run notes. Keep raw logs, private data and competition files out of Git.
- Run python -m unittest and review the task report before publishing changes.
