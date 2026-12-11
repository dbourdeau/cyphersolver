import sys,csv
key={}
for l in open('<workdir>/zablocki1780/key/key_v6_1.tsv',encoding='utf-8'):
    if l.startswith('#') or l.startswith('code\t'): continue
    p=l.rstrip('\n').split('\t'); key[p[0]]=(p[1],p[2],p[4])
n=0
for l in open(sys.argv[1]):
    t=l.split(); out=[]
    for g in t[1:]:
        n+=1
        g2=g.rstrip('?')
        if g2 in key: out.append('%s=%s/%s%s'%(g,key[g2][0],key[g2][1],('{'+key[g2][2]+'}') if key[g2][2] else ''))
        else:
            b=''.join(c for c in g2 if c.isdigit())
            out.append('%s=NEW%s'%(g,('(bare:%s/%s)'%key[b][:2]) if b in key else ''))
    print(t[0],' '.join(out))
print('groups',n)
