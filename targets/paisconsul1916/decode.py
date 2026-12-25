"""Apply key.tsv to transcription.txt. Python standard library only.

    python decode.py           writes decryption.txt
    python decode.py --check   makes it again and compares it, and compares it with reading.md

An entry a+b stands for a run of groups whose words cannot be divided between them."""
import re, sys, pathlib
H = pathlib.Path(__file__).resolve().parent
rd = lambda f: (H / f).read_text(encoding='utf-8')
KEY = dict(l.split('\t')[:2] for l in rd('key.tsv').splitlines()[1:])
G = [g for l in rd('transcription.txt').splitlines() if l and l[0] != '#' for g in l.split()]
out, i, own = [], 0, 0
while i < len(G):
    for n in range(min(4, len(G) - i), 0, -1):
        k = '+'.join(G[i:i + n])
        if k in KEY: out.append((k, KEY[k])); own += n == 1; i += n; break
    else: out.append((G[i], '<?>')); i += 1
txt = '# Output of the key, not corrected.\n' + ''.join(f'{a} = {b}\n' for a, b in out)
if '--check' not in sys.argv: (H / 'decryption.txt').write_text(txt, encoding='utf-8', newline='\n'); sys.exit()
norm = lambda s: re.sub(r'[^\w]', '', s.lower())
a = norm(''.join(b for _, b in out)); r = norm(''.join(l for l in rd('reading.md').splitlines() if l and l[0] != '#'))
words = [x for x in ' '.join(b for _, b in out).split() if norm(x)]
print(f'{len(G)} groups, {len(set(G))} different; {own} with a value of their own, {len(G) - own} in runs; {len(words)} words')
print('decryption', 'same' if rd('decryption.txt') == txt else 'DIFFERS', '; reading', 'agrees' if a == r else 'DIFFERS')
sys.exit(rd('decryption.txt') != txt or a != r)
