"""Turn the text of latin7161_cipher.txt round, letter by letter, and compare it with reading.txt. usage: python decode.py [--write]
A word in [ ] in the reading is one the key does not give as it stands (a slip of the scribe). Writes decrypt.txt."""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
L = [l.split(': ', 1)[1].split() for l in (H/'latin7161_cipher.txt').read_text(encoding='utf8').split('\n') if l and l[0] != '#']
page = ''.join(''.join(l) for l in L).lower()
back = page[::-1]
R = (H/'reading.txt').read_text(encoding='utf8').split()
SLIP = {'[uoluntas]': 'uolupntas', '[amen]': 'ameno'}      # what the page gives, turned round
W, i = [], 0
for r in R:
    w = SLIP.get(r, r.lower()); assert back.startswith(w, i), (r, back[i:i+15]); W.append((w, r)); i += len(w)
assert i == len(back)
if __name__ == '__main__':
    print(f'{len(W)} words, {len(page)} letters, {len(set(page))} different, {sum("[" in r for _, r in W)} words with a slip')
    if '--write' in sys.argv:
        (H/'decrypt.txt').write_text('# latin7161_cipher.txt turned round, letter by letter; word division ours, nothing corrected.\n' + ' '.join(w for w, _ in W) + '\n', encoding='utf8', newline='\n')
