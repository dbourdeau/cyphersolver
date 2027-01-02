import re, json, unicodedata
body=open('../github/issue_5901_body.md').read()
sec=body[body.index('## The letter to Bari'):body.index('## Count')]
paras=[b.strip() for b in sec.split('\n\n') if b.strip() and not b.strip().startswith('## ')]
words=[]
for pi,p in enumerate(paras):
    bold=False; ital=False; cur=''; cs=None
    def flush():
        global cur
        if cur:
            words.append(dict(i=len(words),p=pi,text=cur,bold=bold,ital=ital)); cur=''
    i=0
    while i<len(p):
        if p.startswith('**',i):
            flush(); bold=not bold; i+=2; continue
        if p[i]=='*':
            flush(); ital=not ital; i+=1; continue
        if p[i].isspace():
            flush(); i+=1; continue
        cur+=p[i]; i+=1
    flush()
def letters(t):
    t=t.replace('’','').replace("'",'')
    t=unicodedata.normalize('NFD',t)
    t=''.join(c for c in t if unicodedata.category(c)!='Mn')
    t=t.lower()
    return ''.join(c for c in t if c.isalpha())
def classify(w):
    t=w['text']
    if t=='¶': return 'para'
    if w['ital']: return 'clear'
    core=t
    if '?' in core: q=True
    else: q=False
    inner=re.findall(r'\[([^\]]*)\]',core)
    outside=letters(re.sub(r'\[[^\]]*\]','',core))
    if inner and not outside:
        if all(x=='..' for x in inner): return 'gap'
        return 'open'
    if inner and outside:
        if q: return 'partial_q'
        return 'partial'
    if not letters(core): return 'punct'
    if q: return 'doubt'
    return 'sure'
for w in words: w['cls']=classify(w)
# a '?' printed as its own token right after a bold word belongs to that word
for j,w in enumerate(words):
    if w['cls']=='punct' and '?' in w['text'] and j>0 and words[j-1]['cls'] in ('sure','partial'):
        words[j-1]['cls']='doubt' if words[j-1]['cls']=='sure' else 'partial_q'
        words[j-1]['q_separate']=True
        w['cls']='qmark_attached'
