"""Apply key.json to transcription.tsv and write decryption.txt (unedited key output).
A dot is a pair outside the table; ··· a group that is not six figures as written;
+ the filler of a group ending in 3333."""
import json,csv,pathlib
D=pathlib.Path(__file__).resolve().parent
K=json.load(open(D/'key.json',encoding='utf8'))['pairs']
out=[];seg=None;line=[]
for r in csv.DictReader(open(D/'transcription.tsv',encoding='utf8'),delimiter='\t'):
    if (r['doc'],r['segment'])!=seg:
        if line: out.append(''.join(line))
        out.append('# %s | %s'%(r['doc'],r['segment'])); seg=(r['doc'],r['segment']); line=[]
    g=r['group']
    if not (g.isdigit() and len(g)==6 and r['additive']): line.append('···'); continue
    if g.endswith('3333'): line.append(K.get('%02d'%(int(g[:2])-int(r['additive'][:2])),'·')+'+'); continue
    s='%06d'%((int(g)-int(r['additive']))%10**6)
    line.append(''.join(K.get(s[i:i+2],'·') for i in (0,2,4)))
if line: out.append(''.join(line))
open(D/'decryption.txt','w',encoding='utf8',newline='\n').write('\n'.join(out)+'\n')
