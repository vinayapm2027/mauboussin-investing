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

from collections import Counter
assert Counter(r['study'] for r in rows) == {'Pilot note':10,'Research note':169,'Council evidence':5}
council={r['id'] for r in rows if r['study']=='Council evidence'}
assert council=={'R015','R017','R024','R025','R027'}
byid={r['id']:r for r in rows}
chapters=list((root/'knowledge/field-guide').glob('*.md'))
assert len(chapters)==len({r['topic'] for r in rows})==11
found=set()
for p in chapters:
    raw=p.read_text(encoding="utf-8")
    for rid,body in re.findall(r"^## (R\d{3})\n(.*?)(?=^## R\d{3}|\Z)",raw,re.M|re.S):
        r=byid[rid]
        assert rid not in found and rid not in pilot
        found.add(rid)
        assert raw.startswith('# '+r["topic"]+'\n') and r['title'] in body
        assert r['url'].split('#')[0] in body and r['evidence'].split('#')[0] in body
        assert ('Council reconstruction' in body)==(rid in council)
        for label in ['Reading','Analyst test','Challenge','Read next']:
            assert body.count('**'+label+'**')==1,(rid,label)
        assert set(re.findall(r'\[(R\d{3})\]',body))==set(r['related'].split(' | ')),rid
assert found|pilot==ids
for p in root.rglob('*.md'):
    for path,rid in re.findall(r'\]\(([^)#]+\.md)#(r\d{3})\)',p.read_text(encoding='utf-8')):
        if path.startswith(('https://','http://')):
            continue  # Portable references also link to a pinned GitHub revision.
        assert '\n## '+rid.upper()+'\n' in (p.parent/path).read_text(encoding='utf-8'),(p,path,rid)
print('Passed 184 unique readings, 11 themes, 5 Council labels, archive links, related IDs and chapter anchors.')
