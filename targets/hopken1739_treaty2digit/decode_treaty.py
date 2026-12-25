"""Apply key.tsv to transcription_treaty.txt (standard library only).
    python decode_treaty.py            write decryption_treaty.txt
    python decode_treaty.py --check    compare with it, and compare the letters of reading_treaty.md with it"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
rd = lambda n: (H / n).read_text(encoding='utf-8')
KEY = dict(l.split()[:2] for l in rd('key.tsv').splitlines() if l[:1].isdigit())
n = 0
def dec(b):
    global n
    s = re.sub(r'/\d\.\s*', '', b).replace('[clear: 1739]', '[1739]')
    n += len(re.findall(r'(?<!\d)\d\d(?!\d)', s))
    s = re.sub(r'(?<!\d)(\d\d)(?!\d)', lambda m: KEY.get(m[1], '?'), s)
    return re.sub(r'(?<=[A-Z}{?]) (?=[A-Z{}?])', '', s)
L = [l.split('\t') for l in rd('transcription_treaty.txt').splitlines() if not l.startswith('#')]
text = '# Output of key.tsv on transcription_treaty.txt, not corrected; the cipher has no word breaks (decode_treaty.py).\n' + ''.join(f'{a}\t{dec(b)}\n' for a, b in L)
if '--check' in sys.argv:
    same = rd('decryption_treaty.txt') == text
    letters = lambda s: re.sub('[^A-Z]', '', s.upper().replace('J', 'I').replace('V', 'U'))
    r = rd('reading_treaty.md').split('## Text')[1].split('## Slips')[0]
    r = re.sub(r'\[[^\]]*\]', '', r)
    print(n, 'groups; decryption', 'same' if same else 'DIFFERS', '; reading', 'has the same letters' if letters(r) == letters(''.join(l.split('\t')[1] for l in text.splitlines()[1:])) else 'DIFFERS')
    sys.exit(not same)
(H / 'decryption_treaty.txt').write_text(text, encoding='utf-8', newline='\n')
