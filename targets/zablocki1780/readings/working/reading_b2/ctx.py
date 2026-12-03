import re,sys
key={}
for l in open('<workdir>/zablocki1780/key/key_v6_3.tsv',encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    t=l.rstrip('\n').split('\t')
    if t[0]=='code': continue
    key[t[0]]=t
d=sys.argv[1]; pats=sys.argv[2:]
for l in open(f'<workdir>/zablocki1780/stamp_read_b2_part2/CIPHER_No{d}.txt',encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    l=re.sub(r'\{[^}]*\}',' [clear] ',l.split(' #')[0]); t=l.split()
    if pats and not any(t[0].endswith(p) or p in t[1:] or any(g.replace('?','').replace('_','').lstrip('^~')==p for g in t[1:]) for p in pats): continue
    out=[]
    for g in t[1:]:
        c=g.lstrip('^~').replace('?','').replace('_','')
        v=key.get(c) or key.get(re.sub(r'[a-z]$','',c))
        out.append(f"{g}={v[1]+'/'+v[2] if v else '-'}")
    print(t[0],' '.join(out))
