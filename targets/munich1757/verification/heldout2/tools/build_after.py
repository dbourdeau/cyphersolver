"""AFTER the test: writes key-extended.tsv, the transcription and decryption of the three new letters, and the decryption of the January letters with the extended key.
usage: build_after.py TARGET_FOLDER"""
import sys,os,re,collections
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here); from measure2 import readlines,numbers,norm,alts,SEEN,LAB
out=sys.argv[1]; C=here+'/../copies/'
SEEN=dict(SEEN); SEEN.update({'1109':['burisch'],'1211':['deuxponts'],'1028':['st'],'900':['electeur']})
old={};rows=[]
for l in open(out+'/key.tsv',encoding='utf-8'):
    if l[0]!='#' and not l.startswith('number'): n,g,v,p,w=l.rstrip('\n').split('\t'); old[n]=(g,v,p,w)
new={}
for l in open(here+'/values-after.txt',encoding='utf-8'):
    if l[0]!='#': n,v,*r=l.rstrip('\n').split('\t'); new[n]=v
N,G=readlines(C+'numbers-settled.txt'),readlines(C+'clear-settled.txt'); ks=list(N)
cnt=collections.Counter(); seen=collections.defaultdict(list); lab=lambda k:'%s-%02d'%k
def forms(n,v): return {x for x in alts(v)|set(SEEN.get(n,[])) if x}
val={n:v for n,(g,v,p,w) in old.items()}; val.update({n:v for n,v in new.items()})
for i,k in enumerate(ks):
    win=norm(' '.join(re.sub(r'<[^<>]*>',' ',G[x]) for x in ks[max(0,i-1):i+2]))
    for n in numbers(N[k]):
        cnt[n]+=1
        if n in val and any(a in win for a in forms(n,val[n])): seen[n].append(lab(k))
# the January places of a changed value, checked by hand in the clear text of 1757
JAN={'926':0,'598':1,'239':1,'695':4,'153':1,'349':1,'624':1}
R={}
for n in sorted(set(old)|{x for x in new if cnt[x]},key=int):
    og,ov,op,ow=old.get(n,('','','0/0','')); a,b=map(int,op.split('/')); v=val[n]; dbt=v.endswith('?') or og=='C'
    if n in JAN: b=JAN[n]
    s=b+len(seen[n]); g='C' if dbt or not s else 'A' if s>1 else 'B'
    st='changed after the test' if n in old and n in new else 'new after the test' if n in new else ('grade was '+og if og!=g else 'as tested')
    R[n]=(g,v.rstrip('?')+('[?]' if v.endswith('?') else ''),'%d/%d'%(a+cnt[n],s),' '.join((ow.split() if n!='926' else [])[:2]+seen[n][:2]),st)
with open(out+'/key-extended.tsv','w',encoding='utf-8') as f:
    f.write('# key.tsv (tested on images 90-94 and 103-105, 24 December 2026) with the values added or changed AFTER that test from the same pages. The additions are not tested.\n# Grades and places as in key.tsv, over all 18 images. status: as tested = value and grade of key.tsv; the rest was written after the test.\nnumber\tgrade\tvalue\tplaces\twhere\tstatus\n')
    for n,r in R.items(): f.write('\t'.join((n,)+r)+'\n')
show=lambda n:re.sub(r' \(1030.*','',R[n][1]).replace(' ','_') if n in R and R[n][0] in 'AB' else '['+n+']'
HEAD='# key-extended.tsv, grades A and B, applied by program. [n]: no value of grade A or B. _ joins the words of one value; a,b: the number stands for either.\n'
FIX={'092L-01':('location (?)','communication (?)'),'103R-13':('a huy (?)','echûs.'),'104L-01':('ferier','feriez'),'093R-03':('ajouté','ajouttè')}
for d,hs in {'01apr':('091L','092L'),'ps-apr':('092R','093L','093R','094L'),'05apr':('103R','104L','105L')}.items():
    tr=[];de=[]
    for k in ks:
        if k[0] not in hs: continue
        s=re.sub(r'<struck:[^<>]*>',' ',N[k]); x=FIX.get(lab(k)); s=s.replace(*x) if x else s
        s=re.sub(r'\?~','',s) if lab(k)=='104L-04' else s; s=re.sub(r'\s+',' ',s).strip()
        tr.append(lab(k)+'\t'+s); de.append(lab(k)+'\t'+re.sub(r'\{[^{}]*\}|\d+~?',lambda m:m[0] if m[0][0]=='{' else show(m[0].rstrip('~')),s))
    open(f'{out}/transcription/{d}.txt','w',encoding='utf-8').write('# Lines with numbers only, from the full-size images. {words}: clear text on the line. n~: doubtful figure or place. Struck numbers are left out (see verification/heldout2/copies). Line labels: image, half, line.\n'+'\n'.join(tr)+'\n')
    open(f'{out}/decryption/{d}.txt','w',encoding='utf-8').write(HEAD+'\n'.join(de)+'\n')
    print(d,'numbers',sum(len(numbers(x.split('\t')[1])) for x in tr),'distinct',len({n for x in tr for n in numbers(x.split('\t')[1])}))
for d in ('24jan','25jan','26jan'):
    L=open(f'{out}/transcription/{d}.txt',encoding='utf-8').read().splitlines()[1:]
    open(f'{out}/decryption/{d}.txt','w',encoding='utf-8').write(HEAD+'\n'.join(re.sub(r'\{[^{}]*\}|[\d?]*\d[\d?]*~?',lambda m:m[0] if m[0][0]=='{' else show(m[0].rstrip('~')),l.split('\t')[1]).join((l.split('\t')[0]+'\t','')) for l in L)+'\n')
c=collections.Counter(r[0] for r in R.values()); print('extended key',dict(c),'numbers',len(R),dict(collections.Counter(r[4] for r in R.values())))
print('new pages: distinct',len(cnt),'in tested key',sum(n in old for n in cnt),'places covered',sum(v for n,v in cnt.items() if n in R and R[n][0] in'AB'),'of',sum(cnt.values()))
print('no value A or B on the new pages:',[n for n in cnt if n not in R or R[n][0] not in 'AB'],'; value not seen at every place:',[(n,val[n],cnt[n],len(seen[n])) for n in cnt if n in val and len(seen[n])<cnt[n]])
