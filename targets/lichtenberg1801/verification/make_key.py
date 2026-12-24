"""Rebuild transcription.tsv, key.tsv and decryption.txt from passages.txt, and print the counts.
Run from the target folder: python3 verification/make_key.py [--check]"""
import sys, collections
P='passages.txt'
rows=[];units=[]
for l in open(P,encoding='utf-8'):
    l=l.rstrip('\n')
    if not l or l[0]=='#': continue
    view,uid,groups,gloss,cut=l.split('\t')
    units.append((view,uid,groups.split(),gloss,cut.split('|')))
key=collections.OrderedDict(); tr=[]; dec=[]
for view,uid,gs,gloss,cut in units:
    assert len(gs)==len(cut),(uid,len(gs),len(cut))
    out=[]
    for n,(g,v) in enumerate(zip(gs,cut),1):
        base=g.split('^')[0]; mark=g.split('^')[1] if '^' in g else ''
        num=base.rstrip('?')
        grade='A'
        if v.startswith('~'): grade,v='B',v[1:]
        if v=='-': grade,v='-',''
        tr.append((view,uid,n,num,mark or '-','yes' if base.endswith('?') else '-'))
        key.setdefault(num,[]).append((grade,v,mark,uid,base.endswith('?')))
        out.append(v+('[?]' if grade=='B' else '') if v else '['+num+']')
    dec.append(f'{view} {uid}\t'+' '.join(out))
NOTE={}
for l in open('key_notes.tsv',encoding='utf-8'):
    if l.strip() and l[0]!='#':
        a,b=l.rstrip('\n').split('\t'); NOTE[a]=b
def val(o):
    A=[x for x in o if x[0]=='A']; B=[x for x in o if x[0]=='B']
    s=A or B
    if not s: return '-',''
    vs=list(collections.OrderedDict.fromkeys(x[1] for x in s))
    return s[0][0],' / '.join(vs)
t='# view\tpassage\tn\tnumber\traised\tdigit_doubt\n'+''.join('\t'.join(map(str,r))+'\n' for r in tr)
k='# A = one number under one gloss word; B = probable cut; - = number inside a passage whose cut is not known (see note)\nnumber\tgrade\tvalue\toccurrences\tpassages\tnote\n'
for num in sorted(key,key=int):
    o=key[num]; g,v=val(o)
    k+='\t'.join([num,g,v or '-',str(len(o)),','.join(x[3] for x in o),NOTE.get(num,'-')])+'\n'
d='\n'.join(dec)+'\n'
if '--check' in sys.argv:
    for f,s in (('transcription.tsv',t),('key.tsv',k),('decryption.txt',d)):
        assert open(f,encoding='utf-8').read()==s,f
    print('files agree with passages.txt')
else:
    for f,s in (('transcription.tsv',t),('key.tsv',k),('decryption.txt',d)): open(f,'w',encoding='utf-8').write(s)
c=collections.Counter(val(o)[0] for o in key.values())
print('groups',len(tr),'distinct',len(key),'passages',len(units))
print('numbers by grade',dict(c))
print('gloss words',sum(len(u[3].split()) for u in units))
print('digit doubts',sum(1 for r in tr if r[5]=='yes'))
rep=[(n,o) for n,o in key.items() if len(o)>1]
for n,o in rep: print('repeated',n,[(x[3],x[0],x[1],x[2]) for x in o])
