"""Second independent copy of the glossed lines (data/glosses_reader_L2.txt) against gloss_train.tsv + gloss_heldout.tsv. Reads only.
Groups cut by a line end are joined; differences are listed; the two scores are then recomputed on the second copy."""
import re,os,sys,difflib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from key import rule,shuffled; from heldout import load,norm,score,D
SIGN={'triangle':'Δ','A':'A','cercle':'⊕'}
E=[];page=''
for l in open(os.path.join(D,'glosses_reader_L2.txt'),encoding='utf-8'):
    if l.startswith('====='): page=l
    if not re.match(r'L\d\d ',l): continue
    for g,note,v in re.findall(r'\{([^}]*)\}((?: \([^)]*\))?) = (\[signe : [^\]]*\]|[\d.]+)',l):
        if v[0]=='[': v=next(s for k,s in SIGN.items() if v.startswith('[signe : '+k))
        if g.startswith('...suite'): E[-1][0]+='.'+v
        elif 'suite de' in note: E[-1][0]+='.'+v; E[-1][1]=E[-1][1].rstrip('=')+g
        else: E.append([v,g,page[6:32].strip()])
A=[(g,t,'train') for g,t in load('gloss_train.tsv')]+[(g,t,'heldout') for g,t in load('gloss_heldout.tsv')]
print('entries: first copy',len(A),' second copy',len(E))
flat=lambda R:[x for r in R for x in r[0].split('.')]
a,b=flat(A),flat(E)
d=[(o,a[i:j],b[k:l]) for o,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if o!='equal']
print('numbers and signs: first copy',len(a),' second copy',len(b),' differences',len(d),d)
if len(A)==len(E):
    n=0
    for x,y in zip(A,E):
        if x[0]!=y[0]: print('  division or number:',x,y)
        if x[1]!=y[1]:
            k='letters' if norm(x[1])!=norm(y[1]) else 'capital, full stop or accent only'
            n+=k=='letters'; print('  gloss:',x[1],'|',y[1],'|',k)
    print('glosses that differ in a letter:',n)
    nt=sum(r[2]=='train' for r in A)
    for name,R in (('train',E[:nt]),('heldout',E[nt:])):
        R=[(g,'voors.' if norm(t)=='uoorss' else t) for g,t,_ in R]
        s,m=score(R,rule()); c=[score(R,shuffled(i))[0] for i in range(200)]
        print(name,'on the second copy: letters',m,'true key %.4f'%s,'best of 200 controls %.4f'%max(c))
