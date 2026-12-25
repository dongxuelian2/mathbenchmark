import json
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import bench


def entry(n, score):
    return dict(zip(bench.FIELDS, ["trial", "independent", "2026-12-25T00:00:00Z",
                                  "test", str(n), "0", str(score), "live", "2", "20", "test"]))


class BenchmarkTests(unittest.TestCase):
    def test_caps_and_objectives(self):
        rows = [entry(50, 90), entry(80, 85), entry(90, 88), entry(105, 81)]
        self.assertIsNone(bench.best_at(rows, 49, min))
        self.assertIs(bench.best_at(rows, 50, min), rows[0])
        self.assertIs(bench.best_at(rows, 100, min), rows[1])
        self.assertIs(bench.best_at(rows, 100, max), rows[0])

    def test_unknown_usage(self):
        r = dict(entry(10, 1), input_tokens="", output_tokens="")
        self.assertIsNone(bench.best_at([r], 100, min))

    def test_placement(self):
        self.assertEqual(bench.placement(entry(1, 1)), "2/20 (top 10.00%)")
        with self.assertRaises(ValueError):
            bench.placement(dict(entry(1, 1), teams="1"))

    def test_decreasing_usage(self):
        with self.assertRaises(ValueError):
            bench.validate([entry(30, 50), entry(25, 45)], "santa-2026")

    def test_model_groups(self):
        r = entry(100, 10)
        self.assertNotEqual(bench.group(r), bench.group(dict(r, model="another")))
        with self.assertRaises(ValueError):
            bench.validate([dict(r, model=" ", input_tokens="", output_tokens="")], "santa-2026")

    def test_add_without_counters(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            path = root / "santa-2026" / "checkpoints.csv"
            path.parent.mkdir()
            path.write_text(",".join(bench.FIELDS) + "\n", encoding="utf-8")
            args = ["bench.py", "santa-2026", "add", "--run", "r1", "--model", "test-model",
                    "--track", "independent", "--board", "live", "--score", "321",
                    "--rank", "2", "--teams", "20", "--ref", "trial"]
            out = StringIO()
            with patch.object(bench, "ROOT", root), patch("sys.argv", args), redirect_stdout(out):
                bench.main()
            self.assertIn("test-model", out.getvalue())
            self.assertIn("2/20", out.getvalue())
            self.assertNotIn("Tokens", out.getvalue())
            self.assertNotIn("Budget", out.getvalue())

    def test_optional_budgets(self):
        out = StringIO()
        with redirect_stdout(out):
            bench.report([entry(300_000_000, 80)], "santa-2026", [300_000_000])
        self.assertIn("300,000,000 | 300,000,000 | 80", out.getvalue())

    def test_stream(self):
        with TemporaryDirectory() as directory:
            file = Path(directory) / "events.jsonl"
            event = dict(type="turn.completed", usage=dict(input_tokens=10,
                         cached_input_tokens=6, output_tokens=3, reasoning_output_tokens=2))
            file.write_text((json.dumps(event) + "\n") * 2, encoding="utf-8")
            self.assertEqual(bench.usage([file]), (20, 6))
            with self.assertRaises(ValueError):
                bench.usage([file, file])
            file.write_text('{"type":"turn.started"}\n', encoding="utf-8")
            with self.assertRaises(ValueError):
                bench.usage([file])


if __name__ == "__main__":
    unittest.main()
