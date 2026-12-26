"""Fill the masks of the frozen projection from the third copy (wires/typed-385.txt); column order unchanged.
    python third_copy.py            write decryption_third_copy.txt
    python third_copy.py --check    compare with it
Lower case = a letter that comes from the third copy only. Letters read in the first copy are never changed."""
import difflib, json, pathlib, sys
H = pathlib.Path(__file__).resolve().parent
rd = lambda n: ''.join(''.join(l.split()) for l in (H / n).read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
k = json.loads((H / 'key.json').read_text(encoding='utf-8'))['wire_block_for_each_plain_column_zero_based']
old, third = rd('decryption.txt'), rd('wires/typed-385.txt').upper()
order = sorted(range(len(old)), key=lambda i: (k[i % len(k)], i))
wire = ''.join(old[i] for i in order)
new = list(wire)
for op, a, b, x, y in difflib.SequenceMatcher(None, wire.replace('?', '.'), third, autojunk=False).get_opcodes():
    if op == 'replace' and b - a == y - x:
        for i in range(b - a):
            if new[a + i] == '?': new[a + i] = third[x + i].lower()
out = [''] * len(old)
for i, c in zip(order, new): out[i] = c
out = ''.join(out)
text = '# Output of key.json with the masks filled from the third copy (lower case). ? = still open.\n' + '\n'.join(out[i:i + 93] for i in range(0, len(out), 93)) + '\n'
f = H / 'decryption_third_copy.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == text; print('same' if ok else 'DIFFERS', '| masks', old.count('?'), '->', out.count('?')); sys.exit(not ok)
f.write_text(text, encoding='utf-8', newline='\n')
