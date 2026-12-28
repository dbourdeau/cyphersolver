"""Apply the two vowel systems of key.tsv to transcription.txt; --write makes decrypt.txt and validation.tsv. Also the adapter for docs/_replay.py."""
import csv, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.txt'}
DIVIDED = True
POLYPHONY = {'b': ['b']}      # b is a (the cipher) or b itself: vpbks = vobis
rows = lambda f: [l for l in (H/f).read_text(encoding='utf8').splitlines() if l and l[0] != '#']
KEY = {'A': {}, 'B': {}}
for r in csv.DictReader(rows('key.tsv'), delimiter='\t'): KEY[r['line']][r['cipher']] = r['plain']
def units(line, w): return re.findall(r'•\d|[a-z]', w) if line == 'A' else re.findall(r'^xp|[a-z]', w)
def mechanical():
    out = []
    for l in rows('transcription.txt'):
        ref, *ws = [x for x in l.split() if x != '|']
        out.append((ref, [[(u, KEY[ref].get(u, u)) for u in units(ref, w)] for w in ws]))
    return out
def reading(): return {l[0]: l[2:] for l in rows('reading.txt')}
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    m = mechanical()
    s = '# Mechanical decode: key.tsv applied to transcription.txt, nothing corrected (b taken as a throughout).\n' + '\n'.join(r + ' ' + ' '.join(''.join(v for _, v in w) for w in ws) for r, ws in m) + '\n'
    t = [(r, u, v) for r, ws in m for w in ws for u, v in w]
    if '--write' in sys.argv:
        (H/'decrypt.txt').write_text(s, encoding='utf8', newline='\n')
        (H/'validation.tsv').write_text('# model: la\n# source: transcription.txt with key.tsv (replay.py)\n' + '\n'.join(u + '\t' + v for _, u, v in t) + '\n', encoding='utf8', newline='\n')
    print(s); print(len(t), 'signs;', sum(u in KEY[r] and u != 'xp' for r, u, _ in t), 'in the place of vowels (b of vobis counted);', len({(r, u) for r, u, _ in t if u in KEY[r]}), 'kinds of vowel sign')
