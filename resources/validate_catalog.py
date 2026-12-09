"""Validate catalog integrity without downloading external data."""
import csv
from pathlib import Path
from urllib.parse import urlparse

ROOT=Path(__file__).resolve().parent
for file,key in [("datasets.csv","dataset"),("models.csv","name")]:
    with (ROOT/file).open(encoding="utf-8",newline="") as f:
        rows=list(csv.DictReader(f))
    assert rows, f"{file}: empty catalog"
    seen=set()
    for row in rows:
        assert all(v and v.strip() for v in row.values()), (file,row)
        name=row[key].casefold()
        assert name not in seen, (file,name)
        seen.add(name)
        u=urlparse(row["url"])
        assert u.scheme=="https" and u.netloc, (file,row["url"])
    print(f"{file}: {len(rows)} entries passed structural checks")
