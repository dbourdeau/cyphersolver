"""funchal1905: decode the telegrams with the printed code book.

Book: Diccionario Cryptographico especialmente coordenado para a correspondencia official (Lisbon, 1890),
https://books.google.com/books?id=zNuWr_gIfCoC (the same book as evora1913, interior1911, hintze1903, sabugosa1910).
Rule (found by the maintainers, review of 31 Dec 2026): row = the last two figures of the group; page = the figures
before them minus 26 in 1905, minus 138 in February-March 1906, minus 167 later in 1906; a result over 214 (places)
adds 2, because pages 215-216 hold no entries.

python verify.py            write decryption.txt and reading.md from transcription.txt and codebook.tsv, print counts
python verify.py --check    also exit 1 if a group's page and row in codebook.tsv break the rule
"""
import csv, re, sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
OFFSET = {'+0': 26, '+11200': 138, '+14100': 167}


def rule(group, offset):
    label, row = divmod(int(group), 100)
    page = label - offset
    return (page + 2 if page > 214 else page), row


ROWS = list(csv.DictReader((l for l in open(HERE / 'codebook.tsv', encoding='utf-8') if not l.startswith('#')), delimiter='\t'))
BOOK = {(int(r['page']), int(r['row'])): r for r in ROWS}
# groups whose book entry does not fit the sentence: kept as the key gives them in decryption.txt, holes in the reading
# (the same page and row can fit in one telegram and not in another, so the list is by group; reasons in NOTES.md)
DOUBT = {'07161', '22331', '13260', '11574', '22727', '16737', '07631', '16416', '33927', '28138', '31817', '20389',
         '25773', '09230', '21485', '21441'}


def clean(entry):
    entry = re.sub(r'\s*\((syllaba|lettra)\)', '', entry)
    return entry.split('. ')[0].rstrip('.')


bad, out_dec, out_read, counts = [], [], [], []
doc = offset = None
for line in open(HERE / 'transcription.txt', encoding='utf-8'):
    line = line.rstrip('\n')
    if line.startswith('Doc'):
        m = re.search(r'(Base \+0|Additive \+\d+)', line)
        offset = OFFSET.get(m.group(1).split()[-1]) if m else None
        doc = line.split(' (')[0]
        out_read.append('\n### ' + line.replace(' — ', ', ', 1) + '\n')
        counts.append([doc, 0, 0, 0])
        continue
    if not line.strip() or line.startswith('#'):
        continue
    img, text = line.split(':', 1)
    img = img.split()[0]
    if offset is None:
        out_read.append(f'{img}: {text.strip()}')
        continue

    def sub(m):
        g, clerk = m.group(1), m.group(2)
        page, row = rule(g, offset)
        e = BOOK.get((page, row), {}).get('entry', '')
        out_dec.append(f'{img}\t{g}\t{page}.{row:02d}\t{e or "-"}\t{clerk or ""}')
        counts[-1][1] += 1
        if clerk:
            counts[-1][2] += 1
            return clerk
        if e and g not in DOUBT:
            counts[-1][3] += 1
            return clean(e)
        return f'[?{clean(e) if e else "..."}]'
    rd = re.sub(r'(\d{5})\??(?: \[=([^\]]*)\])?', sub, text)
    rd = rd.replace('hin ton', 'Hinton').replace('Hinton ton', 'Hinton')   # two syllable groups, one name
    out_read.append(f'{img}:{rd}')

if '--check' in sys.argv:
    for (p, r), v in BOOK.items():
        if v['group'] and v.get('offset'):
            if rule(v['group'], int(v['offset'])) != (p, r):
                bad.append(v['group'])

open(HERE / 'decryption.txt', 'w', encoding='utf-8').write(
    '# The groups of every telegram with their page and row in the Diccionario Cryptographico (Lisbon, 1890) by the rule in\n'
    '# verify.py, the entry printed there (- = page not looked up), and the word the Lisbon clerk wrote over the group, if any.\n'
    'image\tgroup\tpage.row\tbook entry\tclerk\n' + '\n'.join(out_dec) + '\n')
open(HERE / 'reading.md', 'w', encoding='utf-8').write(open(HERE / 'reading_head.md', encoding='utf-8').read() + '\n'.join(out_read) + '\n')
for d, n, c, b in counts:
    if n:
        print(f'{d}: {n} groups; {c} with the clerk\'s word, {b} read from the book, {n - c - b} holes')
tot = [sum(x[i] for x in counts) for i in (1, 2, 3)]
print(f'all: {tot[0]} groups, {tot[1]} clerk, {tot[2]} book, {tot[0] - tot[1] - tot[2]} holes; rule broken: {bad or "never"}')
sys.exit(1 if bad else 0)
