"""Import a two-column batch into a fresh SQLite warehouse."""
import json
import re
import sqlite3
import sys
from statistics import median
from pathlib import Path


def transform(text, db, threshold=3):
    lines = text.strip().splitlines()
    if not lines or lines[0].strip() != "id,units":
        raise ValueError("Expected id,units")
    with db:
        db.execute("CREATE TABLE IF NOT EXISTS sales (id TEXT PRIMARY KEY, units INTEGER)")
        db.execute("DELETE FROM sales")
        rejected = []
        for n, line in enumerate(lines[1:], 2):
            match = re.fullmatch(r"([A-Z0-9]{1,12}),([0-9]{1,6})", line.strip())
            if not match:
                rejected.append([n, "format"])
                continue
            key, raw = match.groups()
            cur = db.execute("INSERT OR IGNORE INTO sales VALUES (?, ?)", (key, int(raw)))
            if not cur.rowcount:
                rejected.append([n, "duplicate"])
        rows = list(db.execute("SELECT id, units FROM sales ORDER BY rowid"))
        mid = median(v for _,v in rows) if rows else 0
        mad = median(abs(v-mid) for _,v in rows) if rows else 0
        flagged = [key for key,v in rows if abs(v-mid) > threshold * max(1, mad)]
        return {"rows": rows, "rejected": rejected, "median": mid, "mad": mad,
                "flagged": flagged, "units": db.execute("SELECT COALESCE(SUM(units),0) FROM sales").fetchone()[0]}


if __name__ == "__main__":
    source = Path(sys.argv[1] if len(sys.argv)>1 else "web/sample.csv")
    print(json.dumps(transform(source.read_text(encoding="utf-8-sig"), sqlite3.connect(":memory:")), indent=2))
