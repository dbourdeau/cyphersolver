"""Apply key.json to the signs of words.tsv; writes decryption.txt (unedited output). u and v are one sign, 66 is w."""
import json, pathlib
H = pathlib.Path(__file__).resolve().parent
K = json.loads((H / 'key.json').read_text(encoding='utf-8'))['key']
out, sure, n = [], 0, 0
for line in (H / 'words.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    folio, _, signs, reading, grade, _ = line.split('\t')
    got = ''.join(K.get(s, s.lower()) for s in signs.replace('6 6', 'w').split())
    out.append(f'{folio}\t{got}'); n += 1; sure += grade == 'sure'
    if grade == 'sure': assert got.replace('v', 'u') == reading.replace('v', 'u'), (got, reading)
(H / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
print(sure, 'sure of', n)
