"""Put the letters of collation.tsv into the first copy; column order of key.json unchanged. Standard library only.
    python three_copies.py            write decryption_three_copies.txt
    python three_copies.py --check    compare with it
Two copies against one win. Where only two copies have a letter and they differ, the first copy is kept (or the hand
copy, if the first has none), never the letter that would give Russian."""
import json, pathlib, sys
H = pathlib.Path(__file__).resolve().parent
rd = lambda n: [l for l in (H / n).read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]
k = json.loads((H / 'key.json').read_text(encoding='utf-8'))['wire_block_for_each_plain_column_zero_based']
old = ''.join(''.join(l.split()) for l in rd('decryption.txt'))
order = sorted(range(len(old)), key=lambda i: (k[i % len(k)], i))
out = list(old)
for r in rd('collation.tsv')[1:]:
    place, first, _, _, taken = r.split('\t')[:5]
    assert old[order[int(place)]] == first, r
    out[order[int(place)]] = taken
out = ''.join(out)
text = '# Output of key.json from the three copies, not corrected. ? = open in all copies.\n' + '\n'.join(out[i:i + len(k)] for i in range(0, len(out), len(k))) + '\n'
f = H / 'decryption_three_copies.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == text; print('same' if ok else 'DIFFERS', '| open', out.count('?')); sys.exit(not ok)
f.write_text(text, encoding='utf-8', newline='\n')
