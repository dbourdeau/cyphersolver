"""settle_apply.py : build the settled transcription from B1 (base) + the 69 decisions taken on enlarged crops
(settle/SETTLEMENT.md gives the reason for each). Writes letter/settled.txt."""
import json, csv, difflib
D = {0:'x^',1:'r 4',2:'{dot-dash}',3:'i',4:'a,',5:"c' t",6:'e',7:"c'",8:'d',9:"a'",10:'e',11:'e',12:'e^_',13:'a',
 14:"x'",15:'',16:'m~/',17:'- j',18:'c',19:'p 4',20:'t',21:'',22:'c',23:"c', n'",24:'i -',25:"4 n',",26:'x=',27:'t',
 28:"c',",29:"x'",30:'',31:"x'",32:'',33:"c',",34:'4',35:"x' 4",36:'c',37:'',38:'4',39:"x'",40:'',41:'4',42:"e'",43:'e,',
 44:'e',45:'t',46:'x~',47:'x=',48:'',49:'',50:'4',51:'t',52:'i -',53:"n',",54:'m" r 4',55:'',56:'i -',57:'.',58:'',
 59:"c' #",60:'4',61:"c' # c',",62:'4',63:'- j',64:'i',65:'t°',66:"c',",67:'e',68:"c' t"}
DOUBT = {12,13,45,46,53,64,65,68}
d = json.load(open('settle/normalized2.json'))
rows = list(csv.DictReader(open('settle/diffs2.tsv'), delimiter='\t'))
idx = {}
for n, r in enumerate(rows): idx.setdefault(r['strip'], []).append((int(r['B1_pos']), n))
out = {}
for k, v in d.items():
    a = [t[0] for t in v['B1']]; b = [t[0] for t in v['B2']]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False); res = []; pos = {p: n for p, n in idx.get(k, [])}
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal': res += a[i1:i2]
        else:
            n = pos[i1]; s = D[n]
            res += [t + ('?' if n in DOUBT and t else '') for t in s.split()]
    out[k] = res
# strip boundary R06_2/R06_3: the closing 'r'-like minim of R06_2 (read by B2 only, dropped above) and the opening 'n' of R06_3 are one m
assert out['R06_3'][0] == 'n'; out['R06_3'][0] = 'm'
with open('letter/settled.txt', 'w') as f:
    for k in d: f.write('%s: %s\n' % (k, ' '.join(out[k])))
print(sum(len(v) for v in out.values()))
