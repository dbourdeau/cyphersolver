"""Apply key.json to transcription.tsv and write decryption.txt (unedited key output).
A dot is a pair outside the table; ··· a group that is not six figures as written.
rules.tsv (if present) names groups read by another rule, and the additive used where it differs:
  one letter         a group ending in 3333: the first pair less the first two figures of the additive; 3333 is filler
  two letters        a group ending in 33: the first four figures less the first four of the additive; 33 is filler
  last pair alone    the first four figures and the last pair are taken off separately (no borrow between them)
A filler is shown as |."""
import json,csv,pathlib
D=pathlib.Path(__file__).resolve().parent
K=json.load(open(D/'key.json',encoding='utf8'))['pairs']
R={}
if (D/'rules.tsv').exists():
    for r in csv.DictReader(open(D/'rules.tsv',encoding='utf8'),delimiter='\t'): R[(r['doc'],r['segment'],r['n'])]=r
L=lambda s:''.join(K.get(s[i:i+2],'·') for i in range(0,len(s),2))
out=[];seg=None;line=[]
for r in csv.DictReader(open(D/'transcription.tsv',encoding='utf8'),delimiter='\t'):
    if (r['doc'],r['segment'])!=seg:
        if line: out.append(''.join(line))
        out.append('# %s | %s'%(r['doc'],r['segment'])); seg=(r['doc'],r['segment']); line=[]
    g=r['group']; x=R.get((r['doc'],r['segment'],r['n'])); a=(x and x['additive']) or r['additive']
    if not (g.isdigit() and len(g)==6 and a): line.append('···'); continue
    if x and x['rule']=='one letter': line.append(L('%02d'%((int(g[:2])-int(a[:2]))%100))+'|'); continue
    if x and x['rule']=='two letters': line.append(L('%04d'%((int(g[:4])-int(a[:4]))%10**4))+'|'); continue
    if x and x['rule']=='last pair alone': line.append(L('%04d'%((int(g[:4])-int(a[:4]))%10**4))+L('%02d'%((int(g[4:])-int(a[4:]))%100))); continue
    line.append(L('%06d'%((int(g)-int(a))%10**6)))
if line: out.append(''.join(line))
open(D/'decryption.txt','w',encoding='utf8',newline='\n').write('\n'.join(out)+'\n')
