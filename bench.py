"""Compare scores and placements by AI model, run, track and board."""
import argparse
import csv
from datetime import datetime, timezone
from decimal import Decimal
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TASKS = {"santa-2026": min, "trafficflow-2026": max}
FIELDS = "run,track,observed_at,model,input_tokens,output_tokens,score,board,rank,teams,ref".split(",")


def usage(paths):
    """Read per-turn deltas only. Ignore prompt text and agent messages."""
    seen = set()
    inputs = outputs = 0
    for path in paths:
        file = Path(path).resolve()
        if file in seen:
            raise ValueError("duplicate usage log")
        seen.add(file)
        turns = pending = 0
        with file.open(encoding="utf-8-sig") as stream:
            for line in stream:
                if not line.strip():
                    continue
                event = json.loads(line)
                kind = event.get("type")
                if kind == "turn.started":
                    pending += 1
                if kind in ("turn.failed", "error"):
                    raise ValueError("incomplete usage, reconcile counters manually")
                if kind != "turn.completed":
                    continue
                counts = event.get("usage") or {}
                a, b = counts.get("input_tokens"), counts.get("output_tokens")
                if any(type(v) is not int or v < 0 for v in (a, b)):
                    raise ValueError("missing or invalid turn counters")
                inputs += a
                outputs += b
                turns += 1
                pending = max(0, pending - 1)
        if not turns or pending:
            raise ValueError("empty or unfinished usage log")
    return inputs, outputs


def tokens(row):
    if row["input_tokens"] == row["output_tokens"] == "":
        return None
    a, b = int(row["input_tokens"]), int(row["output_tokens"])
    if min(a, b) < 0:
        raise ValueError("negative token count")
    return a + b


def placement(row):
    if not row["rank"] and not row["teams"]:
        return "—"
    rank, teams = int(row["rank"]), int(row["teams"])
    if not 1 <= rank <= teams:
        raise ValueError("expected 1 <= rank <= teams")
    return f"{rank}/{teams} (top {100 * rank / teams:.2f}%)"


def group(row):
    return row["model"], row["run"], row["track"], row["board"]


def validate(rows, task):
    previous = {}
    for row in rows:
        if set(row) != set(FIELDS) or None in row.values():
            raise ValueError("incorrect CSV columns")
        if not all(row[k].strip() for k in ("model", "run", "track", "board", "ref")):
            raise ValueError("missing identifier")
        score = Decimal(row["score"])
        if not score.is_finite() or score < 0:
            raise ValueError("invalid score")
        if task == "santa-2026" and (not row["score"].isdigit() or score <= 0):
            raise ValueError("expected a positive instruction count")
        placement(row)
        if row["board"] == "local" and row["rank"]:
            raise ValueError("a local score has no official rank")
        if tokens(row) is None:
            continue
        if not row["observed_at"]:
            raise ValueError("measured runs need a timestamp")
        counts = int(row["input_tokens"]), int(row["output_tokens"])
        key = row["run"]
        if any(a < b for a, b in zip(counts, previous.get(key, (0, 0)))):
            raise ValueError("cumulative counts decreased within a run")
        previous[key] = counts


def best_at(rows, limit, choose):
    eligible = [r for r in rows if tokens(r) is not None and tokens(r) <= limit]
    return choose(eligible, key=lambda r: Decimal(r["score"]), default=None)


def report(rows, task, budgets=()):
    print(f"# {task} · {'lower' if TASKS[task] is min else 'higher'} is better")
    if not rows:
        print("No checkpoints yet.")
    for key in dict.fromkeys(map(group, rows)):
        series = [row for row in rows if group(row) == key]
        print("\n## " + " / ".join(key))
        show_tokens = any(tokens(r) is not None for r in series)
        print("| Observed | Score | Placement | Reference |" + (" Tokens |" if show_tokens else ""))
        print("|---|---:|---|---|" + ("---:|" if show_tokens else ""))
        for r in series:
            n = tokens(r)
            count = "—" if n is None else f"{n:,}"
            print(f"| {r['observed_at'] or '—'} | {r['score']} | {placement(r)} | {r['ref']} |"
                  + (f" {count} |" if show_tokens else ""))
        if not budgets or not show_tokens:
            continue
        print("\n| Budget | Tokens used | Best observed | Placement at observation |")
        print("|---:|---:|---:|---|")
        for cap in budgets:
            r = best_at(series, cap, TASKS[task])
            if r is None:
                print(f"| {cap:,} | — | — | — |")
            else:
                print(f"| {cap:,} | {tokens(r):,} | {r['score']} | {placement(r)} |")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", choices=TASKS)
    commands = parser.add_subparsers(dest="action", required=True)
    show = commands.add_parser("report")
    show.add_argument("--budgets", nargs="+", type=int, default=())
    add = commands.add_parser("add")
    for key in ("run", "model", "score", "ref"):
        add.add_argument("--" + key, required=True)
    add.add_argument("--track", choices=["independent", "open"], required=True)
    add.add_argument("--board", choices=["local", "live", "public", "private"], required=True)
    add.add_argument("--rank", default="")
    add.add_argument("--teams", default="")
    add.add_argument("--at", help="UTC observation time, defaults to now")
    source = add.add_mutually_exclusive_group()
    source.add_argument("--counts", nargs=2, type=int, metavar=("INPUT", "OUTPUT"))
    source.add_argument("--logs", nargs="+", type=Path)
    source.add_argument("--unknown", action="store_true")
    args = parser.parse_args()
    path = ROOT / args.task / "checkpoints.csv"
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != FIELDS:
            parser.error("unexpected header")
        rows = list(reader)
    try:
        validate(rows, args.task)
        if args.action == "add":
            a, b = usage(args.logs) if args.logs else args.counts or ("", "")
            stamp = args.at or datetime.now(timezone.utc).isoformat(timespec="seconds")
            row = dict(zip(FIELDS, [args.run, args.track, stamp, args.model, str(a),
                                    str(b), args.score, args.board, args.rank, args.teams, args.ref]))
            rows.append(row)
            validate(rows, args.task)
            with path.open("a", encoding="utf-8", newline="") as stream:
                csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n").writerow(row)
        report(rows, args.task, getattr(args, "budgets", ()))
    except (ValueError, ArithmeticError, OSError) as err:
        parser.error(str(err))


if __name__ == "__main__":
    main()
