import re,subprocess,difflib
key={l.split('\t')[0]:l.strip().split('\t')[1] for l in open('key.tsv',encoding='utf8').readlines()[1:]}
def dec(fn):
    d={}
    for l in open(fn,encoding='utf8'):
        if l.startswith('#') or ' : ' not in l: continue
        i,r=l.rstrip().split(' : ',1); r=re.sub(r'\[.*?\]','',r)
        d[i]=' '.join(''.join(key.get(t,'_') for t in w.split() if t not in(',','.',';')) for w in r.split('/'))
    return d
out=[];tot=0;same=0
for T in ('T1','T2'):
    a=dec(f'trans/{T}_passe1.txt');b=dec(f'trans/{T}_passe2.txt')
    for i in a:
        x=a[i];y=b.get(i,'')
        r=difflib.SequenceMatcher(None,x.replace(' ',''),y.replace(' ',''))
        tot+=1;same+=r.ratio()
        out.append(f'{i}\tP1: {x}\n\tP2: {y}')
open('trans/paires_decodees.txt','w',encoding='utf8').write('\n'.join(out))
print(tot,same/tot)
