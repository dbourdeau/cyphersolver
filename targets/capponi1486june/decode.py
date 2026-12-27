"""Put the values of key.tsv in the place of the signs. Standard library only.
    python decode.py            write decryption-doc14.txt and decryption-doc4.txt
    python decode.py --check    compare with them"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
K = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])
bad = 0
for d in ('doc14', 'doc4'):
    out, n, m = ['# Output of the key, not corrected. <x> = a sign without a value; [ ] = clear words.'], 0, 0
    for l in (H / f'transcription-{d}.txt').read_text(encoding='utf-8').splitlines():
        if not l.strip() or l.startswith('#'): continue
        a, s = l.split('\t'); o = ''
        for x in re.findall(r'\[[^\]]*\]|\S+', s):
            if x[0] == '[': o += x; continue
            n += 1; m += x in K; o += K.get(x, '<' + x + '>')
        out.append(a + '\t' + o)
    text, f = '\n'.join(out) + '\n', H / f'decryption-{d}.txt'
    if '--check' in sys.argv:
        ok = f.read_text(encoding='utf-8') == text; bad |= not ok
        print(d, 'same' if ok else 'DIFFERS', m, 'of', n, 'signs have a value')
    else: f.write_text(text, encoding='utf-8', newline='\n')
sys.exit(bad)
