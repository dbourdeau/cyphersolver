"""Write ledger.md: what was done for each of the 520 requests, and why where the state asked for was not given."""
import collections
from common import *
L = lambda f: json.loads((HERE / f).read_text(encoding='utf-8'))
R = L('records.json'); C = L('copied.json'); K = L('kod_apply.json'); CAT = L('catalogued.json'); KN = {x['id'] for x in L('kod_new.json')}; S = L('slater_share.json'); log = {x[0]: x for x in K['log']}
kod = {v[2]: k for k, v in K['texts'].items()}; prof = {t: {x['doc']: x for x in load(t)['outcome']['texts']} for t in ('kodst1920', 'kodst1920b')}
new = {t: {x['doc']: x for x in load(t)['outcome']['texts']} for t in ('kodst1920c', 'slatercanada1900', 'code04455radio1921', 'skm1916')}
def res(r):
    i = r['id']; ty = r['type'][:3]; m = 'm' + r['ww1'][0]
    if ty == 'Cre': return ', '.join(r['targets']), 'Credits corrected in profile.json and NOTES.md ("Credit order (31 December 2026)").' if i not in ('R003', 'R004') else 'Credit corrected (Brice Dudout, solution) and the telegram raised to "read".'
    if ty == 'Nam': return 'evora1913', 'Names entered in contributors.json and on the page.'
    if ty == 'Cat':
        if i == 'R445': return 'swet1921_latin', 'No catalogue entry exists for it. The record is copied into ww1ciphers_lasry.md of targets/swet1921_latin.'
        return 'catalogue ' + ', '.join(map(str, r['catalogue'])), re.sub(r'\d+: ', '', CAT[i]).rstrip('; ').capitalize() + '.'
    for t, x in new.items():
        if m in x and (i in KN or i in S or i in ('R370', 'R516', 'R517')): y = x[m]; return t, f"New document, {y['state']}: {y['cipher_words'] - y['holes']} of {y['cipher_words']} words stand."
    if i in kod: t, d = kod[i].split('/'); y = prof[t][d]; return f'{t}, {d}', f"His fuller reading adopted; {y['cipher_words'] - y['holes']} of {y['cipher_words']} words stand on our key or a second telegram: {y['state']}."
    if i == 'R124': return 'kodst1920b, 6727', 'The same telegram as R125 in another sending; the reading adopted for 6727 is the one of R125, 56 of 79 words.'
    if i in C: return C[i]['target'], C[i]['why']
    if i in log: x = log[i]; return f'{x[1]}, {x[2]}', f'Reading kept. By the same count his text gives {x[3]} words ({x[4]}): no more sure words than ours.'
    return '?', '?'
rows = [(r, *res(r)) for r in R]; bad = [r['id'] for r, a, b in rows if '?' == a]; assert not bad, bad
o = ['# What was done for each request', '', 'Requests of George Lasry, 31 December 2026 ([requests.md](requests.md)). Shares are measured; the counts of ww1ciphers.com are in requests.md.', '']
for ty in dict.fromkeys(r['type'] for r in R):
    o += [f'## {ty}', '', '| Request | Message | Where | Outcome |', '|---|---|---|---|']
    o += [f"| {r['id']} | [{r['title'].replace('|', '/')}]({W}{r['ww1'][0]}) | {a} | {b} |" for r, a, b in rows if r['type'] == ty] + ['']
(HERE / 'ledger.md').write_text('\n'.join(o), encoding='utf-8', newline='\n')
cnt = collections.Counter((r['type'][:12], re.sub(r'\d[\d,]*|%', '#', b)[:60]) for r, a, b in rows)
for k, v in sorted(cnt.items()): print(v, k)
