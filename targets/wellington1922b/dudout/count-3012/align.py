"""Align the cipher words of each letter with both blind copies (T1, T2) of the slips. Prints every place where they
are not the same, the control draw and the two counts. Red runs L5.26 on follow the name list (slip 657.2 .0001)."""
import re,random,difflib,unicodedata,pathlib
H=pathlib.Path(__file__).resolve().parent
T=next(p for p in (H.parents[1],H/'repo/targets/wellington1922b') if (p/'marked_DCXXI.6.624.1.txt').exists())
def n(s): return re.sub(r'[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)))
def slip(copy,img):
    f='slip_647.tsv' if '647' in img else 'slips_624_657.tsv'
    t=' '.join(l.split('\t')[2] for l in open(T/copy/f,encoding='utf-8') if l.startswith(img))
    if copy=='T2': t=t.replace('nues tro','nuestro')
    t=re.sub(r'\[([^|\]]*)\|[^\]]*\]',r'\1',t).replace('[struck]','').replace('ala junta','a la junta')
    t=re.sub(r'(?<=[a-záéíóú])- (?=[a-z])','',t)
    return [w for w in re.sub(r'\.-+',' ',t).split() if n(w)]
W=[]
for d in ('DCXXI.6.624.1','DCXXI.7.647.1','DCXXI.7.657.2'):
    kind={l.split('\t')[0]:l.split('\t')[1] for l in open(T/f'decryption_{d}.txt',encoding='utf-8') if l[0]=='L'}
    for l in open(T/f'marked_{d}.txt',encoding='utf-8'):
        if l[0]!='L': continue
        g,m=l.rstrip('\n').split('\t')
        for t in re.findall(r'\{[^}]*\}|\[[^\]]*\]|\S+',m):
            if t[0]=='-': W[-1][2]=W[-1][2].rstrip('-')+t[1:]; continue
            h=re.match(r'\{(.*)/(.*)\}',t)
            if h: k,v=h[1],h[2]
            elif t[0]=='[': k=re.sub(r'^\[(\?|\.\.\. extent unknown: )','',t)[:-1]; v=k
            else: k,v=t,None
            W.append([d,g,k,v,kind[g]])
al={'T1':{},'T2':{}}
def num(w): return int(w[1][3:])
parts=[('DCXXI.6.624.1',['DCXXI.6.624.1.0001'],lambda w:True),('DCXXI.7.647.1',['DCXXI.7.647.1.0001'],lambda w:True),
 ('DCXXI.7.657.2',['DCXXI.7.657.2.0001'],lambda w:w[4]=='RED' and num(w)>=26),
 ('DCXXI.7.657.2',['DCXXI.7.657.2.0002','DCXXI.7.657.2.0003'],lambda w:not(w[4]=='RED' and num(w)>=26))]
for copy in ('T1','T2'):
    for d,imgs,sel in parts:
        w=[x for x in W if x[0]==d and sel(x)]; S=[s for i in imgs for s in slip(copy,i)]
        a=[n(x[3] or x[2]) for x in w]; b=[n(s) for s in S]
        print('##',copy,'slip',' '.join(imgs),'|',len(w),'cipher words; slip words',len(S))
        for op,i,j,k,l in difflib.SequenceMatcher(None,a,b,False).get_opcodes():
            if op!='equal': print(' ',op,w[i][1] if i<len(w) else 'end',[x[2] for x in w[i:j]],'| slip:',S[k:l])
            if j-i==l-k:
                for q in range(j-i): al[copy][id(w[i+q])]=S[k+q]
clean=[w for w in W if w[3] is None]
print('## control: 20 of',len(clean),'clean words, seed 20261230')
c=[0,0]
for w in random.Random(20261230).sample(clean,20):
    s=[al[x].get(id(w),'NOT ON THE SLIP') for x in ('T1','T2')]
    for i in (0,1): c[i]+=n(s[i])==n(w[2])
    print(' ',w[0],w[1],w[2],'| T1:',s[0],'| T2:',s[1])
print('  same word:',c[0],'of 20 in T1,',c[1],'of 20 in T2')
print('## counts: key alone | key, or word on the slip')
rows=[l.rstrip('\n').split('\t') for l in open(H/'decisions.tsv',encoding='utf-8')][1:]
tot=[0,0,0]
def line(name,ws,rs):
    c=sum(w[3] is None for w in ws); y=sum(r[10]=='yes' for r in rs); N=len(ws); assert c+len(rs)==N
    print(f'  {name}: {c} of {N} ({c/N:.3f}) | {c+y} of {N} ({(c+y)/N:.3f}), holes {N-c-y}; 95% needs {-(-95*N//100)}')
for d in ('DCXXI.6.624.1','DCXXI.7.647.1','DCXXI.7.657.2'): line(d,[w for w in W if w[0]==d],[r for r in rows if r[0]==d])
for k in ('NL','RED'): line('DCXXI.7.657.2 '+k,[w for w in W if w[0]=='DCXXI.7.657.2' and w[4]==k],[r for r in rows if r[0]=='DCXXI.7.657.2' and r[3]==k])
line('all',W,rows)
