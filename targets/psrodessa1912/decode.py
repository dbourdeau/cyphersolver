"""Look up every fraction (line/letter) of transcription.txt in key.tsv (standard library only).
    python decode.py           write decryption.txt
    python decode.py --check   compare with it"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
rd = lambda n: (H / n).read_text(encoding='utf-8')
KEY = {}
SKIP = '41'   # passages counted without the hard sign
for l in rd('key.tsv').splitlines():
    f = l.split('\t')
    if f[0].isdigit():
        KEY[int(f[0])] = [c for c in f[1].lower() if c.isalpha()]
n = 0
def look(m, skip):
    global n
    n += 1
    a, b = m[1], m[2]
    if not (a.isdigit() and b.isdigit()):
        return '[?]'
    row = [c for c in KEY.get(int(a), []) if c not in skip]
    return row[int(b) - 1] if int(b) <= len(row) else '[?]'
def dec(s, skip):
    s = re.sub(r'(\d+|\[blot\])/(\d+|\[blot\])\??', lambda m: '\x01' + look(m, skip), s)
    return re.sub(r' ?\x01', '', re.sub(r'(?<=[^\x01 ]) \x01', '', re.sub(r'([|.,(=–—-]) \x01', r'\1 ', s)))
text = '# Output of key.tsv on transcription.txt, not corrected (decode.py). [?] = a figure that cannot be read.\n'
for l in rd('transcription.txt').splitlines():
    if not l.startswith('#'):
        a, b = l.split('\t')
        text += a + '\t' + dec(b, 'ъ' if SKIP and a.startswith(SKIP) else '').strip() + '\n'
if '--check' in sys.argv:
    same = rd('decryption.txt') == text
    print(n, 'fractions; decryption', 'the same' if same else 'DIFFERS')
    sys.exit(not same)
(H / 'decryption.txt').write_text(text, encoding='utf-8', newline='\n')
