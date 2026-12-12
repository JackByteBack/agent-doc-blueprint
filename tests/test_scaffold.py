"""Basic smoke tests for the scaffold CLI."""
import unittest
from pathlib import Path
import tempfile, subprocess, sys

ROOT = Path(__file__).resolve().parents[1]

class ScaffoldTests(unittest.TestCase):
    def test_help(self):
        r = subprocess.run([sys.executable, str(ROOT / "scaffold.py"), "--help"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0)
        self.assertIn("init", r.stdout)

    def test_init_creates_readme_and_core(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "demo"
            r = subprocess.run([sys.executable, str(ROOT / "scaffold.py"), "init", "--name", "Demo Project",
                                "--preset", "minimal", "--out", str(out)], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue((out / "README.md").exists())
            self.assertTrue((out / "docs/core/current-state.md").exists())
            self.assertIn("Demo Project", (out / "README.md").read_text())

if __name__ == "__main__":
    unittest.main()
