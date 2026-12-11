import sys,re,collections,unicodedata
f=sys.argv[1]; rawf=sys.argv[2] if len(sys.argv)>2 else None
key={}
for r in open('<workdir>/zablocki1780/key/key_v6_1.tsv',encoding='utf-8'):
    if r.startswith('#') or r.startswith('code'): continue
    p=r.rstrip('\n').split('\t'); key[p[0]]=(p[1],p[2],p[4])
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); return ''.join(c for c in s if c.isalpha())
conf=collections.Counter(); n=0; lines=0; new={}; confl=[]; under=0; lett=0; perline={}
for l in open(f,encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    head,body=l.split('|'); lines+=1; toks=body.split(); perline[head.split()[1]]=[t.split('=')[0].lstrip('~') for t in toks]
    for t in toks:
        m=re.fullmatch(r'(~?)(\d+[a-z]?)=(.+)/([SPTXN])',t); assert m,t
        u,c,v,cf=m.groups(); n+=1; conf[cf]+=1; under+=bool(u); lett+=c[-1].isalpha()
        if c not in key: new.setdefault(c,[]).append(v+'/'+cf)
        elif cf in 'SPT':
            kv=key[c]; alts=[kv[0]]+(kv[2].split('|') if kv[2] else [])
            if kv[1]!='N' and not any(norm(a)==norm(v) or (norm(a) and norm(v) and (norm(a).startswith(norm(v)) or norm(v).startswith(norm(a)))) for a in alts):
                confl.append((c,v+'/'+cf,kv[0]+'/'+kv[1]))
print('lines',lines,'groups',n,dict(conf),'sum',sum(conf.values()),'underlined',under,'lettered',lett)
print('new codes vs key_v6_1:',len(new)); print(' '.join('%s=%s'%(k,'|'.join(sorted(set(v)))) for k,v in sorted(new.items(),key=lambda x:(int(re.sub(r'\D','',x[0])),x[0]))))
cs=collections.OrderedDict()
for c,v,k in confl: cs.setdefault((c,k),set()).add(v)
print('value conflicts:',len(cs))
for (c,k),v in cs.items(): print(' ',c,'here',sorted(v),'key',k)
if rawf:
    for l in open(rawf):
        p=l.split(); pg=p[0]; k='14s'+pg[:3]+':'+pg[3]+pg[4:]
        a=perline.get(k); b=[x.lstrip('~') for x in p[1:]]
        if a is None: print('MISSING',k); continue
        if len(a)!=len(b): print('COUNT',k,len(a),len(b))
        d=[(x,y) for x,y in zip(a,b) if x!=y]
        if d: print('changed',k,d)
