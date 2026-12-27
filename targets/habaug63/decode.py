"""Applies key.tsv, unchanged, to transcription.txt. Words are separated by two spaces."""
import os
H=os.path.dirname(os.path.abspath(__file__))
K={l.split('\t')[0]:l.split('\t')[1] for l in open(H+'/key.tsv',encoding='utf-8').read().splitlines()[1:]}
n=set();t=0;pairs=[]
out=[]
for l in open(H+'/transcription.txt',encoding='utf-8'):
    l=l.rstrip('\n')
    if not l or l[0]=='#': continue
    lab,body=l.split(' ',1);ws=[]
    for w in body.split('  '):
        s=''
        for u in w.split():
            if u=="M'": s+='M';continue
            s+=K[u];pairs.append((u,K[u]));n.add(u);t+=1
        ws.append(s)
    out.append(lab+' '+' '.join(ws))
open(H+'/decryption.txt','w',encoding='utf-8').write('# output of decode.py: key.tsv applied to transcription.txt, unedited\n'+'\n'.join(out)+'\n')
open(H+'/validation.tsv','w',encoding='utf-8').write('# source: transcription.txt with key.tsv\n# note: uncorrected key output; Latin and German words together\n'+''.join(f'{a}\t{b}\n' for a,b in pairs))
print('\n'.join(out));print(t,'signs;',len(n),'kinds;',sum(len(o.split())-1 for o in out),'words')
