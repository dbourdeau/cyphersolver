# print each cipher line with key_v6_1 values (read-only use of the key). usage: keyview.py groups.txt key.tsv
import sys,re
key={}
for l in open(sys.argv[2],encoding='utf8'):
    if l.startswith('#') or l.startswith('code'): continue
    p=l.rstrip('\n').split('\t'); key[p[0]]=(p[1],p[2],p[4])
n=0;unk=set()
for l in open(sys.argv[1],encoding='utf8'):
    loc,*gs=l.split(); out=[]
    for g in gs:
        n+=1; c=g.lstrip('~≈')
        if c in key: v,s,o=key[c]; out.append('%s=%s/%s%s'%(g,v,s,('{'+o+'}') if o else ''))
        else:
            b=re.sub('[a-z]$','',c)
            if b in key and b!=c: out.append('%s=<%s:%s/%s>'%(g,b,key[b][0],key[b][1]))
            else: out.append(g+'=??')
            unk.add(c)
    print(loc,' '.join(out))
print('groups',n,'not in key',len(unk))
