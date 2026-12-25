"""Apply key.tsv to transcription.txt, sign by sign, nothing corrected. Python standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with the filed output; count words and signs
transcription.txt: lines "place<TAB>words"; words apart by spaces, signs apart by dots. {a b} is clear text, not counted.
"?" is a damaged sign."""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
KEY = dict(r.split('\t')[:2] for r in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if r.strip())
out, W, S, T = [], 0, 0, set()
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if not l.strip() or l.startswith('#'): continue
    place, body = l.split('\t', 1)
    line, clear = [], False
    for w in body.split():
        if w.startswith('{'): clear = True
        if clear:
            line.append(w)
            if w.endswith('}'): clear = False
            continue
        t = w.split('.'); W += 1; S += len(t); T |= set(t)
        line.append(''.join('?' if x == '?' else KEY[x.rstrip('?')].upper() for x in t))
    out.append(place + '\t' + ' '.join(line))
text = '# Output of the key, not corrected. { } is clear text.\n' + '\n'.join(out) + '\n'
f = H / 'decryption.txt'
if '--check' in sys.argv:
    same = f.read_text(encoding='utf-8') == text
    print('decryption.txt', 'same' if same else 'DIFFERS', '|', W, 'cipher words,', S, 'signs,', len(T), 'different')
    sys.exit(not same)
f.write_text(text, encoding='utf-8', newline='\n')
