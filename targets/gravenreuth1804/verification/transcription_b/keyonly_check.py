# which words read with the key alone (part B, made before images 247/251 were seen) does the minute confirm?
# run from verification/: python transcription_b/keyonly_check.py
# transcription_b/nNN_reading_54fddbfb452.md = reading/nNN.md as of commit 54fddbfb452, before images 247/251 were seen
import re,unicodedata,difflib
def n(s):
    s=unicodedata.normalize('NFD',s.lower());return re.sub('[^a-z]','',''.join(c for c in s if not unicodedata.combining(c)))
def ex(s):
    # write out the abbreviations of the minute
    for a,b in (('S. M. I. et R.','Sa Majeste Imperiale et Royale'),('Cour Imple','Cour Imperiale'),('Impl ','Imperial '),('Mr ','Monsieur ')):s=(s+' ').replace(a,b)
    return s
def toks(B):
    r=[]
    for m in re.finditer(r'\{([^}]*)\}|\[([^\]]*)\]|([^\s\[\]{}]+)',B):
        if m[1] is not None:
            for w in re.findall(r"[^\W\d_]+",m[1]):r.append((n(w),'prob'))
        elif m[2] is not None:
            r.append((n(m[2]),'rest') if not m[2].isdigit() else ('','open'))
        else:
            for w in re.findall(r"[^\W\d_]+",m[3]):r.append((n(w),'plain'))
    return r
for d in ('05','06'):
    s=open('transcription_b/n%s_reading_54fddbfb452.md'%d,encoding='utf-8').read()
    t=toks(s.split('## B.')[1].split('\n',1)[1])
    M=[n(w) for l in open('data/n%sc.txt'%d) if l[0]=='P' for w in re.findall(r"[^\W\d_]+",ex(l[2:]))]
    a=[x[0] for x in t];N,K=len(a),len(M)
    def same(x,y):
        if not x:return -.4
        if x==y:return 2
        r=difflib.SequenceMatcher(None,x,y).ratio()
        return 1.4 if len(x)>3 and r>=.8 else -1.2
    S=[[-.5*j for j in range(K+1)]]
    for i in range(N):
        S.append([S[i][0]-.5])
        for j in range(K):S[i+1].append(max(S[i][j]+same(a[i],M[j]),S[i][j+1]-.5,S[i+1][j]-.5))
    i,j=N,K;ok={};bad=[]
    while i and j:
        if abs(S[i][j]-S[i-1][j-1]-same(a[i-1],M[j-1]))<1e-9:
            i-=1;j-=1
            k=same(a[i],M[j]);
            if t[i][1]!='open':
                if k>0:ok[i]=k
                else:bad.append((t[i],M[j]))
        elif abs(S[i][j]-S[i-1][j]+.5)<1e-9:
            i-=1
            if t[i][1]!='open':bad.append((t[i],'-'))
        else:j-=1
    print('no',d,'minute words',K)
    for q in('plain','prob','rest'):print('  ',q,sum(x[1]==q for x in t),'confirmed',sum(t[i][1]==q for i in ok),'exact',sum(t[i][1]==q and v==2 for i,v in ok.items()))
    print('  not confirmed:',[f'{x[0]}({x[1]})~{y}' for x,y in bad[::-1]])
