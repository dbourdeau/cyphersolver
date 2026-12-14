"""Count the period decipherment (interlinear gloss) of Molinari's glossed pages as readings, by words.

Run from the repository root:  python targets/molinari1765/reading/count_glosses.py
Sources: Viktor Kvant's adjudicated transcription (contributor_kvant/D/*.tsv, column 'klartext') for the glossed pages
in his files, and reading/glosses_*.txt for pages transcribed here. A word is a run of letters or digits; an elided
article or pronoun (qu', l', d', s', n', m') counts as its own word. '[?]' is a word not read; '[word?]' is a doubtful
reading and counts as read. Bare duplicates (no gloss) are listed and not counted.
"""
import csv, glob, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'contributor_kvant', 'D')
WORD = re.compile(r"\[\?\]|[^\W_]+'?", re.UNICODE)

def count(text):
    toks = WORD.findall(text)
    return len(toks), sum(1 for t in toks if t == '[?]')

pages, bare = {}, []
for f in sorted(glob.glob(os.path.join(D, '*.tsv'))):
    name = os.path.basename(f)[len('R0003585_'):-4]
    rows = list(csv.DictReader(open(f, encoding='utf-8'), delimiter='\t'))
    text = ' '.join((r.get('klartext') or '').strip() for r in rows)
    if not text.strip():
        bare.append(name); continue
    n, h = count(text)
    pages[name] = {'source': 'Kvant D/', 'gloss_lines': sum(1 for r in rows if (r.get('klartext') or '').strip()), 'words': n, 'not_read': h}
for f in sorted(glob.glob(os.path.join(HERE, 'glosses_*.txt'))):
    cur = None; buf = {}
    for line in open(f, encoding='utf-8'):
        line = line.rstrip('\n')
        if line.startswith('#') or not line.strip():
            continue
        if line.startswith('== '):
            cur = line[3:].strip().replace(' left', '_L').replace(' right', '_R'); buf[cur] = []; continue
        buf[cur].append(line)
    for p, lines in buf.items():
        n, h = count(' '.join(lines))
        pages[p] = {'source': os.path.basename(f), 'gloss_lines': len(lines), 'words': n, 'not_read': h}
tot = sum(v['words'] for v in pages.values()); holes = sum(v['not_read'] for v in pages.values())
out = {'pages': pages, 'bare_duplicates_not_counted': bare, 'words': tot, 'read': tot - holes, 'not_read': holes}
json.dump(out, open(os.path.join(HERE, 'gloss_counts.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
for p, v in pages.items():
    print(f"{p:10} {v['source']:24} lines {v['gloss_lines']:3} words {v['words']:4} not read {v['not_read']}")
print(f'total: {tot - holes} read of {tot} gloss words; bare duplicates not counted: {", ".join(bare)}')
