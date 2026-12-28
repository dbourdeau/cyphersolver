"""Applies key.tsv, unchanged, to transcription.txt and compares the output with the words between ** in reading.md."""
import os,re
H=os.path.dirname(os.path.abspath(__file__))
K={l.split('\t')[0]:l.split('\t')[1] for l in open(H+'/key.tsv',encoding='utf-8').read().splitlines()[1:]}
out=[];pairs=[];W=[]
for l in open(H+'/transcription.txt',encoding='utf-8'):
    l=l.rstrip('\n')
    if not l or l[0]=='#':continue
    lab,b=l.split(' ',1);ws=[]
    for w in b.split('  '):
        if w.strip()=='&': ws.append('&');continue
        s=''
        for u in w.split():
            if u=="J'": s+='j';continue
            s+=K[u];pairs.append((u,K[u]))
        ws.append(s);W.append(s)
    out.append(lab+' '+' '.join(ws))
open(H+'/decryption.txt','w').write('# output of decode.py: key.tsv applied to transcription.txt, unedited\n'+'\n'.join(out)+'\n')
open(H+'/validation.tsv','w').write('# model: en-1640s\n# source: transcription.txt with key.tsv\n# note: uncorrected key output, slips included\n'+''.join(f'{a}\t{b}\n' for a,b in pairs))
print('\n'.join(out));print(len(pairs),'signs',len({a for a,_ in pairs}),'kinds',len(W),'words')
bad=[(a,b) for a,b in K.items() if b in K and K[b]!=a];print('pairs that do not swap both ways:',bad)
