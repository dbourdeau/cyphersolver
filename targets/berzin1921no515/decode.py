"""SOLNZE C3: the last two figures of each group give a letter. Standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with it"""
import json, pathlib, sys
H = pathlib.Path(__file__).resolve().parent
M = json.loads((H / 'key.json').read_text(encoding='utf-8'))['map']
g = ' '.join(l for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#')).split()
assert g[-2:] == ['3399', '33']
text = ''.join(M[x[2:]] for x in g[:-2])
out, f = '# Output of the key, not corrected. The first five and the last five letters are padding.\n' + text + '\n', H / 'decryption.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == out
    print('same' if ok else 'DIFFERS', len(text), 'groups'); sys.exit(not ok)
f.write_text(out, encoding='utf-8', newline='\n')
