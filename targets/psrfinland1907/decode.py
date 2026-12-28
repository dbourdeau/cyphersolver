"""Fraction cipher with a keyword: python decode.py writes decryption.txt; --check compares it and counts words.tsv. Standard library only."""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
A = 'абвгдежзиклмнопрстуфхцчшщыюя'
K = [l.split('\t')[1] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines() if l[:1].isdigit()]
out, letters, n = '# Output of the key, nothing corrected. [ ] = clear writing or a note.\n', '', 0
def one(m):
    global letters, n
    c = A[A.index(K[int(m[1]) - 1]) + int(m[2]) - 1]; letters += c; n += 1
    return c
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l[:2] == '##': out += l + '\n'
    if not re.match(r'L\d\d:', l): continue
    parts = re.split(r'(\[[^]]*\])', l[5:])
    out += l[:5] + ''.join(p if p[:1] == '[' else re.sub(r'(?<=[а-я]) (?=[а-я])', '', re.sub(r'(\d+)/(\d+)', one, p)) for p in parts) + '\n'
f = H / 'decryption.txt'
if '--check' not in sys.argv: f.write_text(out, encoding='utf-8', newline='\n'); sys.exit()
W = [l.split('\t') for l in (H / 'words.tsv').read_text(encoding='utf-8').splitlines()[1:]]
assert ''.join(k for _, k, s in W if s != 'not read') == letters, 'words.tsv does not follow the cipher'
print('decryption.txt', 'same' if f.read_text(encoding='utf-8') == out else 'DIFFERS')
print(n, 'fractions;', sum(s == 'read' for *_, s in W), 'of', len(W), 'words straight from the key')
