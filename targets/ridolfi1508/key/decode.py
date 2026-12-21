import sys
def load(p):
    k={}
    for l in open(p,encoding='utf8'):
        if l.startswith('#') or not l.strip(): continue
        f=l.rstrip('\n').split('\t'); k[f[0]]=f[1]
    return k
k=load(sys.argv[1])
for l in open(sys.argv[2],encoding='utf8'):
    l=l.split('#')[0].strip()
    if not l: continue
    lab,_,t=l.partition(':')
    print(lab, ' '.join(('·' if k[x]=='-' else k[x]) if x in k else '['+x+']' for x in t.split()))
