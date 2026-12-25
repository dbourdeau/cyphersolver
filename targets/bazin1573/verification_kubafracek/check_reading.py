"""Compare reading_p191_194.txt letter by letter with decode_v2.txt and count the words. v=u and j=i count as equal; apostrophes, spaces
and [supplied] letters are left out of the comparison. Any other difference is printed and gives exit code 1.
Run: python -I -B check_reading.py"""
import difflib, pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
def read(f): return dict(l.split(' ', 1) for l in (H / f).read_text(encoding='utf-8').splitlines() if re.match(r'p\d', l))
D, R = read('decode_v2.txt'), read('reading_p191_194.txt')
def norm(s):
    s = re.sub(r'<[^>]*>', '#', s); s = re.sub(r'\[[^\]]*\]', '', s)
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower()
    return re.sub('[^a-z#]', '', s).replace('v', 'u').replace('j', 'i')
bad = 0; c = {}
for i in D:
    if i.startswith('p191.c'): continue
    if i not in R: print('missing', i); bad += 1; continue
    a, b = norm(D[i]), norm(R[i])
    if a != b:
        bad += 1; print(i, [(a[x:y], b[z:w]) for t, x, y, z, w in difflib.SequenceMatcher(None, a, b, False).get_opcodes() if t != 'equal'])
t = re.sub(r'<[^>]*>', ' ', ' '.join(R[i] for i in R)); t = t.replace('= ', '')      # a word divided over two lines is one word
for w in t.split():
    w = w.strip('=')
    if not re.search('[^\\W\\d_]', w): continue
    k = 'unread' if '{' in w else 'probable' if '*' in w or '[' in w else 'sure'
    n = max(1, len([x for x in re.split("'", w) if x])); c[k] = c.get(k, 0) + n
print(len(R), 'lines;', bad, 'lines differ from the decode;', c, 'words in cipher, elided words counted apart')
sys.exit(bool(bad))
