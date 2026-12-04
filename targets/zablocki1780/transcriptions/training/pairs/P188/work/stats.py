import sys,re,collections
key={}
for l in open('<workdir>/zablocki1780/key/key_v6_1.tsv',encoding='utf-8'):
    if l.startswith('#') or l.startswith('code\t'): continue
    p=l.rstrip('\n').split('\t'); key[p[0]]=(p[1],p[2])
def norm(v):
    import unicodedata
    v=''.join(c for c in unicodedata.normalize('NFD',v.lower()) if unicodedata.category(c)!='Mn')
    return re.sub(r"[^a-z?.,:;]",'',v)
conf=collections.Counter(); n=0; new={}; confl={}; vals=collections.defaultdict(set); lines=0
for l in open(sys.argv[1],encoding='utf-8'):
    if l.startswith('#'): continue
    lines+=1
    for t in l.split('|',1)[1].split():
        m=re.match(r'^(~|≈)?(\d+[a-z]?)=(.*)/([SPTXN])$',t)
        assert m,t
        n+=1; c=m.group(2); v=m.group(3); f=m.group(4); conf[f]+=1
        vals[c].add((v,f))
        if c not in key: new.setdefault(c,[]).append(v+'/'+f)
        elif f in 'SPT' and key[c][1]!='N' and norm(v)!=norm(key[c][0]): confl.setdefault(c,set()).add('%s/%s vs key %s/%s'%(v,f,key[c][0],key[c][1]))
        elif f in 'SPT' and key[c][1]=='N': confl.setdefault(c,set()).add('%s/%s (key has no value, N)'%(v,f))
print('lines',lines,'groups',n,dict(conf),'distinct codes',len(vals))
print('NEW codes',len(new)); 
for c in sorted(new,key=lambda x:int(re.sub(r'\D','',x))): print('  ',c,sorted(set(new[c])))
print('DIFFER from key',len(confl))
for c in sorted(confl,key=lambda x:int(re.sub(r'\D','',x))): print('  ',c,sorted(confl[c]))
print('codes with two values here:')
for c in vals:
    vs={norm(v) for v,f in vals[c] if f in 'SPT'}
    if len(vs)>1: print('  ',c,sorted(vals[c]))
