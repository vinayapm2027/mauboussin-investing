"""Check the JS reverse DCF against a closed-form growing annuity in decimal arithmetic."""
import json
import subprocess
from decimal import Decimal as D, getcontext
from pathlib import Path

getcontext().prec = 80
root = Path(__file__).resolve().parents[1]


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


# Run the actual module in one Node process. No third-party dependencies.
script = """
import {reverseDCF} from './frameworks/engine.mjs';
import {readFileSync} from 'node:fs';
const inputs = JSON.parse(readFileSync(0, 'utf8'));
console.log(JSON.stringify(inputs.map(reverseDCF)));
"""
checks = list(cases())
out = subprocess.run(['node', '--input-type=module', '-e', script], cwd=root,
                     input=json.dumps([row[0] for row in checks]), text=True,
                     check=True, stdout=subprocess.PIPE)
results = json.loads(out.stdout)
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
