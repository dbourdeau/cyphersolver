"""Single columnar transposition: key.txt applied to transcription.txt, nothing corrected. Standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with it, count the words of reading.md, random column orders"""
import pathlib, random, re, sys
H = pathlib.Path(__file__).resolve().parent
get = lambda n: ''.join(l for l in (H / n).read_text(encoding='utf-8').splitlines() if l[:1] != '#').replace(' ', '')
CT, KEY = get('transcription.txt'), get('key.txt')
def decrypt(order):
    w = len(order); rows, extra = divmod(len(CT), w); cols, k = {}, 0
    for c in order:
        n = rows + (c < extra); cols[c] = CT[k:k + n]; k += n
    return ''.join(cols[c][r] for r in range(rows + 1) for c in range(w) if r < len(cols[c]))
order = sorted(range(len(KEY)), key=lambda i: (KEY[i], i))
p = decrypt(order)
text = '# Output of the key, not corrected, in rows of 16.\n' + '\n'.join(p[i:i + 16] for i in range(0, len(p), 16)) + '\n'
f = H / 'decryption.txt'
if '--check' not in sys.argv:
    f.write_text(text, encoding='utf-8', newline='\n'); sys.exit()
same = f.read_text(encoding='utf-8') == text
print('decryption.txt', 'same' if same else 'DIFFERS')
words = re.search(r'^text: (.*)$', (H / 'reading.md').read_text(encoding='utf-8'), re.M)[1].split()
i, bad, wrong = 0, [], 0
for x in words:
    x = re.sub('[^A-Z]', '', x.upper()); g = p[i:i + len(x)]; i += len(x)
    wrong += sum(a != b for a, b in zip(x, g))
    if x != g: bad.append(f'{x} (key: {g})')
assert i == len(p)
print(f'{len(p) - wrong} of {len(p)} letters; {len(words) - len(bad)} of {len(words)} words by the key alone; not: {", ".join(bad)}')
look = 'MOST DAMNING FOUND SENT PAPERS TODAY BRIGADE'.split()
hits = lambda t: sum(x in t for x in look)
rng = random.Random(1); r = []
for _ in range(20000): o = order[:]; rng.shuffle(o); r.append(hits(decrypt(o)))
print(f'seven words looked for: {hits(p)} with the key, at most {max(r)} with 20,000 random orders of the 16 columns')
sys.exit(not same)
