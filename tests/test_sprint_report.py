import tempfile
import unittest
from pathlib import Path
from src.sprint_report import load_observations, render_svg

class SprintReportTests(unittest.TestCase):
    def load(self, text):
        handle=tempfile.NamedTemporaryFile(mode="w",encoding="utf-8",newline="",delete=False)
        try:
            handle.write(text); handle.close(); return load_observations(handle.name)
        finally: Path(handle.name).unlink()
    def test_sorts_rows_and_preserves_scope_increase(self):
        rows=self.load("day,remaining_points,scope_change\n2,4,0\n1,6,2\n")
        self.assertEqual([1,2],[r["day"] for r in rows]); self.assertEqual(2,rows[0]["scope_change"])
    def test_rejects_duplicate_days_and_negative_points(self):
        for data in ("day,remaining_points,scope_change\n1,2,0\n1,1,0\n","day,remaining_points,scope_change\n0,-1,0\n"):
            with self.assertRaises(ValueError): self.load(data)
    def test_renders_svg_with_points_and_labels(self):
        svg=render_svg([{"day":0,"remaining_points":2},{"day":1,"remaining_points":0}])
        self.assertIn("<svg",svg); self.assertIn("<polyline",svg); self.assertIn("Day 1",svg)
if __name__ == "__main__": unittest.main()
