"""replay.py : decode the two blind copies of 1 January 2027 with second_key/key_v3.tsv and count the 196 words. Rule: second_key/FREEZE.md"""
import re,csv,difflib,unicodedata,random,json,os
H=os.path.dirname(os.path.abspath(__file__)); V=H+'/second_key/'
def nz(s): 
    s=s.lower().replace('ñ','\x01'); s=''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() or c=='\x01'); return s.replace('\x01','ñ').replace('v','b')
key={r[0]:r[1] for r in csv.reader(open(V+'key_v3.tsv',encoding='utf-8'),delimiter='\t') if r[0]!='shape'}
MAP=json.load(open(V+'own_labels.json'))
def copy(f,m):
    R={}
    for l in open(f,encoding='utf-8'):
        q=re.match(r'row (\d+):(.*)',l)
        if not q: continue
        out=[]
        for t in re.sub(r'\{[^}]*\}',' ',q[2]).split():
            if t in '/.-–—=…...' : continue
            b=re.match(r'([A-Za-z0-9]+)',t)
            if not b: 
                if t.startswith('!') or t.startswith('?'): out.append('!')
                continue
            out.append(m.get(b[1],b[1])+('~' if re.search(r'[?!]',t) else ''))
        R[int(q[1])]=out
    return R
C1,C2=(copy(f'{V}copy_{i}.txt',MAP[str(i)]) for i in(1,2))
def al(ref,x):
    h=[None]*len(ref); 
    for op,a,b,c,d in difflib.SequenceMatcher(None,ref,x,autojunk=False).get_opcodes():
        if op=='equal' or (op=='replace' and b-a==d-c): h[a:b]=x[c:d]
    return h
# cold reader's frozen stream by word, positional.tsv
P=list(csv.DictReader(open(H+'/evidence/strict_2026-12-12/positional.tsv',encoding='utf-8'),delimiter='\t'))
NEW={'49':'ella','74':'Graña','160':'Chaves'}; HOLE={'113','132','179','36'}
def words(C,key):
    """for each word: decode of this copy, by aligning the copy's values with the whole expected text"""
    exp=[];own=[]
    for w in P:
        t=nz(NEW.get(w['id'],w['prior_es'].strip('[]')))
        for i,c in enumerate(t): exp.append(c); own.append(w['id'])
    raw=[s for r in range(1,22) for s in C[r]]; sg=[s.rstrip('~') for s in raw]; dec=[];src=[]
    for i,s in enumerate(sg):
        for c in (key.get(s,'#').split('|')[0] or '#'): dec.append(c); src.append(i)
    got={w['id']:[] for w in P}; last=None
    for op,a,b,c,d in difflib.SequenceMatcher(None,exp,dec,autojunk=False).get_opcodes():
        if op=='equal':
            for k in range(b-a): got[own[a+k]].append((dec[c+k],src[c+k]))
        elif op=='replace':
            for k in range(d-c): got[own[min(a+k,b-1)]].append((dec[c+k].upper(),src[c+k]))
        elif op=='insert':
            i=own[a-1] if a else own[0]
            nx=str(int(i)+1)                      # signs after a word whose neighbour has no wording belong to that neighbour
            if nx in got and nx not in own and (a==len(own) or own[a]!=i): i=nx
            got[i]+=[(''.join(dec[c:d]).upper() if k==c else '',src[k]) for k in range(c,d)]
    return {k:''.join(x for x,_ in v) for k,v in got.items()},{k:[raw[i] for i in dict.fromkeys(z for _,z in v)] for k,v in got.items()}
def run(key):
    o=[]
    (d1,s1),(d2,s2)=words(C1,key),words(C2,key)
    for w in P:
        t=nz(NEW.get(w['id'],w['prior_es'].strip('[]'))); a,b=d1[w['id']],d2[w['id']]; cold=w['cipher']
        e1,e2=a==t,b==t; o.append((w,t,a,b,e1,e2,s1[w['id']],s2[w['id']]))
    return o
# --- interface of docs/_replay.py: reads positional.tsv as written by this script; changes no count ---
DIVIDED=True; POLYPHONY={}                     # the sign for b also stands for v; a v is marked in the reading and not counted
SOURCES={'key':'second_key/key_v3.tsv','transcription':'second_key/copy_1.txt, second_key/copy_2.txt','reading':'positional.tsv, column word'}
def _rows(): return list(csv.DictReader(open(H+'/positional.tsv',encoding='utf-8'),delimiter='\t'))
def _lab(r): return f"w{int(r['id']):03d} r{r['row']}"
def mechanical():
    """signs of the copy that spells the word (copy 1 when both do or neither does) with the values of the key"""
    out=[]
    for r in _rows():
        c='copy2' if nz(r['decode2'])==nz(r['word'])!=nz(r['decode1']) else 'copy1'
        out.append((_lab(r),[[(x.rstrip('~'),(key.get(x.rstrip('~')) or '').split('|')[0] or None) for x in r[c].split()]]))
    return out
def _v(r):
    """the word with every v that the signs give as b in brackets"""
    w=r['word'].strip('[]'); return ''.join(f'[{c}]' if c.lower()=='v' else c for c in w)
def reading(): return {_lab(r):r['word'].strip('[]') if r['result'].startswith('read') else _v(r) if r['result'].startswith('spelled') else '[…]' for r in _rows()}
if __name__=='__main__':
    o=run(key); out=[]
    n=[0]*5; bv=0; clear=0
    for w,t,a,b,e1,e2,s1,s2 in o:
        h=w['id'] in HOLE
        cold_ok=w['status']=='exact'
        # third voice: the cold copy spells the word with its own frozen key, and so agrees with the copy that reads it
        st='hole (declared)' if h else 'read, both copies' if e1 and e2 else 'read, one copy and the cold copy' if (e1 or e2) and cold_ok else 'one copy only' if e1 or e2 else 'not read'
        r=st.startswith('read'); n[1]+=e1 and not h; n[2]+=e2 and not h; n[3]+=st=='read, both copies'
        ob=NEW.get(w['id'],w['prior_es'].strip('[]')).lower(); usesv=r and 'd' in [x.rstrip('~') for x in s1+s2] and 'v' in ob; bv+=usesv
        if usesv: st='spelled with b for v, not counted'                       # as in the count of 12 December 2026
        n[0]+=st.startswith('read'); clear+=st=='read, both copies' and not any('~' in x for x in s1+s2)
        out.append([w['id'],w['row'],w['status'],NEW.get(w['id'],w['prior_es'].strip('[]')),' '.join(s1),a,' '.join(s2),b,st])
    print('read by rule',n[0],'of',len(P),round(n[0]/len(P),4),'| copy 1 alone',n[1],'| copy 2 alone',n[2],'| both, with b for v',n[3],'| b for v, not counted',bv,'| with no sign marked doubtful by either copyist',clear)
    csv.writer(open(H+'/positional.tsv','w',encoding='utf-8'),delimiter='\t',lineterminator='\n').writerows([['id','row','status_before','word','copy1','decode1','copy2','decode2','result']]+out)
    for x in out:
        if not x[8].startswith('read'): print(x[0],x[1],x[2],x[3],'|',x[4],x[5],'|',x[6],x[7],'|',x[8])
    new=['5','s','6','0','l','g','v']; best=[]; random.seed(1)
    for _ in range(200):
        v=[key[k] for k in new]; random.shuffle(v); k2=dict(key,**dict(zip(new,v)))
        if all(k2[k]==key[k] for k in new): continue
        best.append(sum(1 for w,t,a,b,e1,e2,_,_ in run(k2) if e1 and e2 and w['id'] not in HOLE))
    print('control, both copies:',n[3],'against best',max(best),'mean',sum(best)/len(best),'of',len(best))
