"""python3 targets/kopp1920no554/second_transcription/compare.py : compare reader.txt (one blind AI reading of the scan)
with ciphertext.txt letter by letter, and count what the five overtyped letters in settled.tsv would change."""
import csv, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
T = HERE.parent


def table(p):
    with open(p, encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def cells(g):
    return [set(m.group(1) or m.group(2)) for m in re.finditer(r'\[(\w+)\]\??|(\w)\??', g)]


ours = (T / 'ciphertext.txt').read_text(encoding='utf-8').split()
theirs = (HERE / 'reader.txt').read_text(encoding='utf-8').split()
assert len(ours) == len(theirs) == 195
same = choice = other = skipped = 0
for i, (a, b) in enumerate(zip(ours, theirs), 1):
    c = cells(b)
    c = c[1:] if i == 195 else c            # the reader marks a blank before the last, four-letter group
    if len(c) != len(a):
        skipped += len(a)
        continue
    for x, s in zip(a, c):
        if '?' == x or '_' in s:
            skipped += 1
        elif s == {x}:
            same += 1
        elif x in s:
            choice += 1
        else:
            other += 1
print(f"{same} letters the same, {choice} overtyped letters where the reader offers ours among two, {other} different, "
      f"{skipped} not comparable (unread mark or blank on either side)")
res = table(T / 'evidence/restorations.tsv')
ok = {(r['group'], r['letter']): r for r in table(HERE / 'settled.tsv')}
pos = set()
for r in res:
    k = (r['cipher_group'], r['letter_in_group'])
    if k in ok:
        assert ok[k]['needed'] == r['restored'] and r['restored'] in ok[k]['reader']
        pos.add(int(r['position']))
assert len(pos) == len(ok)
rows = [r for r in table(T / 'evidence/reading.tsv')]
lex = [r for r in rows if r['status'] in 'LRU']
lit = sum(r['status'] == 'L' for r in lex)
gain = []
for r in lex:
    ch = {int(x['position']) for x in res if int(r['start']) <= int(x['position']) <= int(r['end'])}
    if r['status'] == 'R' and ch and ch <= pos:
        gain.append(r['reading'])
print(f"published {lit} of {len(lex)} words; with the {len(pos)} overtyped letters {lit + len(gain)} "
      f"({(lit + len(gain)) / len(lex):.3f}): {', '.join(gain)}")
