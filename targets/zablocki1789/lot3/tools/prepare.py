"""prepare.py (run in lot3/): build every frozen input from the blind copies. No key is read, no token is chosen by hand.
Cipher of record: groups on which copies A and B agree in digits, under-letter and doubt; every other place becomes `?`
(first copy's digits kept for the record). Clear of record: per line, the text on which C and D agree (accents, case,
spacing and punctuation ignored); every differing word becomes [...]."""
import re,difflib,unicodedata
def norm(s):
    s=unicodedata.normalize('NFD',s.lower().replace('œ','oe').replace('æ','ae'))
    return re.sub('[^a-z0-9]','',''.join(c for c in s if unicodedata.category(c)!='Mn'))
def lines(f):
    return [l.rstrip('\n') for l in open(f,encoding='utf-8') if l.strip() and l[0]!='#']
def canon(g):
    q='?' in g; g=g.replace('?','').lstrip('~^'); return g,q
SEG={'P1':[['s353'],['s354'],['s363','s364'],['s373'],['s374']],'P2a':[['s57'],['s58']],'P2b':[['s108'],['s109']],
     'P2c':[['s189','s190']],'P2d':[['s300'],['s301']]}
rec={};stat={}
for p in('P1','P2'):
    A,B=lines(f'transcription/{p}_A.txt'),lines(f'transcription/{p}_B.txt')
    A={l.split()[0]:l.split()[1:] for l in A}; B={l.split()[0]:l.split()[1:] for l in B}
    assert list(A)==list(B)
    n=ok=0
    for k in A:
        if k.endswith('CW'): continue
        assert len(A[k])==len(B[k]),k
        r=[]
        for a,b in zip(A[k],B[k]):
            n+=1; ca,cb=canon(a),canon(b)
            if ca==cb and not ca[1] and re.fullmatch(r'\d+(_[a-z])?',ca[0]): r.append(ca[0]); ok+=1
            else: r.append((ca[0] if re.fullmatch(r'\d+(_[a-z])?',ca[0]) else '0')+'?')
        rec[k]=r
    stat[p]=(n,ok)
with open('CIPHER_RECORD.txt','w') as f:
    for k,r in rec.items(): f.write(k+' '+' '.join(r)+'\n')
for t,segs in SEG.items():
    ho=[];sc=[]
    for i,s in enumerate(segs):
        if i: ho.append('|')
        for k,r in rec.items():
            if re.match(r's\d+',k)[0] in s:
                r2=[x if t!='P1' else x.replace('_','') for x in r]
                ho+=['?' if x.endswith('?') else x for x in r2]; sc.append((k,r2))
    open(f'holdout_{t}.txt','w').write(' '.join(ho)+'\n'); print(t,'groups',sum(len(x[1]) for x in sc),'doubtful',ho.count('?'))
    if t=='P1': open('scorer_P1_cipher.txt','w').write('\n'.join(k+' | '+' '.join(r) for k,r in sc)+'\n')
    if t=='P2d': P2d=sc
C,D=[{l.split(' ',1)[0]:l.split(' ',1)[1] if ' ' in l else '' for l in lines(f'transcription/CLEAR_{x}.txt')} for x in 'CD']
print('clear lines C,D',len(C),len(D),'labels equal',list(C)==list(D))
clear={};same=tot=0
for k in C:
    c,d=C[k],D.get(k,'')
    if '?' not in c+d and '[' not in c+d and norm(c)==norm(d): clear[k]=c; w=len(c.split()); same+=w; tot+=w; continue
    a,b=c.split(),d.split(); na=[norm(x) if '[' not in x else '\0' for x in a]; nb=[norm(x) if '[' not in x else '\1' for x in b]
    out=[]
    for o,i,j,x,y in difflib.SequenceMatcher(None,na,nb,autojunk=False).get_opcodes():
        if o=='equal' or (o!='insert' and ''.join(na[i:j])==''.join(nb[x:y])): out+=a[i:j]; same+=j-i
        else: out.append('[...]')
    tot+=len(a); clear[k]=' '.join(out)
print('clear words C',tot,'agreed',same)
scan=lambda k:int(re.search(r'_s(\d+)',k)[1])
def cl(lo,hi): return [(k,v) for k,v in clear.items() if lo<=scan(k)<=hi and scan(k)!=225]   # 225 = separate leaf, second item
pg=None
with open('scorer_P1_clear.txt','w') as f:
    for k,v in cl(209,238):
        if scan(k)!=pg: pg=scan(k); f.write(f'[s{pg}]\n')
        f.write(re.sub(r'^\[\.\.\.\]\s*','',v)+'\n')
with open('scorer_P2d_tx.txt','w') as f:
    f.write('P lot3 P2d\n'); f.writelines('G '+re.sub(r'\[\.\.\.\]',' ',v)+'\n' for k,v in cl(120,124))
    f.writelines('C '+' '.join(r)+'\n' for k,r in P2d)
print(stat)
