import re,sys,glob
key={}
for l in open('<workdir>/zablocki1780/key/key_v6_3.tsv',encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    t=l.rstrip('\n').split('\t')
    if t[0]=='code': continue
    key[t[0]]=t
def sk(c):
    m=re.match(r'(\d+)([a-z]*)',c); return (int(m.group(1)),m.group(2))
codes=sorted(key,key=sk)
def show(c,n=6):
    k=sk(c)
    lo=[x for x in codes if sk(x)<k and key[x][2] in 'SPT' and key[x][1] not in ('?','')][-n:]
    hi=[x for x in codes if sk(x)>k and key[x][2] in 'SPT' and key[x][1] not in ('?','')][:n]
    own=key.get(c)
    f=lambda x: f"{x}={key[x][1]}/{key[x][2]}"
    print(f"## {c} own={own[1:5] if own else None}\n   < {' '.join(f(x) for x in lo)}\n   > {' '.join(f(x) for x in hi)}")
if __name__=='__main__':
    n=int(sys.argv[1]); 
    for c in sys.argv[2:]: show(c,n)
