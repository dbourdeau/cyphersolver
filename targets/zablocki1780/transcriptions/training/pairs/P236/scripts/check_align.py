# check an align file against the plain group transcription and key_v6_1 (read-only). usage: check_align.py align.txt groups.txt key.tsv
import sys,re,unicodedata,collections
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]",'',s)
key={}
for l in open(sys.argv[3],encoding='utf8'):
    if l.startswith('#') or l.startswith('code'): continue
    p=l.rstrip('\n').split('\t'); key[p[0]]=(p[1],p[2],p[4])
al=collections.OrderedDict()
for l in open(sys.argv[1],encoding='utf8'):
    m=re.match(r'(\d+) (\S+) \| (.*)',l)
    if m:
        toks=[]
        for t in m.group(3).split():
            mm=re.match(r'^([~≈]?)(\d+[a-z]?)=(.+)/([SPTXN])$',t); assert mm,(m.group(2),t)
            toks.append(mm.groups())
        al[m.group(2)]=toks
gr={}
for l in open(sys.argv[2],encoding='utf8'):
    loc,*g=l.split(); gr[loc]=g
bad=0
for loc in gr:
    a=[u+c for u,c,v,f in al.get(loc,[])]
    if a!=gr[loc]: bad+=1; print('MISMATCH',loc,[ (x,y) for x,y in zip(a,gr[loc]) if x!=y],len(a),len(gr[loc]))
print('lines',len(al),'of',len(gr),'mismatched',bad)
tot=sum(len(t) for t in al.values()); cnt=collections.Counter(f for t in al.values() for u,c,v,f in t)
print('groups',tot,' '.join('%s %d'%(k,cnt[k]) for k in 'SPTXN'),'sum',sum(cnt.values()))
print('underlined ~',sum(1 for t in al.values() for u,*_ in t if u=='~'),'wavy ≈',sum(1 for t in al.values() for u,*_ in t if u=='≈'),'with sub-letter',sum(1 for t in al.values() for u,c,v,f in t if c[-1].isalpha()))
codes=collections.OrderedDict()
for loc,t in al.items():
    for u,c,v,f in t: codes.setdefault(c,[]).append((loc,v,f))
new=[c for c in codes if c not in key]
print('distinct codes',len(codes),'new vs key_v6_1',len(new))
print('NEW:',' '.join('%s=%s'%(c,'|'.join(sorted(set(v for _,v,f in codes[c])))) for c in sorted(new,key=lambda x:(int(re.sub(r'\D','',x)),x))))
print('KEY HAD NO VALUE (N or ?), value here:',' '.join('%s=%s'%(c,'|'.join(sorted(set(v for _,v,f in codes[c] if f in 'SPT')))) for c in codes if c in key and key[c][0]=='?' and any(f in 'SPT' for _,v,f in codes[c])))
print('CONFLICTS (S/P/T value here vs key value; neither normalised form contains the other):')
n=0
for c,occ in codes.items():
    if c not in key or key[c][0]=='?': continue
    kv=norm(key[c][0]); others=[norm(o) for o in key[c][2].split('|') if o]
    mine=sorted(set(v for _,v,f in occ if f in 'SPT'))
    d=[v for v in mine if norm(v) and not(norm(v) in kv or kv in norm(v))]
    if d:
        n+=1; print('  %s key=%s/%s%s here=%s (%s)'%(c,key[c][0],key[c][1],(' other:'+key[c][2]) if key[c][2] else '','|'.join(d),','.join('%s/%s'%(loc,f) for loc,v,f in occ if v in d)))
print('conflicts',n)
