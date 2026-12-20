"""checks_k2.py: turn the blind single-group reads (settle/LOOKS_k2_read.tsv) into reading/CHECKS_k2.tsv under rule 6 of
settle/RULE.md: value = transcribed -> slip; value = a one-digit alternative the count listed -> misread (that value);
braces holding only the transcribed value and listed alternatives -> slip, note 'undecided'; anything else -> other."""
import csv
from pathlib import Path
H = Path(__file__).resolve().parent.parent
looks = []
for l in open(H/'count/LOOK_k2_after.txt'):
    _, p, run, gi, tok, word, alt = l.strip().split()
    looks.append((p, run, gi, tok, word, alt))
ids = list(csv.DictReader(open(H/'settle/LOOKS_k2.tsv'), delimiter='\t'))
reads = {r['id']: r for r in csv.DictReader(open(H/'settle/LOOKS_k2_read.tsv'), delimiter='\t')}
keyorder = []
for x in looks:
    if x[:3] not in keyorder: keyorder.append(x[:3])
out = open(H/'reading/CHECKS_k2.tsv', 'w'); out.write('page\trun\tgroup\tverdict\tvalue\tlook_id\tread\tconfidence\tword\tnote\n')
tally = {}
for k, (p, run, gi) in enumerate(keyorder):
    lid = ids[k]['id']; assert ids[k]['page'] == p; r = reads[lid]
    tok = [x[3] for x in looks if x[:3] == (p, run, gi)][0]; alts = [x[5] for x in looks if x[:3] == (p, run, gi)]
    word = [x[4] for x in looks if x[:3] == (p, run, gi)][0]
    v = r['value'].strip(); o = v[1:-1].split('|') if v.startswith('{') else [v]
    if len(o) == 1 and o[0] == tok: verdict, val, note = 'slip', '', 'written as transcribed'
    elif len(o) == 1 and o[0] in alts: verdict, val, note = 'misread', o[0], 'written as the one-digit alternative'
    elif len(o) > 1 and tok in o and all(x == tok or x in alts for x in o): verdict, val, note = 'slip', '', 'undecided between the transcribed value and the alternative'
    else: verdict, val, note = 'other', '', 'the ink shows neither the transcribed value alone nor the alternative'
    key = verdict + ('-undecided' if 'undecided' in note else ''); tally[key] = tally.get(key, 0) + 1
    out.write(f"{p}\t{run}\t{gi}\t{verdict}\t{val}\t{lid}\t{v}\t{r['confidence']}\t{word}\t{note}\n")
print(tally)
