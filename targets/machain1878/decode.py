"""Per-word Vigenere with period 5 on a Spanish alphabet of 29 signs (key.json). Standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with it"""
import json, pathlib, sys
H = pathlib.Path(__file__).resolve().parent
K = json.loads((H / 'key.json').read_text(encoding='utf-8'))
A, S = K['alphabet'], K['shifts']
out, words, signs = ['# Output of the key, not corrected.'], 0, 0
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if not l.strip() or l.startswith('#'): continue
    run, place, c = l.split('\t')
    ws = [w.lower().split() for w in c.split(' / ')]
    words += len(ws); signs += sum(map(len, ws))
    out.append(run + '\t' + ' '.join(''.join(A[(A.index(x) - S[i % 5]) % 29] for i, x in enumerate(w)) for w in ws))
text, f = '\n'.join(out) + '\n', H / 'decryption.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == text
    print('same' if ok else 'DIFFERS', '|', words, 'words,', signs, 'signs'); sys.exit(not ok)
f.write_text(text, encoding='utf-8', newline='\n')
