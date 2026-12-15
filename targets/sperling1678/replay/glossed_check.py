"""Apply key.tsv to the contributor's transcriptions of the glossed leaves 00019L and 00020R (sperling2_glossed_A.tsv)
and print the key's output beside the chancery's gloss, line by line. Run from the repository root:
python targets/sperling1678/replay/glossed_check.py > targets/sperling1678/replay/glossed_check.out"""
import re, pathlib
H = pathlib.Path(__file__).resolve().parent.parent
K = {}
for l in open(H / 'key.tsv', encoding='utf8'):
    if l.startswith('#'): continue
    c, v, kind, _ = l.rstrip('\n').split('\t'); K[c] = v
for l in list(open(H / 'contributor_kvant' / 'r29_2026-12-09' / 'sperling2_glossed_A.tsv', encoding='utf8'))[1:]:
    p = l.rstrip('\n').split('\t')
    if p[0] not in ('00019L', '00020R'): continue
    body = re.sub(r'\[PLAIN:[^\]]*\]', ' | ', p[2])
    dec = ''.join(' | ' if t == '|' else K.get(t, '<%s>' % t) for t in re.split(r'[.\s]+', body) if t)
    print(f'{p[0]} {p[1]}\t{dec.strip()}\t|| {p[3]}')
