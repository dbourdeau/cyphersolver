"""Output of the folder's key on the letter of October 1676, and the strict count. From the repository root:

    python3 targets/beuningen1676/letter_1676-10-30/check.py

Key: ../letters1674/check.py key() (all published tables), then key_additions.tsv. proposals.tsv is not used.
A group counts only if the figures as written give the whole word. Writes decryption.txt and count_output.txt."""
import csv, importlib.util, re
from pathlib import Path
H = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('c74', H.parent / 'letters1674' / 'check.py')
c74 = importlib.util.module_from_spec(spec); spec.loader.exec_module(c74)
SLIP = {'{76,25,10,75,9,56,57,10}': 'querelle'}      # 75 is p; r (78-81) is wanted
key = c74.key()
new = {r['code']: r['reading'] for r in csv.DictReader((l for l in open(H / 'key_additions.tsv', encoding='utf-8') if l[0] != '#'), delimiter='\t')}
assert not set(new) & set(key['C'])
key['C'].update(new)
n = pub = add = doubt = 0
slips, none, out = [], [], ['# Unedited output of the key (check.py). <...> spelled word; [code] a code without a value; clear words as written.']
for l in open(H / 'transcription.txt', encoding='utf-8'):
    if l[0] == '#' or not l.strip():
        continue
    lab, rest = re.sub(r'\s# .*', '', l.rstrip('\n')).split(' ', 1)
    line = []
    for m in re.finditer(c74.TOKEN.pattern + r'|\?', rest):
        t = m[0]
        if t == '?':
            doubt += 1; continue
        if t[0] == '~':
            line.append(t[1:-1]); continue
        n += 1
        v = c74.decode(t, key)
        line.append(f'<{v}>' if t[0] == '{' else v.upper() or f'[{t}]')
        if t in SLIP: slips.append(f'{v} for {SLIP[t]}')
        elif not v or '_' in v: none.append(t)
        elif t.split('^')[0] in new: add += 1
        else: pub += 1
    out.append(lab + ' ' + ' '.join(line))
(H / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
r = pub + add
txt = f'''cipher words {n}
given whole by the key as published: {pub}; by the two added codes: {add}; together {r} of {n} ({r/n:.3f})
one wrong figure: {', '.join(slips)}; with it {r+len(slips)} of {n} ({(r+len(slips))/n:.3f})
no value in the key: {', '.join(none)}
of the words read, {doubt} have a figure that is doubtful on the image
if the proposal for v495 were accepted: {r+len(slips)+sum(x.startswith('v495') for x in none)} of {n}
'''
(H / 'count_output.txt').write_text(txt, encoding='utf-8'); print(txt, end='')
