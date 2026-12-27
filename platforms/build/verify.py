"""Validate a trusted copy of this kit, offline. This runs its packaged Python code."""
from pathlib import Path, PurePosixPath
from zipfile import ZipFile
import base64
import hashlib
import io
import json
import math
import os
import re
import subprocess
import sys
import tempfile

if not __debug__:
    raise SystemExit("Remove -O and PYTHONOPTIMIZE before testing.")
here = Path(__file__).resolve().parent
os.environ.update(PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1")
guide_name = 'Mauboussin-Setup-Guide.html'


def safe(z):
    assert not z.testzip()
    assert len(set(z.namelist())) == len(z.namelist())
    for name in z.namelist():
        assert not ('\\' in name or ':' in name or '..' in PurePosixPath(name).parts or name.startswith('/'))
    return {k:z.read(k) for k in z.namelist()}


def sections(text):
    return {s.split(' · ')[0][3:]:s.strip() for s in re.split(r'(?m)(?=^## )',text) if re.match(r'## [A-Z]\w+ · ',s)}


def near(a,b):
    assert math.isclose(a,b,rel_tol=1e-8,abs_tol=1e-8),(a,b)


def verify(folder, tmp):
    manifest = json.loads((folder/'Developer/manifest.json').read_bytes())
    for path, digest in manifest.items():
        assert '..' not in PurePosixPath(path).parts and not path.startswith('/') and ':' not in path and '\\' not in path
        assert hashlib.sha256((folder/path).read_bytes()).hexdigest() == digest, path
    cores = []
    for host in ['Claude','Perplexity','Gemini','ChatGPT']:
        with ZipFile(folder/'Native'/host/'mauboussin-investing.zip') as z:
            files = safe(z)
        prefix = '' if host in ('Perplexity','Gemini') else 'mauboussin-investing/'
        assert len(files)==11 and sum(map(len,files.values()))<20_000_000
        assert 'SKILL.md' in files if not prefix else all(f.startswith(prefix) for f in files)
        src={k[len(prefix):]:v for k,v in files.items()}
        assert {'SKILL.md','LICENSE.md','LICENSE-MIT.txt','LICENSE-CC-BY-4.0.txt','agents/openai.yaml','scripts/analyze.py','references/cases.md','references/readings.md',
                'references/methods.md','references/calculations.md','references/memo.md'}==set(src)
        assert re.match(rb'^---\r?\nname: mauboussin-investing\r?\ndescription: [^\n]{1,1024}\n---',src['SKILL.md'])
        assert len(files)<=100
        limit=20_000_000 if host=='Perplexity' else 100_000_000
        assert len((folder/'Native'/host/'mauboussin-investing.zip').read_bytes()) <= limit
        assert sum(map(len,files.values())) <= limit
        assert len(src['SKILL.md'])<=10_000_000
        assert prefix=='' or prefix.strip('/')==src['SKILL.md'].splitlines()[1].decode().split(': ')[1]
        for k in ('LICENSE-MIT.txt','LICENSE-CC-BY-4.0.txt'):
            assert src[k]==(folder/k).read_bytes()
        cores.append(src)
    assert len(cores)==4 and all(c==cores[0] for c in cores)
    assert len(cores[2]['SKILL.md'])<10_000_000
    assert all(k.endswith(('.py','.md','.yaml','.txt')) for k in cores[2])
    assert all(s not in cores[2]['scripts/analyze.py'] for s in (b'requests.', b'urllib.', b'socket.'))
    print('Four native packages checked against the two ZIP layouts. The eight source files and licence notice match byte for byte.')
    assert cores[0]['LICENSE.md']==(folder/'LICENSE.md').read_bytes()
    assert b'creativecommons.org/licenses/by/4.0/' in cores[0]['LICENSE.md']
    assert b'Permission is hereby granted' in cores[0]['LICENSE.md']
    html=(folder/guide_name).read_text(encoding='utf8')
    payload=json.loads(html.split('id="payload">',1)[1].split('</script>',1)[0])
    assert '@@MIT@@' not in html and '@@DATA@@' not in html and '<script src' not in html
    for k,data in payload['assets'].items():
        assert base64.b64decode(data,validate=True)==(folder/k).read_bytes(),k
    assert len(payload['knowledge'])==7
    assert len(payload['checks'])==7 and len(payload['paths'])==5
    assert set(payload['guide'])=={'Perplexity','Claude','Gemini','ChatGPT','Notebook','Universal'}
    for key, row in payload['guide'].items():
        assert row['text']==(folder/row['file']).read_text(encoding='utf8').strip()
        assert 350<len(row['text'])<=4000
        assert len(row['steps'] if 'steps' in row else row['setup'])==3 and row['docs'] and row['limit'] and row['upgrade']
        for label,link in row['docs']:
            assert link.startswith('https://') and label
        for step in row.get('native',[]):
            for path in re.findall(r'Native/[a-zA-Z]+/mauboussin-investing.zip',step):
                assert path in payload['assets']
    assert len(payload['guide']['Notebook']['text'])<=1000
    assert len(payload['copy']['short'])<=450 and 'Checks/Review.md' in payload['assets']
    assert 'Native/Gemini/mauboussin-investing.zip' in payload['assets']
    assert 'Configure project' in payload['guide']['Perplexity']['setup'][1]
    assert '5 files on Free' in payload['guide']['ChatGPT']['setup'][2]
    for selection in [p['text'] for p in payload['guide'].values()] + [payload['copy']['short'], cores[0]['SKILL.md'].decode()]:
        assert '30 March 2026' in selection and '2 May 2026' in selection
    assert 'Retrospective case' in cores[0]['references/cases.md'].decode()
    print('Verified six setup guides and all',len(payload['assets']),'offline downloads')
    text={}
    for num,k in enumerate(payload['knowledge'],1):
        assert k.startswith(f'Knowledge/{num:02}-')
        block=(folder/k).read_text(encoding='utf8')
        assert '�' not in block and len(block.encode())<200000
        assert not re.search('Nila Drives|Sona Bank|10.8344%',block)
        ids=sections(block)
        if num>=4:
            assert set(ids)=={f'R{x:03}' for x in range(1+46*(num-4),1+46*(num-3))}
        assert not set(text).intersection(ids)
        text.update(ids)
    orig={}
    for name in ['methods','readings','cases']:
        orig.update(sections(src[f'references/{name}.md'].decode()))
    assert text==orig and len(text)==209, (len(text), len(orig))
    statuses=[s.splitlines()[2].split(' · ')[1] for k,s in text.items() if re.fullmatch(r'R\d{3}',k)]
    assert [statuses.count(v) for v in ['Extended study','Research note','INDIRECT']]==[10,169,5]
    assert {k for k,s in text.items() if ' · INDIRECT · ' in s}=={'R015','R017','R024','R025','R027'}
    assert 'pp. 22–23' in text['F04'] and '2026-04-14' in text['R178']
    print('184 research bodies, 18 methods, IN and six case bodies preserved. All indirect flags checked.')
    py=sys.executable
    selector=folder/'Universal/prepare_context.py'
    def call(path,args,stdin=None,rc=0):
        p=subprocess.run([py,'-B',str(path),*args],input=stdin,capture_output=True,encoding='utf8')
        assert p.returncode==rc,(p.returncode,p.stderr[:600],p.stdout[:250])
        return p.stdout
    # Exercise every identifier in batches, including Windows Unicode input.
    codes=list(text)
    for i in range(0,len(codes),20):
        keys=codes[i:i+20]
        out=json.loads(call(selector,[*keys,keys[0],'-q','₹ crore?']))
        assert out['question']=='₹ crore?' and out['instructions']==payload['guide']['Universal']['text']
        assert {r['id']:r['text'] for r in out['references']}=={k:text[k] for k in keys}
        assert len(out['references'])==len(keys)
    assert 'Company decision memo' in json.loads(call(selector,['math','-q','Check']))['references'][0]['text']
    assert call(selector,['DMART','--case-cutoff','2026-03-30','-q','Check'],rc=2)==''
    assert 'DMART' in call(selector,['DMART','--case-cutoff','2026-12-27','-q','Check'])
    print('Withheld the retrospective DMart case at 30 March and retrieved it at the snapshot.')
    call(selector,['R185','-q','Missing'],rc=2)
    call(selector,['R154','-q',' '],rc=2)
    print('210 context selections, duplicate handling and invalid requests passed.')
    core=tmp/'mauboussin-investing'
    for name,v in src.items():
        dest=core/name
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes(v)
    calc=core/'scripts/analyze.py'
    def op(action,data):
        return json.loads(call(calc,[action],json.dumps(data)))
    example=payload['example']
    r=op('returns',example['returns'])
    for key,expected in dict(average=480,margin=.12,turnover=5/3,roic=.20,lagged=.15,economicProfit=48).items():
        near(r[key],expected)
    ev=op('bridge',example['bridge'])
    near(ev['enterprise'],1200)
    result=op('reverse',example['reverse'])
    assert result['status']=='solved'
    near(result['low'],960)
    near(result['high'],1483.248908731)
    near(result['growth'],.1083438417)
    near(result['reinvestment'],.54171920853)
    near(result['terminalShare'],.830805043)
    # Independent cash-flow schedule and per-share bridge.
    profit,pv=96,0
    for yr in range(1,6):
        inv=profit*result['reinvestment']
        pv+=(profit-inv)/1.10**yr
        profit+=.20*inv
    pv+=profit/.10/1.10**5
    near((pv-80)/8,140)
    stressed=op('reverse',dict(example['reverse'],rate=.12))
    assert stressed['status']=='out-of-range' and stressed['growth'] is None
    near(stressed['low'],800)
    near(stressed['high'],800*(1.20/1.12)**5)
    near((stressed['high']-80)/8,131.19395936)
    lender=dict(opening=500,rate=.12,tailPVAtEnd=0,years=[dict(profit=75,dividend=20,netIssue=0,reportedClosing=580)])
    failure=json.loads(call(calc,['lender'],json.dumps(lender),rc=2))
    assert failure['status']=='withheld' and '555' in failure['reason']
    group=dict(units=[dict(name='Plant',kind='operating',enterprise=900,netClaims=150,owned=.60),
                      dict(name='Bank',kind='lender',equity=300,owned=.40),dict(name='Insurer',kind='insurer',owned=.2)],
               parentClaims=35,parentCostPV=0,elimination=0)
    g=op('groups',group)
    assert g['parentEquity'] is None and g['unresolved']==['Insurer']
    near(g['coveredSubtotal'],535)
    print('New fictional checks passed for operator returns, both discount rates, bank reconciliation and group subtotal.')
    runner=tmp/'tests/check_skill.py'
    runner.parent.mkdir()
    runner.write_bytes((folder/'Developer/build/check_skill.py').read_bytes())
    print(call(runner,[]).strip())


if __name__=='__main__':
    with tempfile.TemporaryDirectory(prefix='Mauboussin-Check-') as work:
        tmp=Path(work)
        if len(sys.argv)>1:
            with ZipFile(sys.argv[1]) as z:
                objects=safe(z)
            assert all(k.startswith('Mauboussin/') for k in objects)
            for name,b in objects.items():
                p=tmp/name
                p.parent.mkdir(parents=True,exist_ok=True)
                p.write_bytes(b)
            folder=tmp/'Mauboussin'
        else:
            folder=here.parents[1]
        verify(folder,tmp)
    print('Offline checks passed. No live platform integrations were exercised.')
