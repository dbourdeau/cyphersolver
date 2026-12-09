import re,random,math,collections
key={}
for l in open('t_key_jessen1704.tsv'):
    if l.startswith('#') or l.startswith('code\t') or not l.strip(): continue
    c,v,lat,src=l.rstrip('\n').split('\t'); key[c]=v
# German bigram reference from the CLEAR German text of the letters (A transcription, clear words in <>)
clear=' '.join(re.findall(r'⟨([^⟩]*)⟩',open('transcr_A.txt').read())).lower()
clear=re.sub(r'[^a-zäöüß ]','',clear).replace(' ','')
bg=collections.Counter(zip(clear,clear[1:]));tot=sum(bg.values());uni=collections.Counter(clear)
V=30
def ll(s):
    s=re.sub(r'[^a-zäöüß]','',s.lower())
    if len(s)<2:return 0,0
    return sum(math.log((bg[(x,y)]+.5)/(uni[x]+.5*V)) for x,y in zip(s,s[1:])),len(s)-1
lines=[l.rstrip('\n').split('|',2) for l in open('prereg/transcription_consensus.txt') if not l.startswith('#')]
lines=[l for l in lines if l[0] in('49100095','49100096','49100097','49100114','49100113')]
groups=[]
for img,pg,t in lines:
    groups.append([x for x in t.split() if x not in('?','[bar]') and not x.startswith('[bar')])
allg=[g for l in groups for g in l]
codes=[g for g in allg if re.fullmatch(r'\d+(\[bar\])?',g)]
cov=sum(1 for g in codes if g in key)/len(codes)
def score(k):
    s=0;n=0
    for l in groups:
        txt=''.join(k.get(g,'') for g in l)
        a,b=ll(txt);s+=a;n+=b
    return s/max(n,1)
real=score(key)
keys=list(key);vals=[key[c] for c in keys]
ws=[]
rnd=random.Random(1704)
for _ in range(200):
    v=vals[:];rnd.shuffle(v);ws.append(score(dict(zip(keys,v))))
m=sum(ws)/200;sd=(sum((w-m)**2 for w in ws)/199)**.5
print('groups',len(codes),'coverage S',round(cov,3),'LL/char',round(real,3),'witness best',round(max(ws),3),'mean',round(m,3),'z',round((real-m)/sd,2))
# per-image coverage
for img in sorted(set(l[0] for l in lines)):
    c=[g for l in lines if l[0]==img for g in l[2].split() if re.fullmatch(r'\d+(\[bar\])?',g)]
    print(img,len(c),round(sum(g in key for g in c)/max(len(c),1),3))
