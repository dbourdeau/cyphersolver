import sys,re,csv; sys.path.insert(0,sys.argv[1]+'/scripts'); from lib import *
D=sys.argv[1]; k=key(D+'/ref/key.tsv'); S={}
def d(t): return '' if not t else (t if t=='#' else k.get(t,'{'+t+'}'))
for l in list(open(D+'/mesure/m_consensus.tsv',encoding='utf8'))[1:]:
    p,_,_,t,_=l.rstrip('\n').split('\t'); S[p]=S.get(p,'')+''.join(d(x) for x in t.split())
R={}
for c in 'CE':
    for r in csv.DictReader(open(f'{D}/copies/{c}/copie_{c}.tsv',encoding='utf8'),delimiter='\t',quoting=3):
        R.setdefault(r['page'],{}).setdefault(c,[]).extend(x for x in r['nombres'].split() if x!='/')
for p,q in R.items():
    b=lambda x:(re.match(r'(\d\d)(?!\d)',x) or [0,'#'])[1]
    C,E=map(lambda c:[b(x) for x in q[c]],'CE'); assert len(C)==len(E)
    print(p,len(C),'nombres, egaux',sum(a==b and a!='#' for a,b in zip(C,E)),[(i+1,a,b) for i,(a,b) in enumerate(zip(q['C'],q['E'])) if a!=b])
    # 15e nombre de v3_p169 : 98 chez C, 9?[85] chez E ; image : 98
    S[p]=''.join(d(a if a==b or p=='v3_p169' and i==14 else '#') for i,(a,b) in enumerate(zip(C,E)))
T=dict(s=0,p=0,r=0,i=0); doc=None; pages=[]
print('doc\tpages\tmots\tsurs\tprobables\trestitues\tirresolus\tcontrole')
for l in open(D+'/lecture_mots.txt',encoding='utf8'):
    if l[0]=='#': continue
    if l[0]=='@': doc,*pages=l[1:].split(); continue
    n=dict(s=0,p=0,r=0,i=0); s=''
    for w in l.split():
        if w=='|': continue
        m=re.match(r'(.+)=(.+)!(.)$',w); s+=m[2] if m else w; n[m[3] if m else 's']+=1
    want=''.join(S[p] for p in pages); ok=s==want
    print(doc,'+'.join(pages),sum(n.values()),n['s'],n['p'],n['r'],n['i'],'OK' if ok else 'ECART',sep='\t')
    if not ok:
        i=next((i for i,(a,b) in enumerate(zip(s,want)) if a!=b),min(len(s),len(want))); print('   lecture',s[max(0,i-15):i+15],'| decode',want[max(0,i-15):i+15])
    for x in T: T[x]+=n[x]
print('TOTAL',sum(T.values()),T)
