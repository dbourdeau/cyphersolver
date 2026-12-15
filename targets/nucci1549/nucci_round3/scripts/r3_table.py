"""Make the round-3 frozen table from the build output (Claude Opus 5.5, 28 Nov 2026).
- Undotted symbols: the majority vote of scripts/r3_build.py (at least 2 votes), unchanged.
- Dot-above symbols: the EM votes are dropped (they come from forced one-letter alignments). Only hand-settled word signs are kept:
    4^ = che       (build pages, many cases; as in round 2)
    6^ = title V.S. / S. Ex. / V. Ecc.a (1150r, 130r; as in round 2)
    4^ followed by 5 = per (two-symbol sign; 14 of 16 cases in the build alignment are 'per', incl. the syllable of 'persone';
                     the other 2 are 'che per', where the plain 'che' has no figure). This settles round 2's open 'che + per' groups.
  Every other dotted symbol (0^ 2^ 5^ 7^ 9^ 11^ 17^ 30^ 31^ 33^ 35^ 84^ ...) is unknown ('?'). Round 2 had 7^ = o; that is dropped.
- A lone 5 stays 'per' (vote)."""
import json,os
R3=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
b=json.load(open(os.path.join(R3,'table_r3_built.json')))
t={k:v for k,v in b['table'].items() if '^' not in k}
t['4^']='CHE'; t['6^']='VS'
json.dump({'tokenising':b['tokenising'],'pair_rules':{'4^ 5':'PER'},'table':t,
           'note':'round 3, see scripts/r3_table.py; votes in table_r3_built.json'},open(os.path.join(R3,'table_r3_frozen.json'),'w'),indent=1,sort_keys=True)
print(len(t),'symbols')
