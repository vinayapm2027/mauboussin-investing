"""M5. Run from anywhere with Python 3.9+ (without -O). No network or third-party dependencies."""
import contextlib
import io
import itertools
import json
import math
from decimal import Decimal as D, getcontext
from pathlib import Path
import re
import runpy
import subprocess
import sys
import zipfile

if not __debug__:
    raise SystemExit("Tests require Python assertions. Remove -O or PYTHONOPTIMIZE.")
root = Path(__file__).resolve().parents[1] / "mauboussin-investing"
if not root.exists() and Path(__file__).resolve().parent.parent.name == "platforms":
    root = Path(__file__).resolve().parents[2] / "skills" / "mauboussin-investing"
script = root / "scripts" / "analyze.py"
src = {f.relative_to(root).as_posix(): f.read_text(encoding="utf-8")
       for f in root.rglob("*") if f.is_file() and f.suffix in {".md", ".yaml", ".py"}}
module = runpy.run_path(str(script))
# All lookup calls below use the same functions and global state as the command.
module = module['lookup'].__globals__

getcontext().prec = 80



def target(years, cost, ret, initial, fraction):
    ratio = (1 + fraction * ret) / (1 + cost)
    annuity = years if ratio == 1 else (1 - ratio**years) / (1 - ratio)
    distributions = initial * (1 - fraction) * annuity / (1 + cost)
    tail = initial * ratio**years / cost
    return distributions + tail


def cases():
    for years in [1, 5, 8, 30, 80, 100]:
        for cost in map(D, ['.07', '.10', '.20']):
            for ret in map(D, ['.04', '.10', '.18', '.25', '.60']):
                for initial in map(D, ['.0001', '100', '100000000']):
                    inputs = dict(years=years, rate=float(cost), incremental=float(ret),
                                  profit=float(initial))
                    values = []
                    for fraction in map(D, ['0', '.01', '.33', '.90', '1']):
                        value = target(years, cost, ret, initial, fraction)
                        values.append(value)
                        growth = None if cost == ret else float(fraction * ret)
                        mode = 'indeterminate' if growth is None else 'solved'
                        yield dict(inputs, enterprise=float(value)), mode, growth
                    for outside in [min(values) * D('.9999'), max(values) * D('1.0001')]:
                        yield dict(inputs, enterprise=float(outside)), 'out-of-range', None


checks = list(cases())
results = [module["reverse"](**row[0]) for row in checks]
assert len(results) == len(checks) == 1890
counts = {'solved': 0, 'indeterminate': 0, 'out-of-range': 0}
worst = 0
for (args, status, growth), result in zip(checks, results):
    assert result['status'] == status, (args, status, result)
    counts[status] += 1
    if growth is None:
        assert result['growth'] is None
    else:
        assert abs(result['growth'] - growth) <= 1e-9, (args, growth, result)
        error = abs(result['repriced'] / args['enterprise'] - 1)
        assert error <= 1.01e-10, (args, result)
        worst = max(worst, error)
print('Passed', len(checks), 'decimal checks', counts, 'worst relative error', worst)

# Compare the solver with a second calculation based on opening capital and economic profit.
paths = 0
for years, rate, ret, fraction in itertools.product(
        (1, 5, 20, 30), (.07, .12), (.04, .18, .25), (0, .25, .90, 1)):
    capital, profit, value = 750, 100, 750
    for t in range(1, years + 1):
        value += (profit - rate * capital) / (1 + rate)**t
        capital += fraction * profit
        profit *= 1 + ret * fraction
    value += (profit - rate * capital) / rate / (1 + rate)**years
    result = module["reverse"](100, value, rate, ret, years)
    assert result["status"] == "solved"
    assert abs(result["growth"] - ret * fraction) < 1e-9
    assert abs(result["repriced"] / value - 1) < 1e-10
    paths += 1
assert paths == 96
print("Passed", paths, "opening-capital economic-profit paths")


def close(a,b):
    assert math.isclose(a,b,abs_tol=1e-8), (a,b)
def reject(f,*a,**kw):
    try: f(*a,**kw)
    except (ValueError, KeyError, TypeError): return
    raise AssertionError("invalid inputs accepted")
m=module
r=m['returns'](135,1200,600,900,.1,500,115)
close(r['roic'],.18)
close(r['margin']*r['turnover'],r['roic'])
close(r['economicProfit'],60)
close(r['lagged'],.20)
assert m['returns'](120,1000,-100,102,.1)['roic'] is None
assert m['returns'](120,1000,650,900,.1,650,115)['lagged'] is None
assert m['returns'](120,1000,600,900)['economicProfit'] is None
for size in (.000001, 1, 1e6):
    a=m["returns"](120*size,1000*size,-100*size,102*size,.10)
    assert a["warning"] and a["turnover"] is None and a["economicProfit"] is None
    assert m["reverse"](100*size,500*size,.10,.60,80)["status"]=="out-of-range"
r=m["bridge"](225,8,100,0,0,0,40,0)
close(r['enterprise'],1860)
reject(m['bridge'],225,8,100,0,5,0,40,0)
reject(m['bridge'],225,8,100,0,-30,0,40,0,'market')
for rate,answer in [(.10,.10292565158409783),(.12,.1857118315082872)]:
    x=m['reverse'](135,r['enterprise'],rate,.20,8)
    close(x['growth'],answer)
    close((x['repriced']-r['adjustment'])/8,225)
for args,expected in [((100,500,.1,.6,80),'out-of-range'),((100,1050,.1,.1,8),'out-of-range'),((100,1000,.1,.1,8),'indeterminate'),((100,1e-11,.6,.04,80),'precision-limit')]:
    r=m['reverse'](*args)
    assert r['status']==expected and r['growth'] is None
reject(m['reverse'],-20,500,.1,.2,8)
reject(m['reverse'],100,500,.1,.2,True)
close(m['reverse'](3019.301640084084,260386.48578864,.11,.25,20)['growth'],.240393722374)
assert abs(m['reverse'](8798.805,419920.33,.08,.20,15)['growth']-.1752)<.00005
bank=dict(profit=70,dividend=20,netIssue=0,reportedClosing=556)
reject(m['lender'],500,.12,[bank],0)
bank['reportedClosing']=550
b=m['lender'](500,.12,[bank],0)
close(b['equity'],570/1.12)
close(b['equity'],b['distributionCheck'])
reject(m['lender'],500,.12,[dict(bank,minimumBook=551)],0)
reject(m['lender'],500,.12,[dict(bank,oci=6)],0)
assert m['bayes'](.3,0,0)['posterior'] is None
close(m['bayes'](.2,.6,.2)['posterior'],12/28)
close(m['scenarios']([dict(weight=.55,value=160),dict(weight=.45,value=60)])['expectedValue'],115)
reject(m['scenarios'],[dict(weight=.9,value=0)])
units=[dict(kind="operating",name="A",owned=1,enterprise=500,netClaims=80),dict(kind="lender",name="B",owned=.6,equity=200)]
close(m['groups'](units,0,20,0)['parentEquity'],520)
units.append(dict(kind="insurer",name="C",owned=.4))
assert m['groups'](units,0,20,0)['parentEquity'] is None
print('Passed independent examples, stop rules, membership and pricing tests')
cases = re.findall(r'^- \*\*(\w+)\*\* · `(\{.+?\})`',src['references/calculations.md'],re.M)
for action,payload in cases:
    out=io.StringIO()
    with contextlib.redirect_stdout(out): m['main']([action,payload])
    assert json.loads(out.getvalue())
assert len(cases)==7
print('Seven documented calculation calls executed')
mem=io.BytesIO()
with zipfile.ZipFile(mem,'w',zipfile.ZIP_DEFLATED) as z:
    for key,val in src.items(): z.writestr('mauboussin-investing/'+key,val)
with zipfile.ZipFile(mem) as z:
    assert not z.testzip()
    m['LIB']=zipfile.Path(z,'mauboussin-investing/references/')
    lib=m['lookup']('readings')
    assert len(lib)==184 and len(m['lookup']('methods'))==18 and len(m['lookup']('cases'))==7
    for i in range(1,185):
        rid=f'R{i:03}'
        text=m['read'](rid)
        assert ('INDIRECT' in text)==(i in [15,17,24,25,27])
        assert ('[Study source](http' in text and '[Archive](http' in text),rid
        assert re.search(r'^F\d\d · ',text,re.M)
    for i in range(1,19):
        assert m['read'](f'F{i:02}').count('- [ ]')==2
    assert 'NSE' in m['read']('IN')
    assert 'HDFC Bank' in m['read']('HDFC')
    out=io.StringIO()
    with contextlib.redirect_stdout(out): m['main'](['find','capital','allocation'])
    assert 'R175' in out.getvalue()
m['LIB']=root / "references"
print('Passed archive reads, all 184 IDs, 5 indirect flags, 18 methods, 36 checks and title search')

# Test the actual command as an assistant would use it. Check failure behaviour as well as success.
def cli(*args, data=None, code=0):
    out = subprocess.run([sys.executable, str(script), *args], text=True,
                         input=data, capture_output=True, encoding="utf-8")
    assert out.returncode == code, (out.stderr, out.stdout[:180])
    return out.stdout


assert "2022-10-06" in cli("read", "R154")
assert "INDIRECT" in cli("read", "R017")
assert "R175" in cli("find", "capital", "allocation")
assert "₹" in cli("read", "IN", "F04")
assert "withheld" in cli("read", "R999", code=2)
assert json.loads(cli("reverse", data=json.dumps({
    "profit": 100, "enterprise": 500, "rate": .1, "incremental": .6, "years": 80
})))["status"] == "out-of-range"
assert json.loads(cli("bridge", data='{"price": 50}', code=2))["status"] == "withheld"
print("Passed CLI retrieval, UTF-8, calculation and refusal tests")

# Cross-check every catalogue link and case tag when the M4 research tree is nearby.
csv_path = root.parents[1] / "knowledge" / "research.csv"
if csv_path.is_file():
    import csv
    with csv_path.open(encoding="utf-8-sig", newline="") as source:
        rows = list(csv.DictReader(source))
    assert len(rows) == 184
    methods = module["lookup"]("methods")
    for row in rows:
        code = row["id"]
        record = lib[code]
        assert record.splitlines()[0] == row["title"], code
        assert "[Study source](" + row["evidence"] + ")" in record, code
        assert "[Archive](" + row["url"] + ")" in record, code
        assert row["date"] in record
        assigned = [key for key, body in methods.items()
                    if code in body.split("**Reading IDs**")[-1]]
        assert len(assigned) == 1 and assigned[0] == record.splitlines()[2][:3], code
    print("Matched all 184 research titles, dates, method assignments and URL pairs")

# Recheck the displayed historical cases in their own units. These are calibration targets.
cases = module["lookup"]("cases")
assert set(cases) == {"IN", "PAINT", "TITAN", "MARUTI", "HDFC", "DMART", "COSTCO"}
def appears(case, value, digits=2):
    label = f"{value:,.{digits}f}"
    assert label in cases[case].replace("−", "-"), (case, label)


appears("PAINT", 100 * (1.102 / 1.124 - 1))
appears("PAINT", 100 * (1.043 / 1.087 - 1))
appears("TITAN", 10000 * (1333 / 12112 - 1820 / 18195), 1)
appears("TITAN", 10000 * (7209 / 67602 - 4899 / 50363), 1)
appears("HDFC", 100 * 74671.29 / 527987.61)
appears("HDFC", 74671.29 - .13 * 527987.61, 0)
appears("MARUTI", 100 * 447774 / 2422713)
appears("MARUTI", 100 * 115189 / 188447)
appears("DMART", 100 * module["reverse"](3019.301640084084,260386.48578864,.11,.25,20)["growth"])
appears("COSTCO", 100 * module["reverse"](8798.805,419920.33,.08,.20,15)["growth"])
print("Matched displayed calibration figures for all six historical cases")

# Held-out case used for the end-to-end ChatGPT trial.
new = module["returns"](120, 1000, 500, 700, .10, 400, 102)
close(new["roic"], .20)
close(new["lagged"], .18)
ev = module["bridge"](150, 10, 100, 0, 0, 0, 40, 0)
close(ev["enterprise"], 1560)
solved = module["reverse"](120, ev["enterprise"], .10, .20, 6)
close(solved["growth"], .10801357203996918)
close(solved["reinvestment"], .5400678601998459)
close(solved["terminalShare"], .8034725005327055)
close((solved["repriced"] - ev["adjustment"]) / 10, 150)
capped = module["reverse"](120, ev["enterprise"], .12, .20, 6)
assert capped["status"] == "out-of-range" and capped["growth"] is None
close((capped["high"] - ev["adjustment"]) / 10, 145.27924217375408)
print("Passed both held-out Sahya cases")

# Vary exposure and claims instead of learning the example subtotal by rote.
for stake in (.25, .37, .65, .84):
    parts = [dict(name="Unit A", kind="operating", owned=.8, enterprise=845, netClaims=125),
             dict(name="Unit B", kind="lender", owned=stake, equity=365)]
    expected = (845 - 125) * .8 + 365 * stake - 35 - 15 - 9
    covered = module["groups"](parts, 35, 15, -9)
    close(covered["parentEquity"], expected)
    excluded = module["groups"](parts + [dict(name="Unit C", kind="insurer", owned=.3)], 35, 15, -9)
    assert excluded["parentEquity"] is None and excluded["unresolved"] == ["Unit C"]
    close(excluded["coveredSubtotal"], expected)
print("Passed eight ownership checks with and without an unvalued insurer")
