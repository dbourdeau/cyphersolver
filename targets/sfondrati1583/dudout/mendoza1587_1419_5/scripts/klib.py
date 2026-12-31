"""Six published keys behind one notation (copies/SIGNS.md), and the syllable-agreement measure of PROTOCOL.md.
Notation: base, right marks (| + e @ . :), marks above (' ^ ! * ~ _ v " %), marks below (, ; =)."""
import re,json,random,unicodedata,importlib.util,pathlib
from collections import Counter
H=pathlib.Path(__file__).resolve().parent.parent
TOK=re.compile(r"^(\d+|[A-Za-zΔ{]+?)([|+@.:e]*)(['^!*~_%\",;=]*)$")
def norm(s):
    s=unicodedata.normalize('NFD',s.lower().replace('ç','z')); s=''.join(c for c in s if 'a'<=c<='z')
    s=s.replace('v','u').replace('j','i').replace('y','i').replace('h','').replace('ss','s').replace('ce','ze').replace('ci','zi').replace('x','i')
    return s
def split(t):
    t=t.replace('?','')
    if '°' in t: return None
    m=TOK.match(t)
    return m.groups() if m else (t,'','')
def iscode(t):
    p=split(t); return bool(p and re.fullmatch(r'[A-Za-z]{2,}',p[0]))
# ---- each key: dict T (base -> value, the part that the controls shuffle) and a rule f(base,right,above,T) -> letters or None
def coda(v,marks,table):
    for c in marks:
        if c not in table: return None
        v+=table[c]
    return v
def k_cg13():
    T={}
    for l in open(H/'depot/key_cg13_partial.tsv',encoding='utf-8'):
        if l.startswith('#') or '\t' not in l: continue
        s,v=l.rstrip('\n').split('\t')[:2]
        if re.fullmatch(r'\d+|[a-z]',s) and v!='n' and not v.startswith('+'): T[s]=re.sub(r'[^a-zç].*','',v.replace('ze(r)','ze'))
    T['105']='ze'; T['46']='que'
    def f(b,r,a,T):
        v=T.get(b)
        if v is None: return None
        for c in a:                       # above: stroke = r after the onset, bar = doubled l
            if c=="'" and len(v)>1: v=v[0]+'r'+v[1:]
            elif c in '~_' and v[0]=='l': v='l'+v
            elif c in '*"!': pass
            else: return None
        return coda(v,r,{':':'n','.':'s','+':'r'})
    return T,f
def k_struct(path,cg=False):
    B,Mk,S={},{},{}
    for l in open(path,encoding='utf-8'):
        if l.startswith('#') or '\t' not in l: continue
        k,s,v=l.rstrip('\n').split('\t')[:3]
        if k in('base','vowel','cons'): B[s]=v
        elif k=='mark': Mk[s]=v
        elif k=='sup': S[s]=v
    S2={{"'":"'",'^':'^','v':'%','_':'_','`':'`'}[k]:v for k,v in S.items()}
    def f(b,r,a,T):
        ul='=' in a; a=a.replace('=',''); v=T.get(b+'=') if ul else None
        if v is None: v=T.get(b)
        if v is None or len(r)>1: return None
        if r: 
            if r not in Mk: return None
            v+=Mk[r]
        if '"' in a: v+=v; a=a.replace('"','')
        return coda(v,a.replace('~','_'),S2)
    return B,f
def k_cg12():
    sp=importlib.util.spec_from_file_location('dec',H/'depot/decrypt.py'); D=importlib.util.module_from_spec(sp); sp.loader.exec_module(D)
    tb=D.load_key_tables(H/'depot/key_cg12.tsv')
    for a,b in zip(tb,D.load_key_tables(H/'depot/key_cg12_addendum.tsv')): a.update(b)
    vm,cm,co,ex,nu=tb; T={('c',k):v for k,v in co.items()}; T.update({('x',k):v for k,v in ex.items() if re.fullmatch(r"[\dA-Za-zΔ{ℓ]\d?",k)})
    fixed={k:v for k,v in ex.items() if ('x',k) not in T}
    GR={'4|':'41','4@':'46','5@':'56','D|':'Di'}
    def f(b,r,a,T):
        if '=' in a or '~' in a or '_' in a: return None
        a=''.join(sorted(set(a.replace('!',':')),key="*:',^;%\"".index)); c=b+r; c=GR.get(c,c)
        if ';' in a: return None
        X=dict(fixed); X.update({k[1]:v for k,v in T.items() if k[0]=='x'}); C={k[1]:v for k,v in T.items() if k[0]=='c'}
        if b=='7' and c+a not in X: pass
        ok,x=D.decode_token(c+a,vm,cm,C,X,nu); return x.replace('*','') if ok else None
    return T,f
def k_bin():
    d=json.load(open(H/'depot/key_binasco1592.json',encoding='utf-8')); T={}
    for k,(c,o) in d['rows'].items():
        for i in range(5): T[str(int(k)+i)]=c+('aeiou'[i] if o=='F' else 'uoiea'[i])
    for i in range(5): 
        if d['rows']['70'][1]=='R': T[str(70+i)]='qu'+['','o','i','e','a'][i]
    T.update(d['extra_numbers']); T.update(d['signs'])
    def f(b,r,a,T):
        v=T.get(b)
        if v is None: return None
        for c in a:
            if c in '~_=' and v[0]=='l': v='l'+v
            elif c=='^': v+='s'
            elif c=='!' and b=='4': v+='l'
            elif c in "'*": pass
            elif c=='%': v=v[0]+'r'+v[1:]
            else: return None
        return coda(v,r,{'.':'n',':':'r'})
    return T,f
def k_cp39():
    T={}
    for l in open(H/'depot/key_cp39.tsv',encoding='utf-8'):
        s,v=l.split('\t')[:2]
        if s.isdigit(): T[s]=v
    return T,lambda b,r,a,T:T.get(b)
KEYS={'cg13':k_cg13,'cg12':k_cg12,'cp30':lambda:k_struct(H/'depot/key_cp30.tsv'),'genoa1577':lambda:k_struct(H/'depot/key_genoa1577.tsv'),'binasco1592':k_bin,'cp39':k_cp39}
def dec(t,T,f):
    p=split(t)
    if p is None: return None
    b,r,a=p
    if len(b)>1 and b[-1]=='e' and b[:-1].isdigit(): b,r=b[:-1],'e'+r
    return f(b,r,a,T)
def rows(path):
    o=[]
    for l in open(path,encoding='utf-8'):
        if '\t' not in l: continue
        a,b=l.rstrip('\n').split('\t',1); r=[]
        for part in re.split(r'(<[^>]*>)',b):
            if part.startswith('<'): r.append(None); continue
            r+=[t for t in part.split() if '°' not in t and t!='/']
        o.append((a,r))
    return o
# ---- agreement
SHORT=set('esta este esto essa esse des della dello del dela quan tal cual qual cada fue sea son sera an at as ora oi ia aca alla cosa mal mar rei paz fin gran otra otro vno una vn sin sido voi va van uan ua ir iua dio dia dado e da den dan di dia ella ello les nos vos os asi aun a de la el que i en lo los las se no su por con un es al del me o si le mi sus mas una ia o les ni tan dos ser ai dar uer son sin aun muy mui bien solo todo'.split())
MINBIG=5; RUN=5; LONG=4
class Lex:
    def __init__(s,skip=()):
        c=Counter(norm(w) for w in re.findall(r"[^\W\d_]+",(H/'depot/quijote.txt').read_text(encoding='utf-8',errors='replace')))
        s.W={w for w,n in c.items() if n>=1 and len(w)>=4}|set((H/'depot/words4.txt').read_text().split())|{norm(w) for w in SHORT}
        s.W|={w for w in (H/'depot/words_es.txt').read_text().split() if len(w)>=MINBIG}
        for p in sorted((H/'depot').glob('lex_*')):
            if any(x in p.name for x in skip): continue
            t='\n'.join(l for l in p.read_text(encoding='utf-8').split('\n') if not l.startswith('#'))
            s.W|={norm(w) for w in re.findall(r"[^\W\d_]+",t) if len(norm(w))>=4}
    def ok(s,g,cuts=None):
        """words may begin and end only at a sign boundary (cuts). letters of g lying in dictionary words under the best cut; a word costs 1.5, an uncovered letter 1. A short word (<4) counts only beside another word"""
        n=len(g); b=[0.0]+[1e9]*n; p=[0]*(n+1)
        for i in range(1,n+1):
            b[i]=b[i-1]+1; p[i]=i-1
            if cuts is not None and i not in cuts: continue
            for l in range(1,min(i,16)+1):
                if (cuts is None or i-l in cuts) and g[i-l:i] in s.W:
                    c=b[i-l]+(0.9 if l>=4 else 0.7+0.1*(l==1))
                    if c<b[i]-1e-9: b[i]=c; p[i]=i-l if l>1 else -(i-1)-1
        cov=[0]*n; ws=[]; i=n
        while i>0:
            j=p[i]
            if j<0: j=-j-1; ws.append((j,i,1))
            else: ws.append((j,i,1 if i-j>1 else 0))
            i=j
        ws.reverse(); k=0
        while k<len(ws):                      # a run of touching words counts if it holds a word of 4+ letters, or 6+ letters in all
            if not ws[k][2]: k+=1; continue
            e=k
            while e<len(ws) and ws[e][2]: e+=1
            if any(y-x>=LONG for x,y,_ in ws[k:e]) or ws[e-1][1]-ws[k][0]>=RUN or (ws[k][0]==0 and ws[e-1][1]==n):
                for q in range(ws[k][0],ws[e-1][1]): cov[q]=1
            k=e
        return cov
def agreement(R,T,f,L):
    """share of the non-code signs whose letters all lie in recognised words; a sign without value does not agree; code groups cut the text and are not counted"""
    n=ok=val=0; seg=[]
    def close():
        nonlocal ok
        s='';own=[]
        for x in seg: s+=x
        # normalise with a map back to the signs
        g='';own=[]
        full=norm(s)
        # sign boundaries after normalisation: normalise prefixes
        cut=[len(norm(''.join(seg[:k]))) for k in range(len(seg)+1)]
        c=L.ok(full,set(cut))
        for k in range(len(seg)):
            a,b=cut[k],max(cut[k+1],cut[k]); ok+=(all(c[a:b]) if b>a else 1)
        seg.clear()
    for _,ts in R:
        for t in ts:
            if t is None or iscode(t): close(); continue
            n+=1; v=dec(t,T,f) if '[' not in t else None
            if v is None: close()
            else: val+=1; seg.append(v)
    close(); return ok/max(val,1),val/max(n,1),n
def shuffled(T,rng):
    ks=sorted(T,key=str); vs=[T[k] for k in ks]; w=vs[:]; rng.shuffle(w); return dict(zip(ks,w))
def show(R,T,f):
    for a,ts in R: print(a,' '.join('/' if t is None else (dec(t,T,f) or f'[{t}]') for t in ts))
