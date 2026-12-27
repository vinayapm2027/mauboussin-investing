"""Run locally from any directory with Python 3. No network required."""
import csv
import datetime
import re
from pathlib import Path
from urllib.parse import urlparse

root = Path(__file__).resolve().parents[1]
with (root / "knowledge/research.csv").open(encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))
ids = {r["id"] for r in rows}
assert len(ids) == len(rows) == len({r["url"] for r in rows}) == 184
assert ids == {f"R{i:03d}" for i in range(1, 185)}
pilot = {r["id"] for r in rows if r["study"] == "Pilot note"}
assert len(pilot) == 10
assert sum(int(r["pages"] or 0) for r in rows) == 386
assert len({r["venue"] for r in rows if r["id"] in pilot}) == 5
assert {r["id"] for r in rows if len(r["date"]) == 7} == {"R108", "R116"}
assert sum(bool(r["councilCheck"]) for r in rows) == 47
for r in rows:
    # A synthetic first day is used only by the parser to validate YYYY-MM.
    iso = r["date"] + ("-01" if len(r["date"]) == 7 else "")
    assert datetime.date.fromisoformat(iso).year == int(r["year"])
    assert r["title"] and r["topic"] and r["lead"] and r["dateBasis"]
    related = set(r["related"].split(" | "))
    assert len(related) == 3 and related <= ids and r["id"] not in related
    for url in filter(None, (r["url"], r["evidence"])):
        u = urlparse(url)
        assert u.scheme in ("https", "http") and u.hostname and not u.username
    if r["id"] in pilot:
        assert r["evidence"] and r["dateBasis"] == "Document"
        assert len(list((root/"knowledge/notes").glob(r["id"] + "-*.md"))) == 1
for p in root.rglob("*.md"):
    for href in re.findall(r"\]\(([^)]+)\)",p.read_text(encoding="utf-8")):
        if href.startswith(("http:", "https:", "#")):
            continue
        assert (p.parent/href.split("#")[0]).exists(), (p, href)
print("Passed: 184 distinct archive rows, 10 linked studies, 386 PDF pages, 5 venues and local links.")
