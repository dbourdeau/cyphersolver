"""Which books of the ALTO set were in the JSON-L text searched on 28 Dec 2026, and which were not. usage: overlap.py listing names.js out.json"""
import json,re,sys,collections,unicodedata
s=[x['rfilename'] for x in json.load(open(sys.argv[1]))['siblings'] if x['rfilename'].endswith('.gz')]
t=open(sys.argv[2],encoding='utf8').read();N=json.loads(t[t.index('{'):t.rindex('}')+1]);print({k:(type(v).__name__,len(v)) for k,v in N.items()})
S=N['s'].split('\n') if isinstance(N['s'],str) else N['s']
def n(x):return re.sub(r'[^a-z0-9]+','-',''.join(c for c in unicodedata.normalize('NFD',x.lower()) if not unicodedata.combining(c))).strip('-')
B=set()
for x in S:
    m=re.search(r'Paris\. BnF (.*)',x)
    if m:B.add(re.sub(r'-+','-',n(m[1])))
A={}
for x in s:
    b=x.split('/')[-1][:-7]
    m=re.match(r'bn-f-departement-des-manuscrits-(.*)',b)
    if m:A[m[1].strip('-')]=x
a=set(A);print('BnF in text set',len(B),'BnF in ALTO',len(a),'both',len(a&B),'ALTO only',len(a-B),'text only',len(B-a))
f=lambda z:collections.Counter(re.match(r'[a-z-]*',q)[0][:18] for q in z).most_common(14)
print('ALTO only',f(a-B));print('text only',f(B-a));import random;random.seed(2);print(sorted(a-B)[:25]);print(random.sample(sorted(B-a),12))
print('other libraries in ALTO',len({x.split('/')[-1] for x in s})-len(a),'in text set',len(S)-sum('BnF' in x for x in S))
print(random.sample([x for x in S if 'BnF' not in x],8))
json.dump(sorted(a-B),open(sys.argv[3],'w'))
