"""Look up every fraction of transcription.txt in key.tsv and compare with the enciphered words.   python verify.py"""
import pathlib, re
H = pathlib.Path(__file__).resolve().parent
key = {}
for l in (H/'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    p, n, t = l.split('\t'); key[p, int(n)] = [c for c in t.lower() if c.isalpha()]
WORDS = {'2': 'ред р б в з', '5': 'руан орлеан', '15': 'накл пос', '18': 'квитанц склад изд з в ал', '21': 'аліенов бердянск арест душ', '28': 'маяк двѣнадц ф'}
total = 0
for part in re.split(r'(?m)^## ', (H/'transcription.txt').read_text(encoding='utf-8'))[1:]:
    n, p = re.match(r'№ (\d+), image \d+, page (\d+)', part).groups()
    lines = [m[1] for m in re.finditer(r'(?m)^\d\d  (.*)$', part)]
    nums = [x for l in lines for x in re.findall(r'(?<!\S)(\d+/\d+)\??(?=[ .,]|$)', l)]
    got = ''.join(key[p, int(a)][int(b)-1] for a, b in (x.split('/') for x in nums))
    assert got == WORDS[n].replace(' ', ''), (n, got)
    total += len(nums); print(f'No. {n}: page {p}, {len(nums)} fractions, {WORDS[n]}')
print(total, 'fractions,', sum(len(w.split()) for w in WORDS.values()), 'words')
