"""python3 scripts/decode.py : words.tsv with the rule of key.tsv -> decryption.txt (nothing corrected) and COUNTS.json."""
import json, pathlib
H = pathlib.Path(__file__).resolve().parent.parent
A = 'abcdefghiklmnopqrstuwxyz'
def letters(setting, nums):
    return ''.join(A[(A.index(setting) + (int(n) - 28)//3) % 24] if int(n) < 100 else f'<{n}>' for n in nums.split())
rows = [l.split('\t') for l in (H/'words.tsv').read_text(encoding='utf-8').split('\n')[1:] if l]
out, c = ['# doc | line | setting | numbers | the rule gives | reading | grade'], {}
for doc, line, s, nums, reading, grade, note in rows:  # note "-" = none
    out.append(' | '.join((doc, line, s or '-', nums, letters(s, nums) if s else '<code>' if len(nums) < 5 else '?', reading or '[...]', grade)))
    c.setdefault(doc, {'cipher_words': 0, 'sure': 0, 'probable': 0, 'hole': 0}); c[doc]['cipher_words'] += 1; c[doc][grade] += 1
(H/'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
(H/'COUNTS.json').write_text(json.dumps(c, indent=1) + '\n', encoding='utf-8'); print(c)
