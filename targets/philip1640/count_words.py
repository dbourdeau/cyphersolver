"""Count the words of reading.md by mark: python3 -I -B count_words.py"""
import pathlib, re
txt = (pathlib.Path(__file__).resolve().parent / 'reading.md').read_text(encoding='utf-8')
tot = dict(sure=0, probable=0, restored=0, unread=0)
for part in txt.split('\n## ')[1:]:
    head, body = part.split('\n', 1)
    c = dict.fromkeys(tot, 0)
    for w in body.split():
        k = 'unread' if '‹' in w else 'probable' if '{' in w else 'restored' if '[' in w else 'sure'
        c[k] += 1; tot[k] += 1
    n = sum(c.values()); print(head.split('.')[0], n, 'words', c, f"sure {c['sure']/n:.3f} sure+probable {(c['sure']+c['probable'])/n:.3f}")
n = sum(tot.values()); print('both', n, 'words', tot, f"sure {tot['sure']/n:.3f} sure+probable {(tot['sure']+tot['probable'])/n:.3f}")
