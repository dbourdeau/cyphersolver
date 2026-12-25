"""Rebuilds decryption/ and reading/ and checks them against the files committed here (writes nothing).
  python3 merge.py        transcription/ + ../../key/zbpop444_v3.tsv -> decryption/ ; readers/L1 + readers/L2 -> reading/
The merge follows REGLE.md (step 5) and AVENANT-1.md: sure only when both readers give the same word, sure, on the same groups."""
import os, re, unicodedata
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIECES = 'g1 g3 p13 p21 p28 p33'.split()
KEY = {}
for l in open(os.path.join(B, '..', '..', 'key', 'zbpop444_v3.tsv'), encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if len(f) > 1 and not l.startswith('#'): KEY.setdefault(f[0], f[1])
CUT = dict(zip('abcde', range(1, 6)))
def dec(t):
    if '½' in t and t.rstrip('?') in KEY: return KEY[t.rstrip('?')] + ('?' if t.endswith('?') else '')
    q = '?' if t.endswith('?') else ''; t = t.rstrip('?')
    m = re.match(r'(\d+)([a-e]?)([xyz]?)$', t)
    if not m: return '[' + t + ']'
    g, s, z = m.groups()
    if z or int(g) >= 1970: return '·'
    v = KEY.get(g)
    if v is None or '?' in v: return '‹' + g + '›'
    if v == '[pytajnik]': return '?'
    v = re.sub(r'\s*\[lettre (.)\]', '', v).replace('— ', '-')
    return v + ('−' + str(CUT[s]) if s else '') + q
PUN={'.',',',':',';','?','·','!'}
def groupes(f):
    r=[]
    for l in open(f,encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        k,s=l.rstrip('\n').split(' ',1)
        for v in s.split(' | '): r.append((k,v.rstrip('*') if v!='*' else v,v.endswith('*')))
    return r
def lire(dec,lec):
    G=groupes(dec); i=0; out=[]; err=[]
    t=' '.join(l for l in open(lec,encoding='utf-8') if not l.startswith('#')).split()
    for w in t:
        while i<len(G) and G[i][1] in PUN: i+=1
        if w[0]=='@':
            if i<len(G) and G[i][0]!=w[1:]: err.append(f'{w} attendu, position {G[i][0]} ({G[i][1]}) apres {out[-1][0] if out else ""}')
            # resynchronise
            j=next((j for j,g in enumerate(G) if g[0]==w[1:]),i)
            if i<len(G) and G[i][0]!=w[1:]: i=j
            continue
        m=re.match(r'([?!~]?)(.*?)(?:/(\d+))?$',w); st={'':'S','?':'P','!':'I','~':'R'}[m[1]]; n=int(m[3] or 1); idx=[]
        while n and i<len(G):
            if G[i][1] in PUN:
                if G[i][1] !='·': err.append(f'ponctuation dans {w} ligne {G[i][0]}')
            else: idx.append(i); n-=1
            i+=1
        out.append((m[2].replace('_',' '),st,idx))
    while i<len(G) and G[i][1] in PUN: i+=1
    if i<len(G): err.append(f'reste a lire depuis {G[i]}')
    return G,out,err
def nz(s):
    s=s.lower().replace('ł','l'); s=''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() or c.isdigit()); return re.sub('[jy]','i',s)
def debut(w,vals):  # mot obtenu seulement en otant des lettres au debut
    W=nz(w)
    for v in vals:
        m=re.match(r'^(.*)−(\d)$',v)
        if not m: continue
        f=m[1].split('.')[0].lstrip('-').strip(); n=int(m[2])
        full=nz(f);
        if len(full)<=n: continue
        tete=full[:len(full)-n]; queue=full[n:]
        # radical : les terminaisons offertes comptent dans les lettres otees -> tout prefixe non vide accepte
        prefs=[full[:k] for k in range(len(full)-n,len(full)+1)]
        if '.' in m[1]: continue
        if not any(p in W for p in prefs) and queue in W: return True
    return False

bad = 0
for p in PIECES:
    t = [l.split() for l in open(f'{B}/transcription/{p}.txt', encoding='utf-8') if l.strip() and l[0] != '#']
    d = [k + ' ' + ' | '.join(dec(g.rstrip('*')) + ('*' if g.endswith('*') else '') for g in gs) for k, *gs in t]
    want = [l.rstrip('\n') for l in open(f'{B}/decryption/{p}.txt', encoding='utf-8') if l.strip() and l[0] != '#']
    same_d = d == want
    G,a,e1 = lire(f'{B}/decryption/{p}.txt', f'{B}/readers/L1/{p}.txt'); _,b,e2 = lire(f'{B}/decryption/{p}.txt', f'{B}/readers/L2/{p}.txt')
    mb = {tuple(x[2]): x for x in b}
    words=[];used=set();ret=[];dis=[]
    for w,s,ix in a:
        y=mb.get(tuple(ix))
        if y and nz(y[0])==nz(w) and s in'SP' and y[1] in 'SP':
            st='S' if s==y[1]=='S' else 'P'
            if st=='S' and debut(w,[G[k][1] for k in ix]): st='P'; ret.append(w)
            words.append((ix[0],w,st,ix)); used|=set(ix)
        elif s=='S' or (y and y[1]=='S' and s!='S'):
            if s=='S': words.append((ix[0],w,'P',ix)); used|=set(ix)
            elif y: words.append((ix[0],y[0],'P',ix)); used|=set(ix)
            dis.append((G[ix[0]][0],w+':'+s,(y[0]+':'+y[1]) if y else '/'.join(f'{q[0]}:{q[1]}' for q in b if set(q[2])&set(ix))))
        elif s!='I' or (y and y[1]!='I'): dis.append((G[ix[0]][0],w+':'+s,(y[0]+':'+y[1]) if y else '/'.join(f'{q[0]}:{q[1]}' for q in b if set(q[2])&set(ix))))
    for w,s,ix in b:
        if s=='S' and not set(ix)&used: words.append((ix[0],w,'P',ix)); used|=set(ix); dis.append((G[ix[0]][0],'(L1 autre)',w+':S'))
    for k,g in enumerate(G):
        if g[1] in PUN or k in used: continue
        words.append((k,g[1].split('.')[0] or g[1],'I',[k]))
    words.sort(); at={w[0]:w for w in words}; out=[];cur=None
    for k,g in enumerate(G):
        if g[1] in PUN:
            if g[1]!='·': out.append(g[1])
        elif k in at:
            _,w,s,ix=at[k]; w2=' '.join(w.split()); star='*' if any(G[j][2] for j in ix) else ''
            out.append(w2 if s=='S' else '{'+w2+'}' if s=='P' else '‹'+w2.replace(' ','_').strip('‹›')+'›')
    same_r = ' '.join(out) == open(f'{B}/reading/{p}.txt', encoding='utf-8').read().strip()
    bad += not (same_d and same_r and not e1 and not e2)
    print(p, 'decryption', 'OK' if same_d else 'DIFFERS', '| reading', 'OK' if same_r else 'DIFFERS')
raise SystemExit(1 if bad else 0)
