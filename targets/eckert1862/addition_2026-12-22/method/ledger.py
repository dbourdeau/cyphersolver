"""ledger.py: reads the volunteers' transcripts (bulk json of dmQuery) and cuts them into telegrams.
A telegram starts at a block (after a blank line) that has a heading: a place or station with a date, or an hour, in its
first two lines. A block without a heading at the top of a page is joined to the telegram before it."""
import json,re,hashlib,os
D='sources/raw/eckert_dana_2026-12-21/bulk/'; D2='sources/raw/cipher_no10_2026-12-22/'
MON=r"(?:Jan|Feb|Mar|Mch|Apr|Apl|May|Jun|Jul|Jly|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?"
HEAD=re.compile(r"(\b"+MON+r"\s*['\"“”]?\s*\d{1,2})|(\bWash[a-z']*\b.{0,14}\bD\.? ?C)|(\bWashn\b)|(\b\d{1,2}[.: ]?\d{0,2}\s*[AaPp]\.? ?[Mm]\b.{0,30}\d)|(\b"+MON+r".{0,14}186\d)")
def clean(t):
    t=re.sub(r'<deletion>.*?</deletion>','',t,flags=re.S); return re.sub(r'</?[a-z]+/?>','',t)
def load(name):
    f=D+name+'.json'
    if not os.path.exists(f): f=D2+name+'.json'
    d=json.load(open(f)); d=d['records'] if isinstance(d,dict) else d
    return sorted(d,key=lambda r:int(r['pointer']))
def telegrams(name):
    out=[]
    for r in load(name):
        t=r.get('transc'); t=t if isinstance(t,str) else ''
        blocks=[b.strip() for b in re.split(r'\n[ \t]*\n+',clean(t)) if b.strip()]
        for i,b in enumerate(blocks):
            top=' '.join(b.split('\n')[:3])
            h=bool(HEAD.search(top)); prev_short=out and len(out[-1]['text'].split())<14 and out[-1]['pages'][-1]==r['title']
            if (not h or prev_short) and out and (i==0 or prev_short or len(b.split())<200) and not (h and not prev_short):
                out[-1]['text']+='\n'+b
                if out[-1]['pages'][-1]!=r['title']: out[-1]['pages'].append(r['title']); out[-1]['ptr'].append(str(r['pointer']))
            else: out.append(dict(pages=[r['title']],ptr=[str(r['pointer'])],text=b,ledger=name))
    k={}
    for x in out:
        p=x['ptr'][0]; k[p]=k.get(p,0)+1; x['id']=f"{name[5:]}-{p}-{k[p]}"
    return out
M10=set('abel austria argyle adverb blanchard bethune udder udders umber umbers tappan taunton mohawk quarrel quorum'.split())
M9=set('applause abortion axis arabia wiley windham walnut walpole relay roanoke soap snow neptune negus pagoda pagan'.split())
norm=lambda s:re.findall(r"[a-z0-9]+",re.sub(r'(\w)\s*[-=]\s*[-=]?\s+(?=[a-z])',r'\1',s).lower())
def book(text):
    w=set(norm(text)); a,b=len(w&M10),len(w&M9)
    if re.search(r'\bno\.? ?10\b|\(10\)',' '.join(text.split('\n')[:3]),re.I): a+=3
    return '10' if a>b else '9' if b>a else 'mixed' if a else 'none'
