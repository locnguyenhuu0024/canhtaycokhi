import io
import json
import unittest
from contextlib import redirect_stdout
from pathlib import Path


class NotebookTests(unittest.TestCase):
    def test_notebook_runs_without_optional_frontend(self):
        path = Path(__file__).resolve().parent.parent / "research" / "notebooks" / "planetary_kinematics.ipynb"
        book = json.loads(path.read_text(encoding="utf-8"))
        scope = {"__name__": "__main__"}
        output = io.StringIO()
        with redirect_stdout(output):
            for cell in book["cells"]:
                if cell["cell_type"] == "code":
                    exec(compile("".join(cell["source"]), str(path), "exec"), scope)
        self.assertIn("2 tầng: 25:1, 12 rpm, 4.05 N·m", output.getvalue())
