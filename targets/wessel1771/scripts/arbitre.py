import re,json,difflib,unicodedata,collections
items=json.load(open('trans/pass3_result.tsv'.replace('.tsv','').replace('pass3_result','pass3_items')+'.json'))
res={}
for l in open('trans/pass3_result.tsv',encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if len(p)>=4 and p[0].isdigit(): res[int(p[0])]=(p[2].split(),p[3])
def toks(fn):
    d={}
    for l in open(fn,encoding='utf8'):
        if l.startswith('#') or ' : ' not in l: continue
        i,r=l.rstrip().split(' : ',1); r=re.sub(r'\[.*?\]','',r)
        d[i]=[t for t in r.replace('/',' ').split() if t not in(',','.',';')]
    return d
# consensus: base P1, apply diverge replacements by majority
cons={};stat=collections.Counter()
rep=collections.defaultdict(list)
for n,it in enumerate(items):
    if it['kind']=='diverge' and n in res: rep[it['line']].append((it,res[n]))
for T in('T1','T2'):
    a=toks(f'trans/{T}_passe1.txt');b=toks(f'trans/{T}_passe2.txt')
    for i in a:
        x=a[i];y=b.get(i,[]);out=[]
        sm=difflib.SequenceMatcher(None,x,y,autojunk=False)
        ops=[o for o in sm.get_opcodes()]
        cand=[r for r in rep.get(i,[])]
        ci=0
        for op,i1,i2,j1,j2 in ops:
            if op=='equal': out+=x[i1:i2];continue
            # find matching item by pos1
            m=[r for r in cand if r[0]['pos1']==i1 and r[0]['p1']==x[i1:i2]]
            if not m: out+=x[i1:i2];stat['nomatch']+=1;continue
            lec,conf=m[0][1]
            if lec==x[i1:i2] or lec==y[j1:j2]: out+=lec;stat['maj']+=1
            elif conf=='haute': out+=lec;stat['p3haute']+=1
            else: out+=x[i1:i2];stat['p1def']+=1
        cons[i]=out
print(stat)
key={l.split('\t')[0]:l.strip().split('\t')[1] for l in open('key.tsv',encoding='utf8').readlines()[1:]}
key.update({'r':'p','D**':'f','U**':'h'})
open('key_v2.tsv','w',encoding='utf8').write('sign\tletter\n'+''.join(f'{k}\t{v}\n' for k,v in key.items()))
fold=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn').replace('ł','l')
dec={i:''.join(key.get(t,'_') for t in v) for i,v in cons.items()}
with open('trans/consensus_decrypt.txt','w',encoding='utf8') as f:
    for i,v in cons.items(): f.write(f'{i}\t{" ".join(v)}\t{dec[i]}\n')
# recount
tot=sure=0;prev=''
for l in open('lecture/LECTURE_4981.md',encoding='utf8'):
    m=re.match(r'\| (s\d+-g\d+) \| (.*?) \|',l)
    if not m or m[1] not in dec: continue
    txt=re.sub(r'\[1mo\]|\[2do\]|\[3tio\]|\[4.*?\]|\[5.*?\]|\[6.*?\]','',m[2])
    for w in re.findall(r'\{[^}]*\}|‹[^›]*›|\S+',txt):
        if w in('-',) : continue
        tot+=1
        if w.startswith(('{','‹')) or '[' in w: continue
        ww=fold(re.sub(r'[^\w]','',w).strip('-'))
        if ww and ww in dec[m[1]].replace('_','#'): sure+=1
print('mots',tot,'sûrs(consensus)',sure,round(sure/tot,3))
