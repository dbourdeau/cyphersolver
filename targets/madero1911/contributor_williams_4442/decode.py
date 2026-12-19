"""Decode the 4442 excerpt with the Bonilla Gobernadores sheet (v19) of this target. Run from the repository root:
python targets/madero1911/contributor_williams_4442/decode.py
Adapted from the snippet in issue #2530 (willwilliams111); stdlib only. A pair of letters is looked up in the table, a
letter that does not start a valid pair is written '?' and the next letter is tried (so a bare O gives '?')."""
import csv
KEY = 'targets/madero1911/contributor_yoon_7104_7107_7108/key_v19_bonilla_gobernadores.tsv'
v19 = {r['pair'].upper(): r['plain'] for r in csv.DictReader(open(KEY, encoding='utf-8'), delimiter='\t')}

def dec(s, key):
    out, i = '', 0
    while i < len(s):
        if s[i:i + 2] in key:
            out += key[s[i:i + 2]]; i += 2
        else:
            out += '?'; i += 1
    return out

for g in ['HRFMTI', 'TLKMFA', 'PRTISOPR', 'OTOHRFM', 'PMFMHAPO']:
    print(g, dec(g, v19))
