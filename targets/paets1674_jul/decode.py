"""Apply key.tsv to transcription.txt (standard library only).
    python decode.py           write decryption.txt
    python decode.py --check   compare with it"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
rd = lambda n: (H / n).read_text(encoding='utf-8')
K = {}
for l in rd('key.tsv').splitlines():
    f = l.split('\t')
    if len(f) > 3 and not l.startswith(('#', 'alphabet')):
        K.setdefault(f[0], {})[f[1]] = f[2]
alph, n = None, 0
def word(m):
    """one run of numbers joined by commas"""
    global n
    g = re.findall(r'\d+', m[0])
    n += len(g)
    if len(g) == 1 and g[0] in K['NOM']:
        return '{' + K['NOM'][g[0]] + '}'
    return ''.join(K[alph].get(x, '[' + x + ']') for x in g)
def dec(b):
    global alph, n
    out = []
    for p in re.split(r'(\((?:6|3|5|4|9)\) ?)', b.replace("'95", '95')):
        m = re.fullmatch(r'\((\d)\) ?', p)
        if m:
            alph = m[1]; n += 1
            continue
        out.append(re.sub(r'\d{2,3}[*^]*(?:,\d{2,3}[*^]*)*[,.]?(?!\d)', word, p) if alph else p)
    return ''.join(out)
def main():
    text = '# Output of key.tsv on transcription.txt, not corrected (decode.py). {...} = a code word. 300 (0099R.21) is a plain number.\n'
    for l in rd('transcription.txt').splitlines():
        if not l.startswith('#'):
            a, b = l.split('\t')
            text += a + '\t' + (b if b.startswith('Madrid den') else dec(b)) + '\n'
    if '--check' in sys.argv:
        ok = rd('decryption.txt') == text
        print(n, 'numbers;', 'decryption the same' if ok else 'decryption DIFFERS')
        return not ok
    (H / 'decryption.txt').write_text(text, encoding='utf-8', newline='\n')
if __name__ == '__main__':
    sys.exit(main())
