import re,os,math,collections
W=os.path.dirname(os.path.abspath(__file__))+'/'  # path made relative after the freeze
def norm(s):
    s=s.lower().replace('ç','c').replace('v','u').replace('j','i').replace('y','i')
    for a,b in zip('áéíóúñ','aeioun'): s=s.replace(a,b)
    s=re.sub(r'[^a-z]','',s); return re.sub(r'(.)\1+',r'\1',s)
def toks(f,prefix):
    o=[]
    for l in open(W+f):
        m=re.match(r'((?:%s)L\d+):\s*(.*)'%prefix,l)
        if not m: continue
        s=re.sub(r'\{[^}]*\}',' ',m.group(2))
        for t in s.split():
            t=t.rstrip('?').split('|')[0]; t=re.sub(r'\^.*','',t)
            if t.startswith('[') or t in ('about','4-5','signs','lost]'): t='?'
            if t in ('T','+'):
                if o and re.match(r'10\d$',o[-1]): o[-1]+='+'; continue
            if t=='4§': o+=['4','§']; continue
            o.append(t)
    return o
def clear(f):
    return norm(' '.join(l for l in open(W+f) if not l.startswith('#')))
def iscode(t): return bool(re.match(r'\d{3}',t)) or t.endswith('_') or len(t)>=3 and t.isalpha()
