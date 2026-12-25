"""Apply key.tsv to transcription.txt, nothing corrected. Python standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with it, and count"""
import collections, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
KEY = {r.split('\t')[0]: r.split('\t')[1].split('/')[0] for r in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]}
W = [l.split('\t') for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#')]
val = lambda w: ''.join(c if c.islower() else KEY[c] if c in "~'" else KEY[c].upper() for c in w)
text = '# Output of the key, not corrected. Small letters stand in clear.\n' + '\n'.join(f'{n}\t{l}\t{val(w)}\t{s}' for n, l, w, s in W) + '\n'
f = H / 'decryption.txt'
if '--check' in sys.argv:
    same = f.read_text(encoding='utf-8') == text
    c = collections.Counter(s for *_, s in W); total = c['read'] + c['doubtful'] + c['not read']
    signs = [x for *_, w, s in W if s != 'struck' for x in re.findall('[A-Z]', w)]
    print('decryption.txt', 'same' if same else 'DIFFERS', '|', total, 'words,', c['read'], 'read,', dict(c), len(signs), 'letters,', len(set(signs)), 'different')
    sys.exit(not same)
f.write_text(text, encoding='utf-8', newline='\n')
