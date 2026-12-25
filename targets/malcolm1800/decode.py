"""Apply key.tsv to transcription.txt (standard library only).
    python decode.py           write decryption.txt
    python decode.py --check   compare with it"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
rd = lambda n: (H / n).read_text(encoding='utf-8')
KEY = dict(l.split('\t') for l in rd('key.tsv').splitlines() if l[:1].isdigit())
n = 0
def num(m):
    global n
    n += 1
    s = re.sub(r'[12]', '', m[1])          # the blinds
    if not s.strip('0'):
        return ''
    v = KEY.get(s, '[' + m[1] + ']')
    return v * 2 if m[2] else v
def word(m):
    return re.sub(r'(\d+)(~?)', num, m[0]).translate({ord(c): None for c in ' ,;.'})
def dec(b):
    b = re.sub(r'(?<![\w#.])\d+~?(?:[,;.] ?(?:\d+~?)(?=[,;.~/:"}\s]|$))*?(?:(?=[.](?:\s|$|\{))[.]|(?![\d~,;])|[,;](?=\s*$|\s*[^\d\s]))', word, b)
    return b.replace('#', '')
text = '# Output of key.tsv on transcription.txt, not corrected (decode.py). Clear words as written; {a/b} = a over b.\n'
for l in rd('transcription.txt').splitlines():
    if not l.startswith('# '):
        a, b = l.split('\t')
        text += a + '\t' + dec(b) + '\n'
if '--check' in sys.argv:
    same = rd('decryption.txt') == text
    print(n, 'figures; decryption', 'the same' if same else 'DIFFERS')
    sys.exit(not same)
(H / 'decryption.txt').write_text(text, encoding='utf-8', newline='\n')
