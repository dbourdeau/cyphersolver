import re,unicodedata,csv
T=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','..','..','..','targets')+'/'
GR=re.compile(r"^(\d{1,3})([~v\":=+]?)(\?)?$")
def norm(w):
    w=unicodedata.normalize('NFKD',w.replace('ÿ','y').replace('œ','oe').replace('æ','ae')).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z]','',w)
def ftokens(text):
    """French tokens: split on space/hyphen/punct; apostrophe stays on left part."""
    text=text.replace('’',"'")
    out=[]
    for w in re.findall(r"[A-Za-zÀ-ÿœŒæÆ']+",text):
        parts=re.findall(r"[^']+'|[^']+",w)
        for p in parts:
            n=norm(p)
            if n: out.append((p,n))
    return out
def mark(g):
    m=GR.match(g); 
    return (int(m.group(1)),m.group(2)) if m else (None,None)
SECT={'~':('a','d'),'"':('d','i'),'v':('i','o'),'':('o','s'),':':('s','z')}
def in_section(letter,mk):
    if mk in SECT:
        lo,hi=SECT[mk]; return lo<=letter<=hi
    return None
def load_key(path,classes=None,source=''):
    K={}
    for r in csv.DictReader(open(path,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE):
        if classes and r.get('confiance') not in classes: continue
        v=r['valeur']
        if not v or v.startswith('?'): continue
        K[r['code']]=(v,r.get('confiance',''),source)
    return K
def prior_key():
    base=T+'bourdeaux1808/dudout/inv319-fr/'
    K=load_key(base+'KEY-FR-v1-opus.tsv',source='1808opus')
    K.update(load_key(base+'TABLE-FR-v1.tsv',source='1808v1'))
    K.update(load_key(T+'bourdeaux1808/key.tsv',source='1808high'))
    return K
def syll_splits(w,m):
    """candidate split of normalized word w into m pieces at plausible syllable boundaries"""
    V=set('aeiouy')
    b=[]
    for i in range(1,len(w)):
        # boundary before a consonant followed by vowel, or between two consonants, or vowel-vowel
        if w[i] not in V and i+1<len(w) and w[i+1] in V and w[i-1] in V: b.append(i)
        elif w[i] not in V and w[i-1] not in V and w[i]!='h' and not (w[i-1]+w[i] in ('ch','gn','ph','th','qu','bl','br','cl','cr','dr','fl','fr','gl','gr','pl','pr','tr','vr')): b.append(i)
        elif w[i] not in V and w[i-1] not in V and w[i-1]+w[i] in ('bl','br','cl','cr','dr','fl','fr','gl','gr','pl','pr','tr','vr','ch','ph','gn','th') and i-1>0 and w[i-2] in V: b.append(i-1)
    b=sorted(set(x for x in b if 0<x<len(w)))
    from itertools import combinations
    res=[]
    for c in combinations(b,m-1):
        pts=[0]+list(c)+[len(w)]
        res.append([w[pts[k]:pts[k+1]] for k in range(m)])
    if not res and m==2 and len(w)>=4:
        res=[[w[:k],w[k:]] for k in range(2,len(w)-1)]
    return res
