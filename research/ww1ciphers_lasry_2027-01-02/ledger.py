"""Write ledger.md: what was done for each of the 2,772 requests."""
import collections
from common import *
sys_path = __import__('sys').path; sys_path.insert(0, str(ROOT / 'docs')); import _methods as MM  # noqa: E402
PP = {f: s for s, fs in MM.PAGE_PROFILES.items() for f in fs}
R = req(); M = inp('matched.json'); C = inp('catalogued.json'); D = inp('targets_done.json'); N = inp('new_docs.json')
PAGES = {p.stem for p in (ROOT / 'docs').glob('*.html')}
page = lambda t: next((f'docs/{s}.html' for s in (PP.get(t), t.split('/')[0], t) if s in PAGES), None)
def where(v):
    a = ([f"{v['folder']}" + (f", {v['doc']}" if v['doc'] else '')] if v['folder'] else []) + ([f"catalogue {', '.join(map(str, v['cat']))}"] if v['cat'] else []) + ([f"catalogue {', '.join(map(str, v['gone']))} (no longer in the catalogue)"] if v.get('gone') else [])
    return '; '.join(a)
def res(x):
    k = x['no']; v = M[k]; cat = '; '.join(re.sub(r'^\d+: ', '', s) for s in C.get(k, [])); cat = (cat[:1].upper() + cat[1:] + '.') if cat else ''
    if k in N: n = N[k]; return f"{n['target']}, {n['doc']}", f"New document, {n['state']}: {n['words'] - n['holes']} of {n['words']} words stand."
    if k == 'R0012': cat = 'catalogue 7281: read elsewhere.'
    if cat == 'Already done.': cat = 'Read elsewhere, with the other record of the same entry.'
    if k in D: return where(v), (D[k]['why'] + (f' Catalogue: {cat}' if cat else '')).strip()
    if x['kind'] == 'link':
        if v['folder']: return where(v), 'Link recorded in docs/_ww1_links.json' + (f", shown on {page(v['folder'])}." if page(v['folder']) else '; the target has no page.') + (f' {cat}' if cat else '')
        if v['cat']: return where(v), cat
        return where(v) or x['target'], 'No live target or catalogue entry on main. The link is kept in docs/_ww1_links.json under "other"; nothing on the site shows it.'
    if cat: return where(v), cat
    if x['kind'] == 'reading' and v.get('gone'): return where(v), 'The entry has left the catalogue (read elsewhere or removed before). Nothing to change; the record stays in records.json.'
    return where(v) or x['target'], '?'
rows = [(x, *res(x)) for x in R]; bad = [(x['no'], x['kind'], x['target'], a) for x, a, b in rows if b == '?' or not b]
NAMES = {'credit': 'A. Credits', 'reading': 'B. Fuller readings', 'missing_telegram': 'C. Telegrams to add', 'date': 'D. Dates', 'group': 'E. Groups', 'link': 'F. Links'}
o = ['# What was done for each request', '', f'{LIST[:1].upper()}{LIST[1:]}. Shares are measured with measure27.py; the counts of ww1ciphers.com are in requests.md.', '']
for ty, nm in NAMES.items():
    o += [f'## {nm}', '', '| Request | Message | Where | Outcome |', '|---|---|---|---|'] + [f"| {x['no']} | [m/{x['m']}]({W}{x['m']}) | {a} | {b.replace('|', '/')} |" for x, a, b in rows if x['kind'] == ty] + ['']
wr((HERE / 'ledger.md').relative_to(ROOT).as_posix(), '\n'.join(o))
print(len(rows), 'bad', bad[:20], len(bad))
for k, n in sorted(collections.Counter((x['kind'], re.sub(r'\d[\d,]*|%|\(\[.*?\)\)', '#', b)[:70]) for x, a, b in rows).items()): print(n, *k)
