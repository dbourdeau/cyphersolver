import json,re,sys,collections
V=set()
for l in open('transcription.txt',encoding='utf-8'):V|={w.lower().strip('.,') for w in l.split()[1:]}
code=re.compile(r'^(lar|dri|gal|fra|fle|mi|er|nu|des|ru|du)[bcdfghjklmnprstvxz][aou]s?$')
cw={w for w in V if code.match(w)}-{'midi','miso','fraga','galba','mita'};ST='drito drivo drizo drixo drido driko driso erdo erbo erzo erxo larzo larvo larso larmo larpo galbo galda frata frasa fraxa fraza flebo flero mijo milo'.split()
d=json.load(open(sys.argv[1],encoding='utf-8'));K=set(l[:4] for l in open('transcription.txt'));H=[]
for k,(T,dt,tx) in d.items():
    t=re.split(r"[^a-zà-ÿ]+",tx.lower());pos=[i for i,w in enumerate(t) if w in cw or w in ST]
    # best window of 30 words
    b=max(((sum(1 for q in pos if p<=q<p+30),p) for p in pos),default=(0,0))
    if b[0]>=2:H.append((dt,T,b[0],' '.join(t[max(0,b[1]-6):b[1]+30])))
H.sort();print(len(d),'issues; with 2+ code words close together:',len(H))
for h in H:
    kn=h[0][:4]=='1896' and h[0][5:7]+h[0][8:] in K
    if not kn or len(sys.argv)>2:print('NEW ' if not kn else 'known',h[0],h[1],h[2],h[3][:230])
print('known found:',sum(1 for h in H if h[0][5:7]+h[0][8:] in K),'of',len(K))
