"""Lightweight public manifest and scoring controls. No weights or model calls."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from verify import HERE, LABELS, compare, data, load_predictions, prompt_clean


class Controls(unittest.TestCase):
    def test_rebuild(self):
        generated = subprocess.check_output([sys.executable, HERE / "generate.py"])
        self.assertEqual(generated, (HERE / "train.jsonl").read_bytes())
        self.assertEqual(len(data()), 288)

    def test_costs_and_prompts(self):
        for row in data():
            facts, family = row["facts"], row["family"]
            prompt = row["prompt"].splitlines()
            self.assertEqual(len(prompt), 5)
            work = []
            if family == "readout":
                for t, (x, y) in zip(facts["thresholds"], facts["counts"]):
                    work.append((f"{t} mV: {x} false positives, {y} false negatives",
                                 f"{x}+{y}={x+y}"))
            if family == "pulse":
                limit = facts["limit"]
                self.assertIn(f"Deadline {limit} ticks inclusive.", prompt[0])
                for t, (x, y), z in zip(facts["ticks"], facts["errors"], facts["leakage"]):
                    value = max(x + z, y + z)
                    work.append((f"{t} ticks: errors {x}, {y}, leakage {z}",
                                 f"max({x},{y})+{z}={value}" if t <= limit else f"{t}>{limit}, late"))
            if family == "decoder":
                b = facts["noisy"]
                a = 10 - b
                self.assertIn(f"{a} quiet and {b} noisy blocks", prompt[0])
                for x, y in facts["rates"]:
                    work.append((f"quiet {x}, noisy {y}", f"{a}*{x}+{b}*{y}={10*x + b*(y-x)}"))
            self.assertEqual(prompt[1:-1], [f"{l}. {v}" for l, (v, _) in zip(LABELS, work)])
            self.assertEqual(row["work"], " | ".join(f"{l}: {v}" for l, (_, v) in zip(LABELS, work)))

    def test_scoring(self):
        rows = data()
        perfect = {r["id"]: r["answer"] for r in rows}
        for key in LABELS:
            fixed = {r["id"]: key for r in rows}
            result = compare(rows, fixed, perfect)
            self.assertTrue(result["training_target_met"])
            self.assertEqual(result["all"]["before"], 96)
            self.assertEqual(result["all"]["gained"], 192)
            self.assertEqual(result["all"]["pairs_right"], [0, 144])
            self.assertFalse(compare(rows, perfect, fixed)["training_target_met"])
            self.assertFalse(compare(rows, fixed, fixed)["training_target_met"])

    def test_single_calculation_leak(self):
        for row in data():
            for part in row["work"].split(" | "):
                leaked = part[3:] + "\n" + row["prompt"]
                self.assertFalse(prompt_clean(row | {"prompt": leaked}))

    def test_bad_inputs(self):
        rows = data()
        records = [dict(id=r["id"], answer="A", logits=[2, 1, 0],
                        prompt_sha256=hashlib.sha256(r["prompt"].encode()).hexdigest()) for r in rows]
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "example.jsonl"

            def read(items):
                path.write_text("".join(json.dumps(i) + "\n" for i in items))
                return load_predictions(path, rows)

            self.assertEqual(len(read(records[::-1])), 288)
            for bad in (records[:-1], records + records[:1]):
                self.assertRaises(ValueError, read, bad)
            for replacement in ({"answer": "B"}, {"id": "unknown"}, {"prompt_sha256": "bad"},
                                {"logits": [1, 2]}, {"logits": [1, float("nan"), 0]}):
                self.assertRaises(ValueError, read, [records[0] | replacement, *records[1:]])


if __name__ == "__main__":
    unittest.main()
