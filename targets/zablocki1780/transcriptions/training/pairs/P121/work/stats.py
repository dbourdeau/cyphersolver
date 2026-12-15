import sys,re,unicodedata,collections
af=sys.argv[1]; tf=sys.argv[2] if len(sys.argv)>2 else None
key={}
for l in open('<workdir>/zablocki1780/key/key_v6_1.tsv',encoding='utf8'):
    if l.startswith('#') or l.startswith('code'): continue
    f=l.rstrip('\n').split('\t'); key[f[0]]=(f[1],f[2],f[4])
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return re.sub(r"[^a-z0-9]",'',s)
toks=[]; lines=0
for l in open(af,encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    lines+=1
    tag,rest=l.rstrip('\n').split(' | ')
    assert re.match(r'^\d+ 14s\d+:[LR]\d\d$',tag),tag
    for i,t in enumerate(rest.split(),1):
        m=re.match(r'^(~|≈)?(\d+[a-z]?)=(.+)/([SPTXN])$',t); assert m,(tag,t)
        toks.append((tag,i,m.group(1) or '',m.group(2),m.group(3),m.group(4)))
print('cipher lines',lines,'groups',len(toks))
c=collections.Counter(t[5] for t in toks); print('conf',dict(c),'sum',sum(c.values()))
print('underlined ~',sum(1 for t in toks if t[2]=='~'),' wavy',sum(1 for t in toks if t[2]=='≈'),' lettered',sum(1 for t in toks if t[3][-1].isalpha()))
if tf:
    tr=[]
    for l in open(tf,encoding='utf8'):
        if '|' in l: tr+= [g.lstrip('~') for g in l.split('|')[1].split()]
    al=[t[3] for t in toks]
    print('matches transcription file:',tr==al, len(tr),len(al))
    if tr!=al:
        for i,(a,b) in enumerate(zip(tr,al)):
            if a!=b: print(' diff at',i,a,b,toks[i][0]); 
codes=collections.OrderedDict()
for t in toks: codes.setdefault(t[3],[]).append(t)
new=[c for c in codes if c not in key]
print('distinct codes',len(codes),' not in key_v6_1 (exact code)',len(new))
newbare=[c for c in new if re.match(r'\d+',c).group(0) not in key]
print(' of these, bare number also absent:',len(newbare))
print('NEW:',' '.join('%s=%s/%s'%(c,codes[c][0][4],codes[c][0][5]) for c in new))
print('--- value conflicts with key_v6_1 (same exact code, both valued, normalised values not prefix-compatible; X and N tokens left out)')
n=0
for c,ts in codes.items():
    if c not in key or key[c][1]=='N' or key[c][0]=='?': continue
    kv=norm(key[c][0]); others=[norm(x) for x in key[c][2].split('|') if x]
    for v in sorted(set(t[4] for t in ts if t[5] in 'SPT')):
        nv=norm(v)
        if not nv or not kv: continue
        ok = nv==kv or nv.startswith(kv) or kv.startswith(nv) or nv.endswith(kv) or kv.endswith(nv)
        if not ok:
            n+=1; print(' %s: here %s (%s, %dx) | key %s/%s%s'%(c,v,'/'.join(sorted(set(t[5] for t in ts if t[4]==v))),sum(1 for t in ts if t[4]==v),key[c][0],key[c][1],' other:'+key[c][2] if key[c][2] else ''))
print('conflicts',n)
print('--- X tokens'); 
for t in toks:
    if t[5]=='X': print(' ',t[0],'pos',t[1],t[3],t[4])
