"""The letters of reading.md must be the letters of decode.txt (u/v, accents, capitals and punctuation aside)."""
import difflib, re
from pathlib import Path
H = Path(__file__).resolve().parent


def norm(s):
    return re.sub(r'[^a-z]', '', s.lower().replace('v', 'u').replace('è', 'e'))


r = (H / 'reading.md').read_text(encoding='utf-8').split('## Reading', 1)[1].split('## In clear')[0]
r = norm(re.sub(r'\b[MDCLXVI]+ᴹ\s*scuti', '', r).replace('Summa', ''))
d = re.sub(r'\{[^}]*\}', '', re.sub(r'^[ARV]\d+: ', '', (H / 'decode.txt').read_text(encoding='utf-8'), flags=re.M))
d = norm(d)
diff = [(op, d[max(0, i - 12):j], r[p:q]) for op, i, j, p, q in difflib.SequenceMatcher(None, d, r, autojunk=False).get_opcodes() if op != 'equal']
print(f'{len(d)} letters in the decode, {len(r)} in the reading, differences: {len(diff)}')
for x in diff:
    print(x)
raise SystemExit(bool(diff))
