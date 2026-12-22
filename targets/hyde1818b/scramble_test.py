"""Run from the repository root: python3 targets/hyde1818b/scramble_test.py $(cat targets/hyde1818b/scramble_corpus.txt)
(or with any other French files: python3 scramble_test.py FRENCH_FILE [FRENCH_FILE ...])
Do the key values fit these letters better than chance? No judgement by a reader is involved.
Only values from the March 1818 letter are used, whose decipherment of the time survives. In the other letters, every pair of
neighbouring numbers with a March value is scored for how well the two pieces join as French, with a letter model
trained on the French files given. The true key is compared with 10,000 keys in which the same values are shuffled among
the same numbers, freely or only among values of similar length. Give French text that has nothing to do with these letters.
The last test was made after the first November result proved too weak. It adds the clear values of the published key, and the
ordinary French written around the code stays in place, so its joins with the coded words count too."""
import collections, math, os, random, re, sys, unicodedata
D=os.path.dirname(os.path.abspath(__file__))+'/'
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    return re.sub('[^a-z]','',s.replace('œ','oe').replace('j','i').replace('v','u'))
C=[collections.Counter() for _ in range(6)]; T=[collections.Counter() for _ in range(6)]; chars=0
for p in sys.argv[1:]:
    t=norm(open(p,encoding='utf-8',errors='ignore').read()); chars+=len(t)
    for n in range(1,6):
        for i in range(n-1,len(t)): C[n][t[i-n+1:i+1]]+=1; T[n][t[i-n+1:i]]+=1
if not chars: sys.exit(__doc__)
def logp(c,before):
    p=1/24
    for n in range(1,min(5,len(before)+1)+1):
        h=before[len(before)-n+1:] if n>1 else ''; N=T[n].get(h,0); k=5 if n>1 else 1
        if not N: break
        p=(C[n].get(h+c,0)+k*p)/(N+k)
    return math.log(p)
def join(a,b): return sum(logp(b[k],(a+b[:k])[-4:])-logp(b[k],b[:k][-4:]) for k in range(min(4,len(b))))
seen=collections.defaultdict(collections.Counter)
for l in open(D+'march_alignment.tsv',encoding='utf-8'):
    f=l.rstrip('\n').split('\t')
    if len(f)>3 and f[0].isdigit() and f[2][:1]!='+' and '?' not in f[2] and norm(f[2]): seen[f[1]][norm(f[2])]+=1
key={g:c.most_common(1)[0][0] for g,c in seen.items()}
def lines(p):
    page=None
    for l in open(D+p,encoding='utf-8'):
        if l[0]=='@': page=l[1:].split()[0]
        elif l.startswith('# f. '): page=l[5:].split()[0]
        elif l[0]!='#' and l.strip(): yield page,[x.strip('?') for x in l.partition('   <')[0].split()]
new=list(lines('transcription_6153.txt'))+list(lines('transcription_6154.txt')); old=list(lines('key_sources_numbers.txt'))
runs={'6 December 1818':[[g for p,l in new if p not in('45v','46r') for g in l]],
      '9 November 1818':[l for p,l in new if p in('45v','46r')],
      'other coded letters':[l for p,l in old if p not in('40R','41L','41R','42L')]}
print(chars,'letters of French;',len(key),'March values'); rnd=random.Random(1818); memo={}
def J(a,b):
    if (a,b) not in memo: memo[a,b]=join(a,b)
    return memo[a,b]
def test(name,R,key,rnd):
    text=lambda g: g[0]=='<'
    pairs=[(a,b) for r in R for a,b in zip(r,r[1:]) if (a in key or text(a)) and (b in key or text(b)) and not (text(a) and text(b))]
    gs=sorted({g for p in pairs for g in p if not text(g)}); val=[key[g] for g in gs]; at={g:i for i,g in enumerate(gs)}
    ix=[(at.get(a,norm(a)),at.get(b,norm(b))) for a,b in pairs]; get=lambda v,x: v[x] if isinstance(x,int) else x
    score=lambda v: sum(J(get(v,a),get(v,b)) for a,b in ix)
    true=score(val); print(f'{name}: {len(pairs)} pairs')
    for mode in ('free','similar length'):
        group=collections.defaultdict(list); S=[]
        for i,v in enumerate(val): group[mode=='free' or min(len(v),5)].append(i)
        for _ in range(10000):
            w=val[:]
            for ids in group.values():
                sh=ids[:]; rnd.shuffle(sh)
                for i,j in zip(ids,sh): w[i]=val[j]
            S.append(score(w))
        m=sum(S)/len(S); sd=(sum((x-m)**2 for x in S)/len(S))**.5
        print(f'   shuffle {mode}: true key {(true-m)/sd:.1f} standard deviations above the mean; {sum(x>=true for x in S)} of 10000 shuffled keys as good')
for name,R in runs.items(): test(name,R,key,rnd)
# The ordinary French of ff. 45v-46r, by the count of coded numbers that stand before it.
plain={0:'Je vois par vos dernières dépêches que le',13:'commence à poindre. Je persiste à croire que',15:'ont été dupés, et',18:"n'a fait que vendre",
 23:'dont on fera profit',38:"à cet égard nous n'en sommes encore",44:'Tachez de plus en plus',48:"il n'existe aucun accord quant à la démarche faite",57:'entre lui et',
 62:"Ce qu'il importeroit beaucoup ce seroit de",77:'Je crois bien le connoître, mais on ne peut trop mettre de suite',93:'Recevez Monsieur le Consul, les assurances'}
nov=[g for l in runs['9 November 1818'] for g in l]; both=[]
for i in range(len(nov)+1): both+=(['<'+plain[i]] if i in plain else [])+nov[i:i+1]
more=dict(key)
for l in open(D+'key.tsv',encoding='utf-8'):
    f=l.split('\t')   # columns: group, value, attested_forms, other_forms, grade, source, ...
    if len(f)>5 and f[5]=='published' and norm(f[1]): more.setdefault(f[0],norm(f[1]))
test('9 November 1818 with its ordinary French',[both],more,random.Random(1818))
