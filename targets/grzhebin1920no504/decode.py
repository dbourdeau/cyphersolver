"""Put the letters of wire.txt back in rows with the column order of key.json. Standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with it, and compare wire.txt with transcription.txt"""
import json, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
rd = lambda n: ''.join(re.sub(r'\s', '', l) for l in (H / n).read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
k = json.loads((H / 'key.json').read_text(encoding='utf-8'))['wire_block_for_each_plain_column_zero_based']
s, w = rd('wire.txt'), len(k)
grid = [''] * len(s)
for i, c in zip(sorted(range(len(s)), key=lambda i: (k[i % w], i)), s): grid[i] = c
grid = ''.join(grid)
text = '# Output of the key, not corrected. ? = a letter missing in the reception.\n' + '\n'.join(grid[i:i + w] for i in range(0, len(s), w)) + '\n'
f = H / 'decryption.txt'
if '--check' in sys.argv:
    sent = re.sub(r'\{.*?\}', '', rd('transcription.txt'))
    ok = f.read_text(encoding='utf-8') == text and sent == s.replace('?', '')
    print('same' if ok else 'DIFFERS', '|', len(s), 'places,', s.count('?'), 'missing'); sys.exit(not ok)
f.write_text(text, encoding='utf-8', newline='\n')
