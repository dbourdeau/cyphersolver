import sys,re
key={}
for l in open('<workdir>/zablocki1780/key/key_v6_1.tsv',encoding='utf8'):
    if l.startswith('#') or l.startswith('code'): continue
    f=l.rstrip('\n').split('\t'); key[f[0]]=(f[1],f[2],f[4])
for l in open(sys.argv[1],encoding='utf8'):
    l=l.strip()
    if not l or l.startswith('#'): print(l); continue
    tag,rest=l.split('|',1)
    out=[]
    for g in rest.split():
        c=g.lstrip('~≈')
        b=re.match(r'\d+',c).group(0) if re.match(r'\d+',c) else c
        if c in key: v=key[c]; out.append('%s=%s/%s'%(g,v[0],v[1])+('{%s}'%v[2] if v[2] else ''))
        elif b in key: v=key[b]; out.append('%s=(%s:%s/%s)'%(g,b,v[0],v[1]))
        else: out.append(g+'=NEW')
    print(tag+'| '+'  '.join(out))
