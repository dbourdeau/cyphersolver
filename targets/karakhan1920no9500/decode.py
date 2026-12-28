"""SLEZA, 25 November 1920: columnar transposition on Russian Morse letters. Standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with decryption.txt"""
import json, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
K = json.loads((H / 'key.json').read_text(encoding='utf-8'))
t = ''.join(l for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#')).replace(' ', '')
c = [K['letters'].get(x, '?') for x in re.findall('ch|.', t)]
W, n, p, grid = K['width'], len(c), 0, {}
for col in K['columns_in_order_sent']:
    for r in range((n - col + W - 1) // W):
        grid[r * W + col] = c[p]; p += 1
s = ''.join(grid[i] for i in range(n))
text = '# Output of the key, 16 letters a row, nothing corrected.\n' + '\n'.join(s[i:i + W] for i in range(0, n, W)) + '\n'
f = H / 'decryption.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == text
    print('same' if ok else 'DIFFERS', n, 'letters'); sys.exit(not ok)
f.write_text(text, encoding='utf-8', newline='\n')
