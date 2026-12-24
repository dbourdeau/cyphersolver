"""Compare our word table with the files of PR #3548 (OrjanLax345), group by group. Standard library, no network.

    python3 compare_3548.py [folder with athen1915_part2_*.tsv]      default: ../athen1915

The files are not copied here. Until #3548 is merged, take them from its commit 00a17e867502a793d0f74e27a487dae39a694131.
"""
import collections, csv, re, sys
from pathlib import Path

H = Path(__file__).resolve().parent
D = Path(sys.argv[1]) if len(sys.argv) > 1 else H.parent / 'athen1915'
if not (D / 'athen1915_part2_messages.tsv').exists(): sys.exit(f'{D}: no athen1915_part2_messages.tsv (see the docstring)')


def rows(p):
    lines = [l for l in p.read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]
    return list(csv.DictReader(lines, delimiter='\t'))


def norm(v):
    v = re.sub(r'\(.*?\)|[\[\]{}?~]', '', v).lower().split('/')[0]
    return re.sub(r'[^a-zäöüß0-9]', '', v)


key = {r['codegroup']: r for r in rows(D / 'athen1915_part2_key_attested.tsv')}
pair = {}
for r in rows(D / 'athen1915_part2_involution_key.tsv'):
    a, b = r['pair'].split('<->')
    pair[a], pair[b] = b, a
theirs = {'f' + r['frames'].split('-')[0]: r['raw_tokens'].split() for r in rows(D / 'athen1915_part2_messages.tsv')}
ours = collections.defaultdict(list)
for r in rows(H / 'frozen' / 'ETATS-FINAUX.tsv'): ours[r['feuillet']].append(r)

n = collections.Counter()
for f, a in ours.items():
    b = theirs[f]
    if len(a) != len(b): sys.exit(f'{f}: {len(a)} words against {len(b)}')
    for r, y in zip(a, b):
        x, clear = r['groupe'].lstrip('#'), r['etat_final'] == 'clair'
        if clear and y not in key: continue
        n['groups compared'] += 1
        if x != y: kind, his = 'copied differently', f"{y} = {key.get(y, {}).get('value', '')}"
        elif clear: kind, his = 'in clear for us, code for #3548', key[y]['value']
        else:
            his = ''.join(pair.get(c, '?') for c in x[2:]) if x.startswith('qe') else key.get(x, {}).get('value', '')
            same = x == '1518' or norm(his) == norm(r['valeur'])      # 1518: same sign, worded differently
            kind = 'same value' if same else 'value given differently'
            if same and r['etat_final'] == 'sur': n['  of these, sure for us'] += 1
        n[kind] += 1
        if kind != 'same value': print(f, x, '| ours:', r['valeur'], '| #3548:', his, '|', kind)
print()
for k, v in n.items(): print(f'{v:4d}  {k}')
