import sys,csv
key={}
for r in open('<workdir>/zablocki1780/key/key_v6_1.tsv',encoding='utf-8'):
    if r.startswith('#') or r.startswith('code'): continue
    p=r.rstrip('\n').split('\t'); key[p[0]]=(p[1],p[2],p[4])
for line in sys.stdin:
    out=[]
    for g in line.split():
        g0=g.lstrip('~')
        if g0 in key: v=key[g0]; out.append('%s=%s/%s%s'%(g,v[0],v[1],('{'+v[2]+'}') if v[2] else ''))
        else:
            import re
            b=re.sub('[a-z]$','',g0)
            if b in key: out.append('%s=(%s/%s)'%(g,key[b][0],key[b][1]))
            else: out.append(g+'=??')
    print(' '.join(out))
