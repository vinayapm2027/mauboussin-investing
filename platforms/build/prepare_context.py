"""Build a neutral, offline context from selected entries. Python 3.9+, standard library."""
import argparse
from datetime import date
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent


def build(codes, question, case_cutoff=None):
    # Case files contain retrospective comparisons. Never truncate a case silently.
    if case_cutoff and date.fromisoformat(case_cutoff) < date(2026,12,27):
        cases = sorted(set(codes) & {'DMART','HDFC','TITAN','PAINT','MARUTI','COSTCO'})
        if cases:
            raise ValueError('Withheld retrospective cases ' + ', '.join(cases) +
                             '. Use dated primary disclosures and method codes instead.')
    bank = {}
    for file in sorted((HERE.parent / 'Knowledge').glob('*.txt')):
        body = file.read_text(encoding='utf-8')
        for section in re.split(r'(?m)(?=^## [^\n]+)', body):
            m = re.match(r'## (F\d\d|R\d\d\d|IN|DMART|HDFC|TITAN|PAINT|MARUTI|COSTCO) · ', section)
            if not m:
                continue
            key = m[1]
            if key in bank:
                raise ValueError('Ambiguous section ' + key)
            bank[key] = dict(id=key, source=file.name, text=section.strip())
        if file.name.startswith('02-'):
            bank['MATH'] = dict(id='MATH', source=file.name, text=body)
    unknown = sorted(set(codes).difference(bank))
    if unknown or not question.strip():
        raise ValueError('Check question or unavailable codes ' + ', '.join(unknown))
    refs = [bank[c] for c in dict.fromkeys(codes)]
    prompt = (HERE / 'System-Prompt.md').read_text(encoding='utf-8').strip()
    return dict(instructions=prompt, references=refs, question=question)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('codes', nargs='+', help='Example F04 R154. MATH includes the calculation reference and memo.')
    p.add_argument('-q', '--question', required=True)
    p.add_argument('--case-cutoff', help='Exclude complete retrospective cases before the snapshot (YYYY-MM-DD).')
    a = p.parse_args()
    try:
        value = build([k.upper() for k in a.codes], a.question, a.case_cutoff)
    except (OSError, ValueError) as exc:
        p.error(str(exc))
    # ASCII escaping safely preserves Unicode through older Windows PowerShell pipes.
    print(json.dumps(value, ensure_ascii=True, indent=2))


if __name__ == '__main__':
    main()
