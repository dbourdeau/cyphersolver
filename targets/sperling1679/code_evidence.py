"""Evidence for the codes the readings use that occur on none of the glossed leaves sent (round 31).
Writes code_evidence.tsv: code, key value, the glossed codes on either side with their values, whether the value
sits between them in alphabetical order, the letters and words that use the code, and an evidence grade:
  several  - used in two or more letters with the same value in sense (stronger)
  once     - used in one letter only (value fitted to the text it is counted on)
Run from the repository root: python targets/sperling1679/code_evidence.py"""
import re, pathlib, collections
H = pathlib.Path(__file__).resolve().parent
R = H / 'contributor_kvant' / 'r29_2026-12-09'
key = {}
for l in open(R / 'key_sperling1679_v2.tsv', encoding='utf8'):
    p = l.rstrip('\n').split('\t')
    if p[0] != 'code': key[p[0]] = p[1]
glossed = set()
for f in ('sperling3_glossed_A.tsv', 'sperling3_glossed_B.tsv', 'sperling3_glossed2_A.tsv', 'sperling3_glossed2_B.tsv'):
    for l in list(open(R / f, encoding='utf8'))[1:]:
        p = l.rstrip('\n').split('\t')
        body = p[2] if f.startswith('sperling3_glossed_') else p[1]
        body = re.sub(r'\[[A-Z]+:[^\]]*\]', ' ', body)
        glossed.update(t for t in re.split(r'[.\s]+', body) if t.isdigit())
use = collections.defaultdict(list)
for d in ('5871', '5872', '5873', '5891', '5973', '5974'):
    for l in list(open(R / f'reading_{d}.tsv', encoding='utf8'))[1:]:
        p = l.rstrip('\n').split('\t')
        for g in p[4].split():
            if g.isdigit() and g not in glossed:
                use[g].append((d, p[3], p[6]))
gl = sorted(int(c) for c in glossed if c in key)
def norm(v): return v.lower().replace('å', '{').replace('ä', '|').replace('ö', '}')
out = ['code\tvalue\tglossed_below\tglossed_above\tin_order\tletters\tuses\tgrade\twords']
for c in sorted(use, key=int):
    n = int(c)
    lo = max((g for g in gl if g < n), default=None); hi = min((g for g in gl if g > n), default=None)
    v = key.get(c, '?')
    order = 'n/a' if not v.isalpha() else ('yes' if (lo is None or norm(key[str(lo)]) <= norm(v)) and (hi is None or norm(v) <= norm(key[str(hi)])) else 'no')
    letters = sorted({u[0] for u in use[c]})
    grade = 'several' if len(letters) > 1 else 'once'
    words = '; '.join(f'{u[0]} {u[1]} ({u[2]})' for u in use[c])
    out.append(f'{c}\t{v}\t{lo}={key.get(str(lo))}\t{hi}={key.get(str(hi))}\t{order}\t{",".join(letters)}\t{len(use[c])}\t{grade}\t{words}')
(H / 'code_evidence.tsv').write_text('\n'.join(out) + '\n', encoding='utf8')
print(len(use), 'codes;', sum(1 for l in out[1:] if '\tseveral\t' in l), 'in several letters;',
      sum(1 for l in out[1:] if '\tno\t' in l), 'out of alphabetical order')
