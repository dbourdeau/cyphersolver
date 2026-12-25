"""Apply key.tsv to transcription.txt (standard library only).
    python decode.py           write decryption.txt
    python decode.py --check   compare with it"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
rd = lambda n: (H / n).read_text(encoding='utf-8')
K = {}
for l in rd('key.tsv').splitlines():
    f = l.split('\t')
    if len(f) > 2 and not l.startswith('# ') and f[0] != 'code':
        K[f[0]] = f[1]
MARKS = ('.', ',', '/', '..', '-', './', '.7')
n = 0
def dec(b):
    global n
    out = []
    for p in re.split(r'("[^"]*"|\{[^}]*\}|\[[^\]]*\])', b):
        if p[:1] in ('"', '['):
            out.append(p)
        elif p[:1] == '{':
            n += 1
            out.append('<' + K[p] + '>' if K.get(p) else p)
        else:
            for q in re.split(r'( )', p):
                if q.strip() and q not in MARKS and q != '200':
                    n += sum(c in K for c in q)
                    q = ''.join(K.get(c, c) for c in q)
                elif q == '.7':
                    q = '. d'; n += 1
                out.append(q)
    return ''.join(out)
text = '# Output of key.tsv on transcription.txt, not corrected (decode.py). u stands for u, v (and w).  <...> = one sign for a word.\n'
for l in rd('transcription.txt').splitlines():
    if l.startswith('# '):
        continue
    a, b = l.split('\t')
    text += a + '\t' + dec(b) + '\n'
if '--check' in sys.argv:
    same = rd('decryption.txt') == text
    print(n, 'cipher signs; decryption', 'the same' if same else 'DIFFERS')
    sys.exit(not same)
(H / 'decryption.txt').write_text(text, encoding='utf-8', newline='\n')
