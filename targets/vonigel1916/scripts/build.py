"""writes key.tsv, word_table.tsv, transcription.txt and texts/decryption_*.txt from data.py. usage: build.py SCRIPTS OUT"""
import sys,collections; sys.path.insert(0,sys.argv[1]); O=sys.argv[2]
from data import *; from codelib import *
isg=lambda g:g.strip('?').isdigit() and len(g.strip('?'))>2 and g!='4300'
key={}
for p,l in PAIRS.items():
    for g,v,lv in l:
        k=SYS[p](g); e=key.setdefault(k,[v,{},'']); e[1].setdefault(p,set()).add((g,lv))
inf={}
for p,l in INFERRED.items():
    for g,v,lv in l:
        k=SYS[p](g)
        if k not in key: inf.setdefault(k,[v,{},lv])[1].setdefault(p,set()).add((g,lv))
def lev(k):
    if k[0]=='n': return 'sure'          # 98xxx / xxx96-97 = the number itself
    if k in key:
        ps=[p for p,s in key[k][1].items() if any(l=='s' for _,l in s)]
        return 'sure' if ps else 'probable'
    return 'proposed' if k in inf else 'open'
def Af(n): pg=-(-n//200)+6; return f'{n%1000:03d}{pg}'
def Bf(n): return f'{n:04d}' if n<9000 else str(81000+n)
cnt=collections.Counter()
with open(O+'/key.tsv','w') as f:
    f.write('# Code book of the German military office, New York 1916. serial = number in the book; form A = last three figures of the serial + page (page = ceil(serial/200)+6); form B = the serial, from 9000 on written 90000+.\n# level: sure = a clear of the time gives it; probable = the clear is faint, a word is split between groups, or only the glossary of the Bureau of Investigation gives it; proposed = no clear of the time, our reading from context and alphabetical place.\n# places and numbers (serial 92000 up) do not follow the page rule exactly: no computed form is given for them.\nserial\tform_A\tform_B\tvalue\tlevel\tpieces\tsources\n')
    for k in sorted(set(key)|set(inf),key=lambda k:({'w':0,'g':1,'n':2}[k[0]],k[1])):
        v,src,_=key.get(k) or inf[k]; l=lev(k); cnt[l]+=1
        s='; '.join(f"{'/'.join(sorted(x[0] for x in xs))} in {WHERE[p]}" for p,xs in src.items())
        ser=k[1] if k[0]!='n' else 98000+k[1]
        f.write(f"{ser}\t{Af(ser) if k[0]=='w' else '-'}\t{Bf(ser) if k[0]=='w' else ser}\t{v}\t{l}\t{len(src)}\t{s}\n")
print('key',dict(cnt),'total',sum(cnt.values()))
nc=collections.defaultdict(collections.Counter)
wt=open(O+'/word_table.tsv','w'); wt.write('# every code group in order; level as in key.tsv\npiece\tn\tgroup\tserial\tvalue\tlevel\n')
tr=open(O+'/transcription.txt','w'); tr.write('# Code groups and clear words as typed; / = end of a typed line where recorded; ? after a group = a figure is doubtful. Page numbers are those of the PDF of dossier OG 257187.\n')
for d,ps in DOCS.items():
    out=[]
    for p in ps:
        tr.write(f'== {d}: {WHERE[p]}\n{CT[p].strip()}\n'); n=0; o=[]
        for t in CT[p].split():
            if t=='/': continue
            if isg(t):
                n+=1; k=SYS[p](t); l=lev(k); v=(key.get(k) or inf.get(k) or [str(k[1]) if k[0]=='n' else '?'])[0]; nc[p][l]+=1
                wt.write(f"{p}\t{n}\t{t}\t{k[1]}\t{v}\t{l}\n")
                v=v.strip('[]'); o.append({'sure':v.upper().replace('ß','SS'),'probable':v.upper()+'°','proposed':'{'+v.upper()+'}','open':f'[{t}]'}[l])
            else: o.append(t)
        out.append(f'# {WHERE[p]}\n'+' '.join(o))
    open(f'{O}/texts/decryption_{d}.txt','w').write('# CAPITALS = code group (dictionary form); ° = probable; {} = proposed by us, no clear of the time; [group] = no value; small letters = clear in the original\n'+'\n'.join(out)+'\n')
for p in nc: print(p,sum(nc[p].values()),dict(nc[p]))
print('all',sum(sum(c.values()) for c in nc.values()),dict(sum(nc.values(),collections.Counter())))
