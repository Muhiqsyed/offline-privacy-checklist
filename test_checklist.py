import pathlib
import subprocess
import sys
import tempfile
import unittest
from checklist import review

ROOT = pathlib.Path(__file__).resolve().parent
BASE = {"audience":"team","comments":False,"hidden_rows":False,"author_metadata":False}

class ChecklistTests(unittest.TestCase):
    def test_no_findings(self):
        self.assertEqual(review(BASE), [])

    def test_unknown_is_flagged(self):
        self.assertTrue(any("hidden rows" in f for f in review(dict(BASE, hidden_rows=None))))

    def test_non_boolean_is_rejected(self):
        with self.assertRaises(ValueError):
            review(dict(BASE, comments=1))

    def test_unknown_field_is_rejected(self):
        with self.assertRaises(ValueError):
            review(dict(BASE, extra=False))

    def run_cli(self, path):
        return subprocess.run([sys.executable, str(ROOT / "checklist.py"), str(path)],
                              capture_output=True, text=True)

    def test_sample(self):
        result = self.run_cli(ROOT / "example.json")
        self.assertEqual(result.returncode, 0)
        for phrase in ("Review comments", "author metadata", "public access"):
            self.assertIn(phrase, result.stdout)

    def test_bad_json(self):
        with tempfile.TemporaryDirectory() as directory:
            sample = pathlib.Path(directory) / "bad.json"
            sample.write_text("{not json}", encoding="utf-8")
            result = self.run_cli(sample)
            self.assertEqual(result.returncode, 2)
            self.assertNotIn("not json", result.stderr)

if __name__ == "__main__":
    unittest.main()
