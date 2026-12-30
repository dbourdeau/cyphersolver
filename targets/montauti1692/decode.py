"""Apply the key to transcription.txt and count the words. Python standard library only.

    python decode.py           writes decryption.txt, the unedited output of the key
    python decode.py --check   makes it again, compares, checks words.tsv against it and prints the counts

{ } = in clear in the source, not counted. ? = a unit without a value. / = a unit that means nothing (null).
words.tsv divides the cipher into words. status: read = the key gives the word; mended = the units do not give it exactly (a hole);
clear copy = the units have a slip and words written at the time over the cipher give the word;
open = no value (a hole)."""
import csv, pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
KEYFILE = 'key.tsv'

def text(n): return (H / n).read_text(encoding='utf-8')
def rows(n): return list(csv.DictReader([l for l in text(n).splitlines() if l[:1] != '#'], delimiter='\t', quoting=csv.QUOTE_NONE))
KEY = {}
for l in text(KEYFILE).splitlines():
    c = l.split('\t')
    if l[:1] != '#' and len(c) > 1 and c[0] != 'unit' and c[1] not in ('', '?'): KEY.setdefault(c[0], '' if c[1] == '/' else c[1])
def docs():
    p = re.split(r'^@(.+)$', re.sub(r'^#.*$', '', text('transcription.txt'), flags=re.M), flags=re.M)[1:]
    return {p[i]: p[i + 1].strip() for i in range(0, len(p), 2)}
def fold(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalnum())
    return s.replace('v', 'u').replace('j', 'i')
def split(x): return [x]
def value(u):     # (4)1 = 41, the 4 also serves the group before; 68: = the letter is doubled; =31 = the group before once more, for a letter that ends one word and begins the next; !, + and ? are remarks of the transcriber
    if u in KEY: return KEY[u]
    d = u.rstrip(':'); b = re.sub(r'[()!+?=]', '', d)
    if not re.fullmatch(r'\d\d', b) or b not in KEY: return None
    return KEY[b] * (2 if u[-1] == ':' else 1)
def output(R):
    o = ['# Output of the key, not corrected. Words in { } stand in clear. ? = no value.']
    for d, b in docs().items():
        W = iter([r for r in R if r['document'] == d]); o.append('@' + d); line = []; left = []
        for x in re.findall(r'[{][^}]*[}]|\S+', b):
            if x[0] == '{': line.append(x); continue
            for u in split(x):
                if not left:
                    r = next(W); left = r['cipher'].split(); line.append(''.join(value(u) if value(u) is not None else '?' for u in left) or '/')
                assert left.pop(0) == u, (d, x, r)
        o.append(' '.join(line))
    return '\n'.join(o) + '\n'
if __name__ == '__main__':
    R = rows('words.tsv')
    if '--check' not in sys.argv:
        open(H / 'decryption.txt', 'w', encoding='utf-8', newline='\n').write(output(R)); sys.exit()
    assert text('decryption.txt') == output(R), 'decryption.txt differs'
    T = [0] * 6
    for d, b in docs().items():
        W = [r for r in R if r['document'] == d]
        for r in W:
            v = [value(u) for u in r['cipher'].split()]; got = ''.join(x if x is not None else '?' for x in v) or '/'
            assert got == r['key output'], (d, r, got)
            if r['status'] == 'read': assert None not in v and fold(got) == fold(r['word']), (d, r, got)
        n = sum(len(r['cipher'].split()) for r in W); s = [r['status'] for r in W if r['status'] != 'null']
        c = [n, len(s), s.count('read'), s.count('clear copy'), s.count('mended'), s.count('open')]; T = [x + y for x, y in zip(T, c)]
        print(f"{d}: {c[0]} units; {c[1]} cipher words: {c[2]} from the key, {c[3]} from a clear text of the time, {c[4]} mended, {c[5]} open")
    print(f"all: {T[0]} units; {T[1]} cipher words: {T[2]} from the key, {T[3]} from a clear text of the time, {T[4]} mended, {T[5]} open")
