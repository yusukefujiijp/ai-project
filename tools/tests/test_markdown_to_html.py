import shutil
import subprocess
import unittest
from pathlib import Path


class MarkdownReaderTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "Node.js is required for the reader checks")
    def test_diagram_rendering(self):
        script = Path(__file__).resolve().parents[2] / "skills/markdown-to-html/scripts/test_reader.js"
        result = subprocess.run(["node", str(script)], capture_output=True, text=True, timeout=15)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
