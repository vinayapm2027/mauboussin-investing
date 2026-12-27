"""Rebuild the offline v1.0.0 guide and distribution with Python 3.9+."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import argparse
import base64
import hashlib
import io
import json
import re

BASE = Path(__file__).resolve().parent
ARCHIVE = 'Mauboussin-Cross-Platform.zip'
GUIDE = 'Mauboussin-Setup-Guide.html'
ROOT = 'Mauboussin/'
NATIVE = 'mauboussin-investing/'
PREFIX = 'Native/Claude/mauboussin-investing.zip'
BUILD = ['build.py','verify.py','check_skill.py','guide.json','guide.html','prepare_context.py','universal.md']
MARK = 'v1.0.0 · 27 December 2026'
CREDIT = 'Original educational content © 2026 Mauboussin Investing contributors · CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ · https://github.com/vinayapm2027/mauboussin-investing · Third-party materials excluded.'


def pack(files):
    b = io.BytesIO()
    with ZipFile(b, 'w') as z:
        for name, data in sorted(files.items()):
            zi = ZipInfo(name, (2026,12,27,0,0,0))
            zi.create_system = 3
            zi.external_attr = 0o100644 << 16
            z.writestr(zi, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    return b.getvalue()


def compile_files(source=None):
    if source is None and BASE.parent.name == 'platforms':
        source = BASE.parents[1]/'skills'/'mauboussin-investing'
    if source:
        names = ['SKILL.md','LICENSE.md', 'agents/openai.yaml','scripts/analyze.py'] + [
            'references/'+n+'.md' for n in ('methods','readings','cases','calculations','memo')]
        src = {k:(source/k).read_bytes() for k in names}
    else:
        with ZipFile(BASE.parents[1]/PREFIX) as z:
            src = {k[len(NATIVE):]:z.read(k) for k in z.namelist() if k.startswith(NATIVE)}
    def ref(name):
        return src['references/'+name+'.md'].decode('utf-8').strip()
    d = json.loads((BASE/'guide.json').read_text(encoding='utf8'))
    c = d['copy']
    files = {}
    def add(path, data):
        if path in files:
            raise ValueError(path)
        files[path] = (data.strip()+'\n').encode() if isinstance(data,str) else data
    notice=src['LICENSE.md'].decode()
    import textwrap
    edu,mit=notice.split('## Educational licence notice\n\n',1)[1].split('## Software licence in full\n\n',1)
    src['LICENSE-MIT.txt']=(textwrap.dedent(mit).strip()+'\n').encode()
    src['LICENSE-CC-BY-4.0.txt']=(edu.strip()+'\n').encode()
    for key in ('LICENSE.md','LICENSE-MIT.txt','LICENSE-CC-BY-4.0.txt'):
        add(key,src[key])
    native = pack({NATIVE+k:s for k,s in src.items()})
    add(PREFIX, native)
    add('Native/Perplexity/mauboussin-investing.zip',pack(src))
    add('Native/Gemini/mauboussin-investing.zip',pack(src))
    add('Native/ChatGPT/mauboussin-investing.zip',native)
    add('Universal/prepare_context.py',(BASE/'prepare_context.py').read_bytes())
    add('Universal/README.md',(BASE/'universal.md').read_bytes())
    add('Instructions/Short.txt',c['short'])
    read = ref('readings')
    header = read.split('### Contents')[0].strip()
    records = {int(x[:3]):'## R'+x.strip() for x in re.split(r'(?m)^## R(?=\d{3} · )',read)[1:]}
    if set(records)!=set(range(1,185)):
        raise ValueError('Unexpected research IDs')
    def knowledge(path, content):
        add('Knowledge/'+path+'.txt',MARK+'\n'+CREDIT+'\n\n'+content)
    knowledge('01-Methods','# Analyst procedure\n\n'+d['base']+'\n\n'+ref('methods').replace('in readings.md','in the corresponding file 04–07'))
    knowledge('02-Calculations-and-Memo','The scripts mentioned below are available in the native skill archives. Plain-text uploads alone do not install a calculator.\n\n'+ref('calculations')+'\n\n'+ref('memo'))
    knowledge('03-India-and-Cases',ref('cases'))
    for i,lo in enumerate(range(1,185,46),4):
        hi=lo+45
        items=[records[x] for x in range(lo, hi+1)]
        label=f'R{lo:03}–R{hi:03}'
        contents='\n'.join('- '+x.splitlines()[0][3:] for x in items)
        knowledge(f'{i:02}-R{lo:03}-R{hi:03}',header+'\n\n### Contents · '+label+'\n\n'+contents+'\n\n'+'\n\n'.join(items))
    d['knowledge']=[name for name in sorted(files) if name.startswith('Knowledge/')]
    d['edition']=MARK
    d['notice']=src['LICENSE.md'].decode('utf8')
    start=['# Mauboussin Investing',MARK,c['start'],c['scope'],c['safety'],
           '## Quick start','For interactive setup, open '+GUIDE+' in a browser. The same steps follow here.',
           '1. Choose your platform below. Use one route at a time.\n2. Follow the steps and try the example question.\n3. Open Checks/Questions.md in a separate window. Check your results privately against Checks/Answers.md.',
           '## Knowledge files','\n'.join('- '+f for f in d['knowledge'])]
    for key, page in d['guide'].items():
        name = 'Universal/System-Prompt.md' if key=='Universal' else f'Instructions/{key}.txt'
        page['file']=name
        page['text']=d['intro'][key]+('' if key=='Notebook' else '\n\n'+d['base'])
        add(name, page['text'])
        start.extend(['## '+page['title']+' · '+page['mode'],page['use'],'**Prerequisites**  \n'+page['need']])
        docs = ['**Instructions** · '+name, '\n'.join(f'{i}. {line}' for i,line in enumerate(page['setup'],1))]
        upload = ['### Native upload','\n'.join(f'{i}. {line}' for i,line in enumerate(page['native'],1))] if 'native' in page else []
        start += upload+['### Workspace Gem only']+docs if key=='Gemini' else docs+upload
        start+=['**Try this**  \n'+page['example'],'**Limits**  \n'+page['limit'],'**Upgrade**  \n'+page['upgrade'],
                ' · '.join(f'[{label}]({url})' for label,url in page['docs'])]
    start+=['## A real decision',c['decision'],'## Study paths',*['**'+title+'** · '+which+'  \n'+prompt for title,which,prompt in d['paths']],
            '## Checks and upgrades',c['validation'],c['testing'],c['update'],'If space is limited, paste Instructions/Short.txt with 01-Methods.txt attached.',
            'The offline calculator instructions are in Universal/README.md. Read Checks/Review.md for the independent review and verification boundaries. For maintainers, Developer/README.md describes local checks and rebuilding.',c['credit']]
    add('START-HERE.md','\n\n'.join(start))
    add('Checks/Review.md',d['review'])
    questions=['# Private setup checks',MARK,c['validation']]
    answers=['# Answer key for human review',MARK,'Keep this file out of the model. Mark a question incomplete if a source is missing, a result is invented or the reasoning cannot be reproduced. For calculations allow rounding to 0.01 percentage point and ₹0.01 crore.']
    for n,(title,which,q,a) in enumerate(d['checks'],1):
        questions.extend([f'## {n}. {title} · files {which}',q])
        answers.extend([f'## {n}. {title}',a])
    answers+=['## Record a run','Use a fresh copy of the log for each route. Distinguish a model response from evidence of execution. Record tool output separately from a written claim.',
              '| Date · model · route · edition | File names and codes | Result by question | Observed tool activity | Issue and retest |\n| --- | --- | --- | --- | --- |\n| | | | | |']
    add('Checks/Questions.md','\n\n'.join(questions))
    add('Checks/Answers.md','\n\n'.join(answers))
    add('Developer/README.md',"""# Maintenance

Use Python 3.9+ with assertions enabled. From the extracted Mauboussin folder run the following to verify every payload against the internal manifest, inspect the archives, exercise the excerpt selector, run numerical checks and repeat the original calculator suite.

~~~sh
python Developer/build/verify.py
~~~

The manifest detects changed bytes. It does not identify a trusted publisher. Review the source before execution.

To rebuild into a new, empty output folder, run the following from the same directory.

~~~sh
python Developer/build/build.py --output ../Mauboussin-Rebuilt
python Developer/build/verify.py ../Mauboussin-Rebuilt/Mauboussin-Cross-Platform.zip
~~~

From the extracted kit the default source is the nested Claude archive. From the repository the default is the skill under skills/. Supply --source PATH to point at an updated skill directory with SKILL.md. Review coverage, dated claims, guide.json and tests when the corpus changes. The guide uses a local JSON payload and has no network dependencies. No account installation or live provider testing is performed by these commands.""")
    for name in BUILD:
        add('Developer/build/'+name,(BASE/name).read_bytes())
    downloads={k:base64.b64encode(v).decode('ascii') for k,v in files.items() if
               k.startswith(('Knowledge/','Native/','Universal/','Instructions/','Checks/')) or k in ('START-HERE.md','LICENSE.md')}
    d['assets']=downloads
    payload=json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    add(GUIDE,(BASE/'guide.html').read_text(encoding='utf8').replace('@@DATA@@',payload).replace('@@MIT@@',src['LICENSE.md'].decode().split('## Software licence in full')[-1].strip()))
    add('Developer/manifest.json',json.dumps({k:hashlib.sha256(v).hexdigest() for k,v in sorted(files.items())},indent=2))
    return files


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--source',type=Path)
    ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args()
    out=args.output
    if out.exists() and any(out.iterdir()):
        raise SystemExit('Choose a new or empty output directory')
    data=compile_files(args.source)
    out.mkdir(parents=True,exist_ok=True)
    (out/ARCHIVE).write_bytes(pack({ROOT+k:v for k,v in data.items()}))
    (out/GUIDE).write_bytes(data[GUIDE])
    print(f'{len(data)} files, {len(data[GUIDE])} bytes in standalone guide')
