"""Apply the key to transcription.txt and count the words. Python standard library only.

    python decode.py           writes decryption.txt, the unedited output of the key
    python decode.py --check   makes it again, compares, and prints the counts

transcription.txt has the figures as they stand; words in { } are in clear and not counted. words.tsv cuts the figures into the units
of the key. status: read = the key gives the word; mended = it does not give it exactly (a hole); open = not read (a hole)."""
import csv, pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent

def text(n): return (H / n).read_text(encoding='utf-8')
def rows(n): return list(csv.DictReader([l for l in text(n).splitlines() if l[:1] != '#'], delimiter='\t', quoting=csv.QUOTE_NONE))
KEY = {r['unit']: r['value'] for r in rows('key.tsv') if r['value'] not in ('', '?')}
def docs():
    p = re.split(r'^@(.+)$', re.sub(r'^#.*$', '', text('transcription.txt'), flags=re.M), flags=re.M)[1:]
    return {p[i]: p[i + 1].strip() for i in range(0, len(p), 2)}
def fold(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalpha() and c.isascii())
    return s.replace('v', 'u').replace('j', 'i').replace('z', 'x')
def output(R):
    o = ['# Output of the key, not corrected. Words in { } stand in clear. <n> = a unit without a value.']
    for d, b in docs().items():
        W = [r for r in R if r['document'] == d]; o.append('@' + d); line = []; left = ''
        for x in re.findall(r'[{][^}]*[}]|\d+', b):
            if x[0] == '{': line.append(x); continue
            while x:
                if not left:
                    r = W.pop(0); left = r['cipher'].replace(' ', ''); line.append(''.join(KEY.get(u, f'<{u}>') for u in r['cipher'].split()))
                n = min(len(x), len(left)); assert x[:n] == left[:n], (d, x, r); x, left = x[n:], left[n:]
        assert not W and not left, d; o.append(' '.join(line))
    return '\n'.join(o) + '\n'
if __name__ == '__main__':
    R = rows('words.tsv')
    if '--check' not in sys.argv:
        open(H / 'decryption.txt', 'w', encoding='utf-8', newline='\n').write(output(R)); sys.exit()
    assert text('decryption.txt') == output(R), 'decryption.txt differs'
    T = [0] * 5
    for d in docs():
        W = [r for r in R if r['document'] == d]
        for r in W:
            if r['status'] == 'read':
                assert all(u in KEY for u in r['cipher'].split()) and fold(''.join(KEY[u] for u in r['cipher'].split())) == fold(r['word']), (d, r)
        s = [r['status'] for r in W]; c = [sum(len(r['cipher'].split()) for r in W), len(s), s.count('read'), s.count('mended'), s.count('open')]
        T = [x + y for x, y in zip(T, c)]
        print(f"{d}: {c[0]} units; {c[1]} cipher words: {c[2]} from the key, {c[3]} mended, {c[4]} open")
    print(f"all: {T[0]} units; {T[1]} cipher words: {T[2]} from the key, {T[3]} mended, {T[4]} open")
