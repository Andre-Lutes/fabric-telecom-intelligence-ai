"""Offline consistency checks. No Fabric connection required."""
from pathlib import Path
import ast
import csv
import json
import re

root = Path(__file__).resolve().parents[1]
books = sorted((root / "notebooks").glob("*.ipynb"))
assert len(books) == 5
for path in books:
    nb = json.loads(path.read_text(encoding="utf-8"))
    assert nb["nbformat"] == 4 and nb["cells"]
    for cell in nb["cells"]:
        if cell["cell_type"] != "code":
            continue
        assert not cell["outputs"] and cell["execution_count"] is None
        code = "".join(cell["source"])
        if "%pip " not in code:
            ast.parse(code)

with (root / "dashboard/annual.csv").open(encoding="utf-8") as f:
    records = list(csv.reader(f))[1:]
assert [r[0] for r in records] == ["2023", "2024", "2025"]
assert sum(int(r[1]) for r in records) == 1281954
assert sum(int(r[2]) for r in records) == 1986806
assert records[-1][1:] == ["470810", "683586", "0.7234", "0.2133"]
html = (root / "dashboard/Telecom_Intelligence.html").read_text(encoding="utf-8")
series = json.loads(re.search(r"const data=(\[.*?\]);", html).group(1))
assert series == [[float(x) for x in r[1:]] for r in records]
print("OK | 5 notebooks, annual totals and dashboard data")
