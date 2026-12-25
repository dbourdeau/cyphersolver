"""Apply key.tsv to transcription.txt, nothing corrected. Python standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with it, and count"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
KEY = dict(r.split('\t')[:2] for r in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])
R = [(l.split('\t') + ['', ''])[:3] for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#')]
S = []
def val(w):
    o = ''
    for m in re.finditer(r"([1-9]['\"]?)|([A-Za-z])", re.sub('[()]', '', w)):
        if m[1]: S.append(m[1]); o += KEY[m[1]].upper()
        else: o += m[2].lower()
    return o
text = '# Output of the key, not corrected. Small letters stand in clear.\n' + '\n'.join('\t'.join((l, val(w), s)).rstrip() for l, w, s in R) + '\n'
f = H / 'decryption.txt'
if '--check' in sys.argv:
    same = f.read_text(encoding='utf-8') == text
    print('decryption.txt', 'same' if same else 'DIFFERS', '|', sum(not s for *_, s in R), 'words,', len(S), 'signs,', len(set(S)), 'different')
    sys.exit(not same)
f.write_text(text, encoding='utf-8', newline='\n')
