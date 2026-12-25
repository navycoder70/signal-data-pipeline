import sqlite3
import unittest
from pathlib import Path
from pipeline import transform


class BatchTest(unittest.TestCase):
    def test_replay(self):
        db = sqlite3.connect(":memory:")
        text = Path("web/sample.csv").read_text()
        report = transform(text, db)
        self.assertEqual(report, transform(text, db))
        self.assertEqual(report["flagged"], ["A05"])
        self.assertEqual(report["units"], 90)
        self.assertEqual(len(report["rejected"]), 3)
        with self.assertRaises(ValueError):
            transform("broken", db)
        self.assertEqual(db.execute("SELECT COUNT(*) FROM sales").fetchone()[0], 6)
        self.assertEqual(transform("id,units\nX,-9", db)["units"], 0)
        db.close()
