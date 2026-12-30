"""Word ledger of No 6. Puts every group of a cipher copy under a word of reading.md (letter by letter alignment),
then sets the reading beside the clear of the time (word by word) and counts.
usage, from this folder: python3 build_ledger.py cipher.txt ../../key.tsv [ledger.tsv]; key files joined by + are read in turn
A word counts by the KEY when every letter it shows in cipher is given by the key, nothing changed (accents, u/v/w, i/j/y apart;
code words: German word of the key put into French, endings supplied, as in ../no6_no7/reading_nr6.md).
A hole counts by the CLEAR when the clear has the word between the same two words on each side (rule of PREREG.md)."""
import re,sys,unicodedata
def norm(s):
    s=s.lower().replace('ß','ss').replace('œ','oe'); s=re.sub('([mn])\u0304',r'\1\1',unicodedata.normalize('NFD',s))
    return ''.join(c for c in s if c.isalpha() and c.isascii()).replace('w','u').replace('v','u').replace('y','i').replace('j','i')
FR=dict(l.split('=') for l in '''Herzog von Würtemberg=Duc|Herzog=Duc|Frankreich=France|Teutschland=Allemagne|teutsch=Allemagne|Minister=Ministre|Tractat=traite|Frieden=paix|Fürsten=princes|Bayern=Baviere|Churfürst=Electeur|erste=premier|bei=chez|niemals=jamais|Verfassung=constitution|Verhältniss=relations|gegen=contre|habe=avoir|nicht=pas|Staaten=Etat|kaiserlich=imperiale|Hof=cour|Kaiser=Empereur|Reich=Empire|Stuttgart=Stuttgart|französisches Gouvernement=Gouvernement|wirksam=#'''.split('|'))
DOUBT={('N6-01.12','49'),('N6-01.21','134'),('N6-02.18','201'),('N6-09.6','px'),('N6-10.32','14?')} # not certain on the image
# names of the speakers at the head of a line (groups that carry a value): not words of the text
VOICE={'N6-01.13':7,'N6-01.26':10,'N6-02.3':4,'N6-02.16':1,'N6-02.22':7,'N6-03.16':1,'N6-03.28':3,'N6-04.7':1,'N6-04.19':4,'N6-04.23':1,'N6-04.28':3,'N6-05.5':1,'N6-05.8':3,'N6-05.15':1,'N6-05.17':3,'N6-05.28':1,'N6-06.4':1,'N6-06.23':1,'N6-06.25':1,'N6-07.33':1,'N6-08.1':3,'N6-09.21':1,'N6-09.26':3,'N6-10.13':1,'N6-10.20':1,'N6-10.25':1,'N6-10.28':3,'N6-11.4':1}
key={l.split('\t')[0]:l.split('\t')[1:3] for p in sys.argv[2].split('+') for l in open(p,encoding='utf8').read().splitlines()[1:]}
r=re.sub(r'\b(NORMANN|TALLEYRAND):','§',open('reading.md',encoding='utf8').read())
if 'pp' in key: # with key_additions.tsv
    for x,y in (('<pp>','Gouvernement'),('<pr>','Gouvernement'),('<iy>','Consul')): r=r.replace(x,y)
r='\n'.join(l for l in r.split('\n') if not l.startswith('#'))
W=re.findall(r'§|<[^>]*>[^\W\d_]*|[^\W\d_]+',r)
def letters(w): return '§' if w=='§' else '#'+norm(w[w.index('>')+1:]) if w[0]=='<' else norm(w)
A=[(c,i) for i,w in enumerate(W) for c in letters(w)]
# groups: place, text, kind (c clear word, s clear letters inside a word, 0 null, n letter, w code word, x no value, ? doubtful), letters
G=[];page='';n=0;done=set()
for l in open(sys.argv[1],encoding='utf8').read().splitlines():
    if l.startswith('## '): page=l.split()[2];n=0;continue
    if l[:1]=='#' or not l.strip(): continue
    n+=1;loc=f'{page}.{n}'; ger=page=='N6-01' and n<14 or page=='N6-08' and 26<=n<=29 or page=='N6-11' and n>=9
    if 'Ich ersterbe' in l: break
    voice=VOICE.get(loc,0);first=True
    for x in re.findall(r'\{[^{}]*\}|\[[^\]]*\]|[^\s;/:,]+',l.replace('[?]','')):
        if x[0]=='[': continue
        if x[0]=='{':
            t=x.strip('{}')
            G.append((loc,'{'+t.replace('clair:','').strip()+'}','c' if 'clair:' in t else 's',norm(t.replace('clair:','')))); continue
        y=x.strip('.').lower()
        if not re.search('[a-z0-9]',y): continue
        y={'iii':'111'}.get(y,y)
        if y not in key and y.replace('ij','y') in key: y=y.replace('ij','y')
        if voice and (y not in key or key[y][1]):
            G.append((loc,y,'v','§' if first else ''));voice-=1;first=False;continue
        if (loc,y) in DOUBT and (loc,y) not in done:
            done.add((loc,y)); G.append((loc,y,'?','#' if y in('px','14?') else norm(key[y][1])))
        elif y in key:
            v=key[y][1]
            if not v: G.append((loc,y,'0',''))
            elif y.isdigit(): G.append((loc,y,'n',norm(v)))
            else: f=v if ger else FR.get(v,v); G.append((loc,y,'x' if f=='#' else 'w','#' if f=='#' else norm(f)))
        elif re.fullmatch('(ba|bb|ca|ql|rs).',y): G.append((loc,y,'0',''))
        else: G.append((loc,y,'x','#'))
B=[(c,i) for i,g in enumerate(G) for c in g[3]]
def align(a,b,sub,gap=1.0,band=600):
    N,M=len(a),len(b);INF=1e9;prev=[y*gap if y<=band else INF for y in range(M+1)];bt=[bytearray([2])*(M+1)]
    for i in range(1,N+1):
        c=i*M//N;cur=[INF]*(M+1);row=bytearray([1])*(M+1)
        for y in range(max(0,c-band),min(M,c+band)+1):
            v=prev[y]+gap;d=1
            if y:
                u=prev[y-1]+sub(a[i-1],b[y-1])
                if u<=v:v=u;d=0
                if cur[y-1]+gap<v:v=cur[y-1]+gap;d=2
            cur[y]=v;row[y]=d
        prev=cur;bt.append(row)
    i,j=N,M;P=[]
    while i or j:
        t=2 if not i else 1 if not j else bt[i][j]
        if t==0:i-=1;j-=1;P.append((i,j))
        elif t==1:i-=1;P.append((i,None))
        else:j-=1;P.append((None,j))
    return P[::-1]
S=[c for c,_ in A];T=[c for c,_ in B];hit={}
for i,j in align(S,T,lambda x,y:0 if x==y else 1.5):
    if i is not None and j is not None: hit.setdefault(B[j][1],[]).append((A[i][1],S[i]==T[j]))
cells={};last=0
for gi,g in enumerate(G):
    L=hit.get(gi,[])
    if g[2]=='c':
        for w in sorted({a for a,_ in L}): cells.setdefault(w,[]).append(gi)
        if L:last=max(a for a,_ in L)
        continue
    if L: good=[a for a,m in L if m] or [a for a,_ in L];last=max(set(good),key=good.count)
    cells.setdefault(last,[]).append(gi)
# clear of the time (clear_views24-30.txt)
c=open('clear_views24-30.txt',encoding='utf8').read()
c=re.sub('([mn])̄',r'\1\1',c).replace('Gouvernem.t','Gouvernement').replace('M.r','Mr').replace('S.e','S').replace('keits=Bez','keitsbez')
c='\n'.join(l for l in c.split('\n') if not l.startswith('##') and not re.match(r'\(\d\.$|ad N\.o 6\.$|— ?$',l.strip()))
c=re.sub(r'~~.*?~~','',c);c=c.replace('^','').replace(' (?)','').replace('(?)','')
c=re.sub(r'\s*[,=]\s*\n\s*=?|\n=','\u00ac',re.sub(r'(?<=[a-zäöüÿ])=(?=[a-zA-Z])',' ',c)) # word cut at the line end, or comma: settled below
K=[]
toks=re.findall(r"[^\W\d_]+(?:\u00ac[^\W\d_]+)*|\d+(?:\.ten)?|\u00ac",re.sub("[̄]","̄",c))
rw={norm(w) for w in W}
for t in toks:
    if t=='\u00ac': continue
    p=t.split('\u00ac'); k=0
    while k<len(p):
        if k+1<len(p) and norm(p[k]+p[k+1]) in rw|{'uestphalie','louis'} or k+1<len(p) and norm(p[k]) not in rw: K.append(p[k]+p[k+1]);k+=2
        else: K.append(p[k]);k+=1
def spell(s):
    s=norm(s); s=re.sub('^(cit)oien$',r'\1',s);s=re.sub('^prem(ier|iers|iere)$','prem',s)
    s=re.sub('ait$','oit',s);s=re.sub('aient$','oient',s);s=re.sub('ais$','ois',s);s=re.sub('ents$','ens',s);s=re.sub('ants$','ans',s)
    s={'stouttgardt':'stuttgart','stouckard':'stuttgart','stuttg':'stuttgart','louisbourg':'ludwigsburg','ludwigsburg':'ludwigsburg','uuerttemberg':'uurtemberg'}.get(s,s)
    s=re.sub('^uue?rt+emb(erg)?$','x',s); s=re.sub(r'(.)\1',r'\1',s)
    return {'mr':'m','monsieur':'m','min':'ministre','frederic':'x','repbl':'rep','francaise':'fran','fracaise':'fran','alemands':'alemagne','uirtemb':'uirtemberg','couenir':'couenir'}.get(s,s)
R=[spell(w) if w[0] not in '<§' else w for w in W]; Kn=['§' if norm(w) in('norman','normann','talleirand') else spell(w) for w in K]
def sub(x,y):
    if x==y:return 0
    if x[0]=='<':return .9
    if x=='§' or y=='§':return 2.5
    import difflib
    q=difflib.SequenceMatcher(None,x,y).ratio(); return .4 if q>=.75 else .9 if q>.5 else 1.7
R2=['§' if norm(w)=='talleirand' or w=='§' else R[i] for i,w in enumerate(W)]
P=align(R2,Kn,sub,1.0,200); m={i:j for i,j in P if i is not None and j is not None}; seq=[(i,j) for i,j in P]
pos={i:k for k,(i,j) in enumerate(P) if i is not None}
def anchor(w): # word without value: the words of the clear between the same two words on each side
    L=[i for i in range(w-1,-1,-1) if W[i]!='§' and W[i][0]!='<'][:2][::-1]; Q=[i for i in range(w+1,len(W)) if W[i]!='§' and (W[i][0]!='<')][:2]
    near=[m[i] for i in range(max(0,w-8),min(len(W),w+8)) if i in m]
    if not near: return ''
    KK=[(j,x) for j,x in enumerate(Kn) if x!='§' and min(near)-6<=j<=max(near)+6]
    for a in range(len(KK)-1):
        if [KK[a][1],KK[a+1][1]]==[R2[i] for i in L]:
            for b in range(a+3,min(a+9,len(KK)-1)):
                if [KK[b][1],KK[b+1][1]]==[R2[i] for i in Q]: return ' '.join(K[KK[z][0]] for z in range(a+2,b))
    return ''
def same(i): return i in m and R2[i]==Kn[m[i]]
def near_code(k): # an unmatched word of the clear beside a word without value belongs to that word
    return any(0<=z<len(P) and P[z][0] is not None and W[P[z][0]][0]=='<' and all(P[q][0] is None for q in range(min(k,z)+1,max(k,z))) for z in range(k-4,k+5))
rows=[]
for w,t in enumerate(W):
    g=[G[k] for k in cells.get(w,[])]
    if t=='§' or not any(x[2] in 'nwx?' for x in g): continue
    show=''.join(x[3] for x in g if x[2]!='c'); full=letters(t); mixed=any(x[2] in 'cs' for x in g)
    if any(x[2] in 'x?' for x in g): ok=False
    elif all(x[2] in 'w0' for x in g): ok=show[:4]==full[:4]
    elif any(x[2]=='c' for x in g):
        first=[x[2] for x in g if x[2]!='0'][0]; rest=''.join(x[3] for x in g if x[2] in'nws')
        if [x[2] for x in g if x[2]!='0'].count('c')>1: # clear, cipher, clear
            ok=rest in full
        else: ok=full.endswith(rest) if first=='c' else full.startswith(rest)
    else: ok=show==full or (any(x[2]=='w' for x in g) and full.startswith(show[:-1]) and len(full)-len(show)<3)
    # clear
    k=pos[w]; j=m.get(w); cl='';okc=False
    nb=[u for u in (w-2,w-1,w+1,w+2)]
    def left(k,d):
        out=[];k+=d
        while 0<=k<len(P) and len(out)<2:
            i,jj=P[k]
            if i is not None and W[i]!='§' and W[i][0]!='<' or i is None and Kn[jj]!='§' and not (0<k<len(P)-1 and near_code(k)): out.append(i is not None and jj is not None and R2[i]==Kn[jj])
            elif jj is None: pass
            k+=d
        return all(out)
    if t[0]=='<': cl=anchor(w); okc=bool(cl)
    elif j is not None:
        cl=K[j]; okc=same(w) and left(k,-1) and left(k,1)
    rows.append([next(x[0] for x in g if x[2] in 'nwx?'),t,'part' if mixed else 'whole',' '.join(x[1] for x in g),show,'key' if ok else 'clear' if okc else 'hole',cl])
tot=len(rows);kk=sum(x[5]=='key' for x in rows);cc=sum(x[5]=='clear' for x in rows)
print(f'words with cipher {tot}: key alone {kk} ({kk/tot:.1%}); with the clear of the time {kk+cc} ({(kk+cc)/tot:.1%}); holes left {tot-kk-cc}')
wh=[x for x in rows if x[2]=='whole'];k1=sum(x[5]=='key' for x in wh);c1=sum(x[5]=='clear' for x in wh)
print(f'of these, written wholly in cipher {len(wh)}: key alone {k1} ({k1/len(wh):.1%}); with the clear {k1+c1} ({(k1+c1)/len(wh):.1%})')
if len(sys.argv)>3: open(sys.argv[3],'w',encoding='utf8').write('no\tplace\tword\tin_cipher\tgroups\tletters\tread_by\tclear\n'+''.join(f'{i}\t'+'\t'.join(x)+'\n' for i,x in enumerate(rows,1)))
