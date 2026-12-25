"""Apply key.tsv to transcription.txt. Python standard library only.

    python decode.py           writes decryption.txt (the unedited output of the key)
    python decode.py --check   makes it again, compares it, compares reading.md letter by letter and counts the words"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
P = [int(l.split('\t')[1]) - 1 for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines() if l[:1].isdigit()]
NULLS = {'part 1': 'abcdefghi', 'part 2': 'abcdefghiklmnop'}


def parts(name, mark):
    d, k = {}, None
    for l in (H / name).read_text(encoding='utf-8').splitlines():
        if l.startswith(mark): k = l[len(mark):].strip(); d[k] = ''
        elif k and l.strip(): d[k] += l.strip() + ' '
    return d


T = {k: v.replace(' ', '') for k, v in parts('transcription.txt', '@ ').items()}
D = {k: [''.join(v[b + p] for p in P) for b in range(0, len(v), 28)] for k, v in T.items()}
out = '# Output of the key, not corrected, one block of 28 letters a line.\n' + ''.join(f'\n@ {k}\n' + '\n'.join(v) + '\n' for k, v in D.items())
f = H / 'decryption.txt'
if '--check' not in sys.argv:
    f.write_text(out, encoding='utf-8', newline='\n'); sys.exit()
bad = f.read_text(encoding='utf-8') != out
print('decryption.txt', 'DIFFERS' if bad else 'same')
N = M = 0
for k, t in parts('reading.md', '## ').items():
    plain = re.sub(r'\[[^]]*\]', '', t)                      # a letter in [ ] is not on the slip
    same = re.sub(r'[^\w]', '', plain).lower() + NULLS[k] == ''.join(D[k])
    ws = t.split(); h = sum('[' in x for x in ws); N += len(ws); M += h; bad |= not same
    print(k, 'reading agrees' if same else 'reading DIFFERS', f'{len(ws)} words, {h} holes')
print(f'all: {N} words, {M} holes, {(N - M) / N:.3f}')
sys.exit(bad)
