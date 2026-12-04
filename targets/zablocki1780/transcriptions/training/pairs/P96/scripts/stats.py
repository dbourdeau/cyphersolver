import sys,csv,re,collections
f=sys.argv[1]
K={}
for r in csv.reader(open('<workdir>/zablocki1780/key/key_v6_1.tsv',encoding='utf-8'),delimiter='\t'):
    if not r or r[0].startswith('#') or r[0]=='code': continue
    K[r[0]]=(r[1],r[2],r[4])
import unicodedata
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if c.isalpha()); return s
cnt=collections.Counter(); n=0; lines=0; new=set(); conf=[]; per=collections.Counter(); under=0; lettered=0
for l in open(f,encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    lines+=1; head,body=l.split('|',1); per[head.split()[1].split(':')[0]+head.split()[1].split(':')[1][0]]+=len(body.split())
    for i,t in enumerate(body.split(),1):
        m=re.fullmatch(r'(~?)(\d+[a-z]?)=(.+)/([SPTXN])',t)
        if not m: print('BAD',head,t); continue
        n+=1; u,c,v,cf=m.groups(); cnt[cf]+=1; under+=bool(u); lettered+=c[-1].isalpha()
        if c not in K: new.add(c)
        elif cf in 'SPT' and K[c][1]!='N':
            kv=[norm(K[c][0])]+[norm(x) for x in K[c][2].split('|') if x]
            nv=norm(v)
            if nv not in kv and not any(nv and x and (nv.startswith(x) or x.startswith(nv)) for x in kv[:1]):
                conf.append((head.split()[1],i,c,v,cf,K[c][0],K[c][1],K[c][2]))
print('lines',lines,'groups',n,dict(cnt),'underlined',under,'lettered',lettered); print('per page',dict(per))
print('new codes vs key_v6_1:',len(new)); print(' '.join(sorted(new,key=lambda x:(int(re.sub(r'\D','',x)),x))))
print('value differences vs key_v6_1 (S/P/T tokens; key value not N):',len(conf))
for c in conf: print('  %s/%d %s here=%s/%s key=%s/%s other=%s'%c)
