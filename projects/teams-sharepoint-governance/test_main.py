import json
import unittest
from pathlib import Path
from main import evaluate, report

class ProjectTests(unittest.TestCase):
    def test_sample(self):
        rows = json.loads(Path(__file__).with_name("sample.json").read_text())
        self.assertEqual(evaluate(rows[0]), [])
        self.assertTrue(evaluate(rows[1]))
        self.assertEqual(len(report(rows)), 2)

if __name__ == "__main__":
    unittest.main()
