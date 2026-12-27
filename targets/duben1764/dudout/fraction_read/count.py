"""Strict word count for outcome.fraction_read, by RULE.md. Usage, from targets/duben1764: python3 -I dudout/fraction_read/count.py"""
import csv, math, re, subprocess, sys
WORD = re.compile(r'[^\W\d_]+')
# line-end strokes that close a word instead of splitting it
CLOSED = {'plaisir', 'chez', 'cacher', 'deux', 'circonstances', 'rapportent', 'vois', 'il'}


def clear(path, skip=(), only=None):
    """(words, holes) of a decipherment: struck out, insertions in, a word marked [?] is a hole."""
    body = []
    for l in open(path, encoding='utf-8'):
        if l.startswith('#') or not l.strip():
            continue
        lab, _, t = l.rstrip('\n').partition(' ')
        if lab in skip or '[archivist note]' in t:
            continue
        body.append(t.strip())
    s = '\n'.join(body)
    s = re.sub(r'\[del:[^\]]*\](\[\?\])?', '', s)
    s = re.sub(r'[\[{]ins:([^\]}]*)[\]}]', r'\1', s)
    def join(m):
        w = WORD.findall(m.group(1))[-1]
        return m.group(1) + (' ' if w in CLOSED else '')
    s = re.sub(r"(\S*[^\W\d_])[-=]\s*\n\s*", join, s)
    n = h = 0
    for t in s.split():
        w = WORD.findall(t.replace('[?]', ''))
        n += len(w)
        if '[?]' in t and w:
            h += 1
    return n, h


rows = []
rows.append(('6 Mar 1764, both parts',) + clear('tx/p1764-03-06.txt'))
g = list(csv.DictReader(open('sysA_1616/close1616/strict_1765-11-15.tsv', encoding='utf-8'), delimiter='\t'))
rows.append(('15 Nov 1765', len(g) + 1, 1))
rows.append(('15/4 May 1764',) + clear('sysA_1616/may1764/transcr/may1764_clear_106R-107L.txt'))
rows.append(('15 June 1764',) + clear('dudout/system_a/june1764/clears/p1764-06-15_clear_contemporary.txt'))
rows.append(('20/31 Aug 1764',) + clear('sysA_1616/aug1764/transcr/aug1764_clear_116-117.txt'))
n, h = clear('tx/p1764-10-05.final.txt', skip=('120.00',))
rows.append(('5 Oct 1764, with closing formula', n + 10, h + 10))
n, h = clear('dudout/c04/frozen/127-128_final.txt', skip=('127.00',))
rows.append(('31 Dec 1764', n, h + 1))
out = subprocess.run([sys.executable, '-I', 'sysA_1616/letter90/check_c02/count_words.py',
                      'sysA_1616/letter90/check_c02/reading_90R-93L_key_c02_strict_plate1711.txt'], capture_output=True, text=True, check=True).stdout
s, tot = int(re.search(r'sure (\d+)', out).group(1)), int(re.search(r'total (\d+)', out).group(1))
rows.append(('90R-93L', tot, tot - s))
k = list(csv.DictReader(open('cvg_87-89/counts/k259.tsv', encoding='utf-8'), delimiter='\t'))
rows.append(('87-89', len(k), sum(r['class'] != 'sure' for r in k)))
rows.append(('1771 fragments', 13, 13))
for name, n, h in rows:
    print(f'{name:34} {n - h:5}/{n:<5} {(n - h) / n:.3f}')
N, H = sum(r[1] for r in rows), sum(r[2] for r in rows)
print(f'{"total":34} {N - H:5}/{N:<5} {math.floor(1000 * (N - H) / N) / 1000:.3f} (truncated)')
