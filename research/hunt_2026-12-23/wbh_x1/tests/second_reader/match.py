import re,glob,os,json,sys
B='C:/Users/dbour/cypher-hunt500b/'
ns={};exec(open(B+'research/hunt_2026-12-23/wbh_x1/transcriptions.py',encoding='utf8').read(),ns);T=ns['T']
cl=lambda t:re.sub('[^a-z]','',t.lower().replace('ü','u'))
K=10
idx={}
files=[f for pat in ('targets/**/*.txt','targets/**/*.tsv','targets/**/*.md','targets/**/*.json','research/**/*.json','research/**/*.txt','research/**/*.py','research/**/*.md','catalogue.json') for f in glob.glob(B+pat,recursive=True)]
print(len(files),file=sys.stderr)
hits={n:{} for n in T}
grams={n:{} for n in T}
for n,t in T.items():
    s=cl(t)
    for i in range(len(s)-K+1): grams[n].setdefault(s[i:i+K],[]).append(i)
for f in files:
    if 'wbh_x1' in f.replace('\\','/') : continue
    try:
        if os.path.getsize(f)>30e6: continue
        txt=open(f,encoding='utf8',errors='ignore').read()
    except Exception: continue
    # keep only letter runs (strip whitespace between groups)
    s=cl(re.sub(r'[^A-Za-z\s]',' # ',txt).replace(' ',''))
    s=re.sub(r'[^a-z]','',txt.lower())
    for n in T:
        g=grams[n]; c=0;pos=[]
        for i in range(len(s)-K+1):
            if s[i:i+K] in g: c+=1;pos.append(g[s[i:i+K]][0])
        if c>=3: hits[n][f[len(B):]]=(c,min(pos),max(pos))
for n in T:
    print(n,len(cl(T[n])),sorted(hits[n].items(),key=lambda x:-x[1][0])[:12])
