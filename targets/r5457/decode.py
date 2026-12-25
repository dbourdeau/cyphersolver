"""Apply the key (key_sheet.tsv if there is one, else key.tsv) to the sign lists, nothing corrected, and check the reading against the result.
    python decode.py            write <doc>_decryption.txt and validation.tsv
    python decode.py --check    exit 1 unless the filed decryptions are what the key gives and every difference between
                                reading and key output is marked; prints signs, cipher words and holes for each text
Sign lists (<doc>_signs.txt): two-digit row number, then the row. [..] clear text, <..> a sign with no key value, ? an
unread sign, space = word space on the leaf, # comment. If signs.cfg says "spaced", one label is one sign and spaces
only part the labels; else one character is one sign and the labels listed in signs.cfg are name signs of two characters.
Reading marks (reading.md): **bold** = written in cipher; [x<y] = x is read where the key gives y (? = unread sign, nothing
= the cipher has nothing there or the letter y is left out); (..) = abbreviation written out; {..} = the probable value of
a name sign; [...] = unread sign. A cipher word with [ or { in it is a hole."""
import re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
KEY = {}
KF = 'key_sheet.tsv' if (H / 'key_sheet.tsv').exists() else 'key.tsv'
for ln in (H / KF).read_text(encoding='utf-8').splitlines():
    if ln.strip() and not ln.startswith('//') and not ln.startswith('sign\t'):
        s, v = ln.split('\t')[:2]
        KEY[s] = v
CFG = (H / 'signs.cfg').read_text(encoding='utf-8').split()
SPACED, NAMES = CFG[0] == 'spaced', CFG[1:]
TOK = re.compile(r'\[[^\]]*\]|<[^>]*>|' + ''.join(re.escape(n) + '|' for n in NAMES) + r'\s+|.')


def rows(doc):
    for ln in (H / (doc + '_signs.txt')).read_text(encoding='utf-8').splitlines():
        m = re.match(r'(\d\d) (.*)', ln)
        if m: yield m[1], (re.findall(r'\[[^\]]*\]|[^\s\[]+', m[2]) if SPACED else TOK.findall(m[2]))


def value(t):
    """(text for the decryption, text for the comparison)"""
    if t.startswith('['): return t, ''
    v = KEY.get(t, '?')
    if v == '-': return '', ''
    if v == '?': return ('?' if t == '?' else t if t.startswith('<') else '<' + t + '>'), '#'
    return (' ' + v.upper() + ' ' if ' ' in v or len(v) > 1 and v.islower() and (SPACED or t.isalpha() or t in '9~') and v not in DOUBLE else v), re.sub('[^a-z]', '', v.lower())


DOUBLE = {'ll', 'nn', 'ss', 'tt', 'mm', 'rr'}


def run(doc):
    out, stream, pairs = [], '', []
    for n, toks in rows(doc):
        line = ''
        for t in toks:
            if t.isspace(): line += ' '; continue
            a, b = value(t)
            line += (' ' + a + ' ') if t[0] in '[<' or a.startswith('<') else a
            stream += b
            if t[0] != '[': pairs.append((t, '' if b == '#' else b or '-'))
        out.append(n + ' ' + re.sub(r'\s+', ' ', line).strip())
    return out, stream, pairs


def reading(doc):
    t = (H / 'reading.md').read_text(encoding='utf-8').split('\n## ' + doc.upper() + '\n')[1].split('\n## ')[0]
    bold = ' '.join(re.findall(r'\*\*(.+?)\*\*', t, re.S))
    bold = re.sub(r'\{[^}]*\}', lambda m: m[0].replace(' ', '_'), bold).replace("'", ' ')
    for v in KEY.values():  # a name of two words is one sign and one word
        if ' ' in v: bold = bold.replace(v, v.replace(' ', '_'))
    words = [w for w in bold.split() if re.search(r'[\w\[{]', w)]
    holes = [w for w in words if '[' in w or '{' in w]
    s = re.sub(r'\{[^}]*\}|\[\.\.\.\]', '#', bold)
    s = re.sub(r'\[[^<\]]*<([^\]]*)\]', lambda m: m[1].replace('?', '#'), s)
    s = re.sub(r'\([^)]*\)', '', s).lower()
    for a, b in zip('àèéìòóùv', 'aeeioouu'): s = s.replace(a, b)
    return re.sub(r'[^a-z#]', '', s), len(words), holes


ok, total, allpairs = True, [0, 0], []
for p in sorted(H.glob('*_signs.txt')):
    doc = p.name[:-10]
    out, stream, pairs = run(doc)
    allpairs += pairs + [('gap', '?')]
    text = '# ' + p.name + ' with ' + KF + ' applied by decode.py, nothing corrected. [..] clear text, <..> a sign without a key value, ? an unread sign, CAPITALS a word sign.\n' + '\n'.join(out) + '\n'
    q = H / (doc + '_decryption.txt')
    if '--check' not in sys.argv: q.write_text(text, encoding='utf-8', newline='\n')
    same = q.read_text(encoding='utf-8') == text
    r, n, holes = reading(doc)
    k = re.sub('[^a-z#]', '', stream.replace('v', 'u'))
    if r != k:
        i = next((i for i, (a, b) in enumerate(zip(r, k)) if a != b), min(len(r), len(k)))
        print('  first unmarked difference: reading', r[max(0, i - 25):i + 25], '| key', k[max(0, i - 25):i + 25])
    ok &= same and r == k
    total[0] += n; total[1] += len(holes)
    print('%s: decryption %s; reading %s; %d signs, %d cipher words, %d holes, %.1f %%' % (doc, 'reproduces' if same else 'DIFFERS', 'follows the key' if r == k else 'HAS UNMARKED CHANGES', len(pairs), n, len(holes), 100 * (n - len(holes)) / n))
    print('   holes:', ' | '.join(holes))
print('total: %d of %d cipher words' % (total[0] - total[1], total[0]))
if '--check' in sys.argv: sys.exit(0 if ok else 1)
(H / 'validation.tsv').write_text('# model: it-cinquecento\n# source: the sign lists with ' + KF + ' (decode.py)\n' + ''.join('%s\t%s\n' % (a, b or '?') for a, b in allpairs), encoding='utf-8', newline='\n')
