# mots chiffres par lecture : surs, probables {..}, restitues [..], ouverts ‹..› ; un mot est ce que separent les blancs dans **...**
import re,sys
tot=[0]*4
for f in sys.argv[1:]:
    s=open(f'final/lecture/{f}.md',encoding='utf-8').read().split('\n',4)[4]; c=[0]*4
    for b in re.findall(r'\*\*([^*]+)\*\*',s):
        for w in b.split():
            if not re.search(r'\w',w): continue
            c[3 if '‹' in w else 2 if '[' in w else 1 if '{' in w else 0]+=1
    n=sum(c); print(f,n,'sure',c[0],'probable',c[1],'supplied',c[2],'open',c[3],'share',int(1000*c[0]/n)/1000,'with probable',int(1000*(c[0]+c[1])/n)/1000)
    tot=[a+b for a,b in zip(tot,c)]
n=sum(tot); print('together',n,'sure',tot[0],'probable',tot[1],'supplied',tot[2],'open',tot[3],'share',int(1000*tot[0]/n)/1000,'with probable',int(1000*(tot[0]+tot[1])/n)/1000)
