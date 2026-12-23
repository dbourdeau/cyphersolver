"""Telegram cutting, book choice, decoding. Shared by the tests and the reading."""
import csv,json,os,re
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MON=dict(jan=1,feb=2,mar=3,mch=3,apr=4,may=5,jun=6,jul=7,aug=8,sep=9,oct=10,nov=11,dec=12)
DATE=re.compile(r"\b(Jan|Feb|Mar|Mch|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?,? *(\d{1,2})(?:st|nd|d|rd|th)?\b",re.I)
def load5():
    k={}; order=[]
    for r in csv.DictReader(open(H+'/cle/key_book5_mssEC51.tsv',encoding='utf8'),delimiter='\t'):
        m=[x.strip() for x in r['meaning'].split('|')]
        if r['page']=='1': m=[m[0]+' A.M.',m[0]+' P.M.']
        for i,w in ((0,r['left_word']),(1,r['right_word'])):
            k[w.lower()]=(m[min(i,len(m)-1)],int(r['page']))
    return k
def words1():
    s=set()
    for r in csv.DictReader(open(H+'/entree/key_book1_mssEC43.tsv',encoding='utf8'),delimiter='\t'):
        if (r['section'] or '').lower() in ('route','front matter','back matter'): continue
        for w in (r['left_word'],r['right_word']):
            if re.fullmatch(r"[A-Za-z']+",(w or '').strip()): s.add(w.strip().lower())
    return s
def words2(): return {r['word'].lower() for r in csv.DictReader(open(H+'/entree/key_book2_mssEC47.tsv',encoding='utf8'),delimiter='\t')}
SUF=('ing','ed','es','s','d')
def stem(w,S):
    w=w.lower()
    if w in S: return w,''
    for s in SUF:
        if w.endswith(s) and w[:-len(s)] in S: return w[:-len(s)],s
        if s in('ed','ing') and w.endswith(s) and w[:-len(s)]+'e' in S: return w[:-len(s)]+'e',s
    return None
def clean(t):
    t=re.sub(r'<deletion>.*?</deletion>','',t,flags=re.I|re.S); return re.sub(r'</?[a-z]+>','',t,flags=re.I)
def telegrams(which):
    if which=='21': P=[(p['title'],p['transc']) for p in json.load(open(H+'/entree/full21.json'))]
    else: P=[(r['title'],r['transc']) for r in map(json.loads,open(H+'/entree/6362.jsonl',encoding='utf8'))]
    out=[]
    for title,t in P:
        m=re.fullmatch(r'Page (\d+)',title)
        if not m or not t.strip(): continue
        for b in re.split(r'\n\s*\n',clean(t)):
            L=[x.strip() for x in b.split('\n') if x.strip()]
            if not L: continue
            h=next((i for i,x in enumerate(L[:4]) if DATE.search(x)),None)
            if h is None and out: out[-1]['body']+=L; continue     # continuation, or a telegram with no clear date
            d=DATE.search(L[h]) if h is not None else None
            out.append(dict(reg=which,page=int(m[1]),head=L[:h+1] if d else [],body=L[h+1:] if d else L,
                            mon=MON[d[1][:3].lower()] if d else None,day=int(d[2]) if d else None))
    for i,o in enumerate(out,1): o['id']=f"{which}-{i:02d}"
    return out
W=re.compile(r"[A-Za-z][A-Za-z']*")
def body_words(o): return W.findall(' '.join(o['body']))
def book(o,K,S1,S2):
    b=body_words(o); n=max(1,len(b))
    c=[sum(stem(w,S) is not None for w in b)/n for S in (K,S1,S2)]
    mark=sum(1 for w in b if (s:=stem(w,K)) and s[1]=='' and K[s[0]][1] in (1,2,4))
    return ('5' if c[0]>max(c[1:]) and mark>=3 else '1' if c[1]>=c[2] and c[1]>c[0] else '2' if c[2]>c[0] else '?'),c,mark
