"""Summarize cell differences and independently check reference calculations."""
import json
from itertools import combinations
from pathlib import Path


def main():
    directory = Path('.local/audit')
    books = [b for b in json.loads((directory / 'inventory.json').read_text()) if 'sheets' in b]
    output = {'comparisons': [], 'checks': []}
    for left, right in combinations(books, 2):
        differences = []
        for sheet in sorted(set(left['sheets']) | set(right['sheets'])):
            a = left['sheets'].get(sheet, {}).get('cells', {})
            b = right['sheets'].get(sheet, {}).get('cells', {})
            changed = [cell for cell in sorted(set(a) | set(b)) if a.get(cell) != b.get(cell)]
            differences.append({'sheet': sheet, 'changed_cells': len(changed),
                                'cells': changed})
        output['comparisons'].append({'left': left['file'], 'right': right['file'], 'differences': differences})
    for book in books:
        def v(sheet, cell):
            return book['sheets'][sheet]['cells'][cell]['cached']
        def check(label, actual, expected):
            output['checks'].append({'book': book['file'], 'check': label,
                                    'difference': actual - expected,
                                    'pass': abs(actual - expected) < 1e-7})
        for col in 'BCD':
            bs = lambda row: v('Balance Sheet', f'{col}{row}')
            cf = lambda row: v('Statements of cash flows', f'{col}{row}')
            eq = lambda row: v("Statement of Stockholders' Equi", f'{col}{row}')
            inc = lambda row: v('Income Statement', f'{col}{row}')
            for label, actual, expected in [
                ('accounting equation', bs(17), bs(30)+bs(36)),
                ('current assets detail', bs(10), sum(bs(r) for r in range(4,10))),
                ('income gross profit', inc(8), inc(4)-inc(7)),
                ('income operating profit', inc(12), inc(8)-inc(11)),
                ('income net profit', inc(16), inc(14)-inc(15)),
                ('cash operating detail', cf(17), sum(cf(r) for r in [5,7,8,9,11,12,13,14,15,16])),
                ('cash investing detail', cf(25), sum(cf(r) for r in range(20,25))),
                ('cash financing detail', cf(35), sum(cf(r) for r in range(28,35))),
                ('cash bridge', cf(38), cf(2)+cf(17)+cf(25)+cf(35)),
                ('equity components', eq(24), eq(9)+eq(17)+eq(22)),
                ('equity common rollforward', eq(9), sum(eq(r) for r in range(5,9))),
                ('equity retained rollforward', eq(17), sum(eq(r) for r in range(12,17))),
                ('equity OCI rollforward', eq(22), eq(20)+eq(21)),
                ('equity statement to balance sheet', eq(24), bs(36)),
            ]:
                check(col+' '+label, actual, expected)
        for prev, col in [('B','C'),('C','D')]:
            check(col+' cash continuity', v('Statements of cash flows',col+'2'),v('Statements of cash flows',prev+'38'))
            check(col+' equity continuity', v("Statement of Stockholders' Equi",col+'2'),v("Statement of Stockholders' Equi",prev+'24'))
        rate = v('DCF', 'D13')
        pv = sum(v('DCF', c+'2')/(1+rate)**t for t,c in enumerate('EFGHI',1))
        check('discounted explicit cash flows', v('DCF','D16'), pv)
        if 'Assumptions' in book['sheets']:
            for col in 'BCDEFGHIJ':
                fcff = v('DCF',col+'34')*(1-v('DCF',col+'35'))+v('DCF',col+'37')-v('DCF',col+'38')-v('DCF',col+'40')
                check(col+' FCFF', v('DCF',col+'43'), fcff)
            equity = pv + v('DCF','J43')/(rate-v('DCF','D14'))/(1+rate)**5 + v('DCF','D23')-v('DCF','D24')-v('DCF','D25')
            check('intrinsic value independent arithmetic',v('DCF','D20'),equity/v('DCF','D19'))
    (directory/'comparison.json').write_text(json.dumps(output,indent=2))
    for comparison in output['comparisons']:
        print(comparison['left'], 'VERSUS',comparison['right'])
        print([(d['sheet'],d['changed_cells']) for d in comparison['differences'] if d['changed_cells']])
    print('Checks:',len(output['checks']),'passed:',sum(c['pass'] for c in output['checks']))
    print(json.dumps([c for c in output['checks'] if not c['pass']],indent=2))


if __name__ == '__main__':
    main()
