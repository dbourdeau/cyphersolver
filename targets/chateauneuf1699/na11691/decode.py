"""Unedited output of the frozen key (frozen/cle-2.tsv) on reader A's transcription. Nothing is corrected or supplied.
Values are joined by '.', a group with no value stays [n], a group filed as mute (statut muet) prints '_'.
Run in this folder: python decode.py  (writes decryption_1693-06-03.txt, decryption_1693-06-15.txt and groups_*.txt)"""
import csv, pathlib, re
H = pathlib.Path(__file__).resolve().parent
K = {r['code']: ('_' if r['statut'] == 'muet' else r['value'])
     for r in csv.DictReader(open(H / 'frozen/cle-2.tsv', encoding='utf-8'), delimiter='\t')}
def lines(name, page=''):
    for l in open(H / 'frozen' / name, encoding='utf-8'):
        m = re.match(r'\s*(?:(\d{4}[GD]) )?([GDLB]+\d+)\s*:\s*(.*)', l)
        if not m: continue
        g = [x for seg in m[3].split('|') if not re.search('[A-Za-zÀ-ÿ]', seg) for x in re.findall(r'\d+\??|_', seg)]
        if g: yield (m[1] or page) + ' ' + m[2], g
DOCS = {'1693-06-15': [('p2-lecteur-A.txt', '')],
        '1693-06-03': [('p2-lecteur-A-bas.txt', ''), ('lecteur-A.txt', '0247'), ('p2-0248-A.txt', '0248')]}
for d, files in DOCS.items():
    rows = [r for f, p in files for r in lines(f, p)]
    head = f'# Chateauneuf to Louis XIV, {d}, NA 1.01.02 inv. 11691, cipher lines only (label: scan, G/D = left/right page, line)\n'
    (H / f'groups_{d}.txt').write_text(head + ''.join(f"{a.replace(' ', '-')} {' '.join(g)}\n" for a, g in rows), encoding='utf-8')
    (H / f'decryption_{d}.txt').write_text(head + ''.join(
        f"{a}: " + '.'.join(K.get(x.rstrip('?'), f'[{x}]') for x in g) + '\n' for a, g in rows), encoding='utf-8')
    print(d, 'groups', sum(x != '_' for _, g in rows for x in g))
