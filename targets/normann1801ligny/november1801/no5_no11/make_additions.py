"""Codes and numbers without a value in the key: the words they stand for, from the clears of the time. Proposals only, counted nowhere.
usage: python3 make_additions.py key.tsv earlier_additions.tsv code_values.tsv out.tsv ledger.tsv ...
code_values.tsv: the value where it is only a part of the word, or where the words differ (by hand)."""
import sys,re
from build_ledger import norm,stem
from decode import load,NULL
key=load(sys.argv[1]); E={}
for l in open(sys.argv[2],encoding='utf8').read().splitlines()[1:]:
    c=l.split('\t'); E[c[0]]=(c[2],c[3])
V={l.split('\t')[0]:(l.split('\t')+['',''])[1:3] for l in open(sys.argv[3],encoding='utf8').read().splitlines()[1:]}
D={}
for f in sys.argv[5:]:
    for l in open(f,encoding='utf8').read().splitlines()[1:]:
        r=l.split('\t')
        for c in r[9].split():
            if r[3][0]=='<': w='(not read)'
            else: w=r[3].replace('_',' ')
            D.setdefault(c,[]).append((w,f'{r[1]} {r[2]}',r[6],len(r[9].split())))
o=[]
for c,h in sorted(D.items(),key=lambda x:(len(x[0]),x[0])):
    U=[x for x in h if x[0]!='(not read)']; n=len(U); e=E.get(c)
    st={stem(x[0])[:4] for x in U}
    s='looks like a null' if re.fullmatch('ma[a-z]|ra[a-z]|lsz|khm|bcd|cbe',c) else 'not read' if not U else 'open' if c in V and not V[c][0] else 'uses differ' if len(st)>1 and c not in V else 'two or more uses' if n>1 or e else 'seen once'
    v,nt=V.get(c,('' if s in('not read','looks like a null') else U[0][0],''))
    o.append([c,v,'; '.join(dict.fromkeys(x[0] for x in h)),str(len(h)),s,f'{e[0]} ({e[1]})' if e else '','; '.join(f'{x[1]} ({x[2]})' for x in h),nt])
open(sys.argv[4],'w',encoding='utf8').write('code\tproposed_value\twords\tuses\tstatus\tin_nos_9_and_10_or_6\tplaces (read by)\tnote\n'+'\n'.join('\t'.join(x) for x in o)+'\n')
