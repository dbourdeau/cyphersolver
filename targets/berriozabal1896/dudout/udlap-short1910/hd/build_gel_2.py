"""Freeze: copy B's lines that hold numbers; must equal copy A number for number; '?' from the arbiter's decisions only."""
import re,sys
D={}
for l in open('arbitre/decisions.tsv',encoding='utf-8').read().splitlines()[1:]:
    r=l.split('\t'); D[(r[0],r[1])]=r[4]
def lines(w,f):
    o=[]
    for n,l in enumerate(open(f'copie_{w}/{f}_groups.txt',encoding='utf-8').read().splitlines(),1):
        l=re.sub(r'\([^)]*\)','',l)  # other readings noted by the copyist, not groups
        if re.search(r'\d',re.sub(r'\[[^\]]*\]','',l)): o.append((n,re.findall(r'\[[^\]]*\]|\d\d',l)))
    return o
for f in('2445','2822','1838'):
    a,b=lines('A',f),lines('B',f); num=lambda x:[(n,[t for t in v if t[0]!='[']) for n,v in x]
    print(f,'copies identical:',num(a)==num(b),sum(len(v) for _,v in num(b))); assert num(a)==num(b)
    if f!='1838': continue  # 2445 and 2822 were frozen by the first run
    with open(f'gel/{f}.txt','x',encoding='utf-8') as h:
        h.write('# arbitrated sheet, second pass, large scan\n')
        for n,v in b:
            k=0; o=[]
            for t in v:
                if t[0]!='[': k+=1; t=D.get((f,f'{n}:{k}'),t)
                o.append(t)
            h.write(' '.join(o)+'\n')
