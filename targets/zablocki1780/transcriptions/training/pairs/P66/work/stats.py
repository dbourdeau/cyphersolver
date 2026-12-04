import sys,re,collections,unicodedata
f=sys.argv[1]
k={}
for l in open('<workdir>/zablocki1780/key/key_v6_1.tsv'):
    if l.startswith('#') or l.startswith('code'): continue
    p=l.rstrip('\n').split('\t'); k[p[0]]=(p[1],p[2])
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); return ''.join(c for c in s if c.isalpha() or c.isdigit())
c=collections.Counter(); new=collections.OrderedDict(); conf=collections.OrderedDict(); codes=set(); per=collections.Counter()
for l in open(f):
    if l.startswith('#') or '|' not in l: continue
    lab=l.split('|')[0].split()[1]
    for t in l.split('|')[1].split():
        code,rest=t.split('=',1); val,cf=rest.rsplit('/',1); c[cf]+=1; codes.add(code); per[lab.split(':')[0]+lab.split(':')[1][0]]+=1
        if code.startswith('['): continue
        if cf in 'SPT':
            if code not in k: new.setdefault(code,set()).add(val+'/'+cf)
            elif k[code][1]!='N' and norm(k[code][0])!=norm(val) and not (norm(val).startswith(norm(k[code][0])) or norm(k[code][0]).startswith(norm(val))):
                conf.setdefault(code,set()).add('%s/%s (key %s/%s)'%(val,cf,k[code][0],k[code][1]))
        elif code not in k: new.setdefault(code,set()).add('(%s)'%cf)
print('groups',sum(c.values()),dict(c)); print('by page',dict(per)); print('distinct codes',len(codes))
al=[x for x in new if any(not v.startswith('(') for v in new[x])]
print('new codes with a value (S/P/T):',len(al)); print(' '.join('%s=%s'%(x,'|'.join(sorted(v for v in new[x] if not v.startswith('(')))) for x in al))
print('codes not in key, seen only as X/N:',len(new)-len(al))
print('value conflicts with key:',len(conf)); print('\n'.join('%s: %s'%(x,'; '.join(sorted(conf[x]))) for x in conf))
