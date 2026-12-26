"""Applies the key of this folder to the 19 letters of 1652-1653. From the repository root:

    python3 targets/beuningen1653/keyser_1652_1653/decode.py

Key: ../supplement_2026-12-25/key_1653_1654.tsv (all letters and most codes), then key_additions.tsv (codes added here from
glosses of the time). Writes decryption.txt (unedited output) and counts.tsv. A cipher word counts as read only if the key
gives every number in it. Two words of 25 January 1653 (de elue) are already counted in the supplement and are left out."""
import csv, re
from pathlib import Path
H = Path(__file__).resolve().parent
def rows(p): return csv.DictReader((l for l in open(p, encoding='utf-8') if l[0] != '#'), delimiter='\t')
key = {int(r['cipher']): r['plain'] for r in rows(H.parent / 'supplement_2026-12-25' / 'key_1653_1654.tsv')}
new = {int(r['cipher']): r['plain'] for r in rows(H / 'key_additions.tsv')}
assert not set(key) & set(new)
doubt = {(r['letter'], r['cipher']) for r in rows(H / 'doubts.tsv')}
gloss = {(r['letter'], r['cipher']) for r in rows(H / 'glosses.tsv')}
OLD = {('1653-01-25-b', '13,19'), ('1653-01-25-b', '17,33,56,16')}
PLAIN = {('1652-10-19', '7'), ('1652-10-19', '25')}      # plain numbers in the clear text: 7 weeks, 25 ships
out, cnt, order = ['# Unedited output of the key (decode.py). *...* = cipher; [n] = no value in the key.'], {}, []
used_d, used_g = set(), set()
def flush(i, s):
    line = []
    for p in re.split(r'(<[^>]*>)', s):
        if p[:1] == '<': line.append(re.sub(r'\s*\[margin:[^\]]*\]', '', p[1:-1])); continue
        for w in p.replace('?', '').split(';'):
            g = [int(x) for x in re.findall(r'\d+', w)]
            if not g: continue
            c = ','.join(map(str, g))
            if (i, c) in PLAIN: line.append(c); continue
            ok = all(x in key or x in new for x in g)
            v = ''.join(key.get(x) or new.get(x) or f'[{x}]' for x in g)
            line.append(f'*{v}*')
            if (i, c) in OLD: continue
            n = cnt[i]; n[0] += 1; n[1] += ok; n[2] += ok and (i, c) not in doubt; n[3] += (i, c) in gloss
            n[4] += ok and any(x in new for x in g)
            if (i, c) in doubt: used_d.add((i, c))
            if (i, c) in gloss: used_g.add((i, c))
    out.append(' '.join(line))
cur, buf = None, ''
for l in open(H / 'transcription.txt', encoding='utf-8').read().split('\n') + ['== end | ']:
    if l.startswith('=='):
        if cur: flush(cur, buf)
        cur, buf = l[3:].split(' | ')[0], ''
        if cur != 'end': cnt[cur] = [0] * 5; order.append(cur); out += ['', l]
    elif cur and l and l[0] != '#':
        l = l.split(' ', 1)[1].strip()
        buf += l[:-1] if l.endswith('=') else l + ' '
assert used_d == doubt and used_g | OLD >= gloss, (doubt - used_d, gloss - used_g)
(H / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
with open(H / 'counts.tsv', 'w', encoding='utf-8') as f:
    print('letter', 'cipher_words', 'read', 'read_from_one_copy_alone', 'glossed_at_the_time', 'read_with_a_code_added_here', sep='\t', file=f)
    for i in order: print(i, *cnt[i], sep='\t', file=f)
    t = [sum(c[k] for c in cnt.values()) for k in range(5)]
    print('all', *t, sep='\t', file=f)
print(open(H / 'counts.tsv').read(), f'{t[1]} of {t[0]} = {t[1]/t[0]:.3f}', sep='')
