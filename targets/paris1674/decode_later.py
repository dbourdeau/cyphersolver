"""Decode numbers_later_letters.txt with key.tsv and count: python3 -I -B decode_later.py  (writes decryption_later_letters.txt)
A word is counted as read when its letters give the word as it stands; the * marks (holes) are the contributor's judgement (issue #3859)."""
import pathlib, re
H = pathlib.Path(__file__).resolve().parent
K = {l.split('\t')[0]: l.split('\t')[1] for l in (H/'key.tsv').read_text(encoding='utf-8').splitlines()[1:]}
one = {'193': 'w', '135': 'c', '142': 'f'}   # two values in key.tsv; these are the ones used in these pieces
out, cnt = [], {}
for l in (H/'numbers_later_letters.txt').read_text(encoding='utf-8').splitlines():
    if l[:1] == '#' or not l: continue
    place, ws = l.split('\t'); g = place[:4]
    for w in ws.split(' ; '):
        hole = w.endswith('*'); w = w.rstrip('*')
        t = ''.join(one.get(n) or K.get(n, '?') for n in re.sub(r'\[\.+\]', '?', w).split('.'))
        c = cnt.setdefault(g, [0, 0]); c[0] += 1; c[1] += hole
        out.append(f'{place}\t{w}\t{t}' + ('\thole' if hole else ''))
head = ['# scan and line, numbers, letters from key.tsv unedited (u = u, v; i = i, j), hole']
(H/'decryption_later_letters.txt').write_text('\n'.join(head + out) + '\n', encoding='utf-8', newline='\n')
for g, (n, h) in cnt.items(): print(g, n, n - h)
print('all', sum(c[0] for c in cnt.values()), sum(c[0] - c[1] for c in cnt.values()))
