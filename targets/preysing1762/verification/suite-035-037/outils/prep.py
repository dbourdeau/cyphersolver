import re,sys
D=sys.argv[1]
o=['nombre\tvaleur\tgrade']
for l in open(D+'/cle-publiee.tsv',encoding='utf-8'):
    r=l.rstrip('\n').split('\t')
    if r[0].isdigit(): o.append(f"{r[0]}\t{'_' if r[2]=='(nul)' else r[2]}\t{r[1]}")
open(D+'/cle-mesure.tsv','w').write('\n'.join(o)+'\n')
t=[l.split(':')[0] for l in open(D+'/copies/n1.txt') if ':' in l and re.search(r'\d',re.sub(r'\{[^}]*\}','',l.split(':',1)[1].split('#')[0]))]
open(D+'/tenu.txt','w').write('\n'.join(t)+'\n')
