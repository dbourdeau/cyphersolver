# Bibliothèque commune (python3 -I -B). Ne lit que les chemins qu'on lui passe.
import re, random
def split_top(s):
    out=[];cur='';d=0
    for c in s:
        if c=='{': d+=1
        if c=='}': d-=1
        if c=='.' and d==0: out.append(cur);cur=''
        else: cur+=c
    if cur: out.append(cur)
    return [t for t in out if t]
LINE=re.compile(r'^P(\d+)\.g(\d+)\s+\[([^\]]*)\]\s+(\S+)(.*)$')
def parse(path):
    """-> liste de groupes: dict(page,g,gloss,nums(list str),start(index dans le flux de la page),remarque)"""
    groups=[];pos={}
    for line in open(path,encoding='utf-8'):
        m=LINE.match(line.rstrip('\n'))
        if not m: continue
        p,g,gl,seq,rest=m.groups()
        if seq.endswith(')'): seq=seq[:-1]
        toks=split_top(seq)
        st=pos.get(p,0); pos[p]=st+len(toks)
        groups.append(dict(page=p,g=int(g),gloss=gl,nums=toks,start=st,rest=rest))
    return groups
def parse_nums_only(path):
    """flux de nombres sans glose (P112 filtré)"""
    groups=[];pos={}
    for line in open(path,encoding='utf-8'):
        m=re.match(r'^P(\d+)\.g(\d+)\s+(\S+)',line)
        if not m: continue
        p,g,seq=m.groups()
        if seq.endswith(')'): seq=seq[:-1]
        toks=split_top(seq);st=pos.get(p,0);pos[p]=st+len(toks)
        groups.append(dict(page=p,g=int(g),nums=toks,start=st))
    return groups
def norm_gloss(gl):
    g=gl.strip().casefold().replace('=','')
    return re.sub(r'\s+','',g)
def gloss_sure(gl):
    g=gl.strip()
    if g in ('—','-',''): return False
    if any(ch in g for ch in '?{}|+()') or 'biff' in g: return False
    return True
def nums_clean(nums): return len(nums)>0 and all(re.fullmatch(r'\d+',t) for t in nums)
def agreed_groups(ga,gb):
    """groupes où A et B ont même suite de nombres (nets) au même rang dans le flux, même glose normalisée, sûre des deux côtés"""
    idx={(g['start'],tuple(g['nums'])):g for g in gb}
    out=[]
    for a in ga:
        if not nums_clean(a['nums']): continue
        b=idx.get((a['start'],tuple(a['nums'])))
        if b is None: continue
        if not (gloss_sure(a['gloss']) and gloss_sure(b['gloss'])): continue
        if norm_gloss(a['gloss'])!=norm_gloss(b['gloss']): continue
        out.append(dict(page=a['page'],g=a['g'],nums=a['nums'],gloss=norm_gloss(a['gloss'])))
    return out
def learn(groups):
    """-> (words{num:word}, letters{num:letter}, details)"""
    from collections import Counter,defaultdict
    wv=defaultdict(Counter); lv=defaultdict(Counter); n_a=n_b=n_c=0
    for g in groups:
        k=len(g['nums']); G=g['gloss']
        if k==1: wv[g['nums'][0]][G]+=1; n_a+=1
        elif k==len(G):
            n_b+=1
            for n,ch in zip(g['nums'],G): lv[n][ch]+=1
        else: n_c+=1
    def maj(d):
        out={}
        for n,c in d.items():
            top=c.most_common()
            if len(top)>1 and top[0][1]==top[1][1]: continue
            out[n]=top[0][0]
        return out
    return maj(wv),maj(lv),dict(a=n_a,b=n_b,c=n_c,wv=wv,lv=lv)
def score(words,letters,test):
    """strict: chaque nombre connu est un point; correct si prédiction == glose (mot) ou lettre alignée (longueur égale)."""
    known=correct=total=0
    for g in test:
        k=len(g['nums']);G=g['gloss'];total+=k
        for i,n in enumerate(g['nums']):
            if k==1:
                v=words.get(n, letters.get(n))
                if v is None: continue
                known+=1; correct+= (v==G)
            else:
                if n in letters:
                    known+=1; correct+= (len(G)==k and letters[n]==G[i])
                elif n in words:
                    known+=1
    return known,correct,total
def permute(table,rng):
    keys=sorted(table,key=lambda x:int(x)); vals=[table[k] for k in keys]; rng.shuffle(vals)
    return dict(zip(keys,vals))
def witnesses(words,letters,test,n=200,seed=20261221):
    rng=random.Random(seed);res=[]
    for _ in range(n):
        w=permute(words,rng);l=permute(letters,rng)
        res.append(score(w,l,test))
    return res
