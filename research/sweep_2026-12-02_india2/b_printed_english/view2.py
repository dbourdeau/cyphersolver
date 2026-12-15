import json,sys,re
skip=set(sys.argv[3:]) 
import glob
rows=[json.loads(l) for f in sorted(glob.glob('raw/ctx_*.jsonl')) for l in open(f,encoding='utf8')]
good=re.compile(r'(cypher|cipher|decypher|decipher|code language|secret language|secret writing|secret character|in code\b)',re.I)
noise=re.compile(r'mere cipher|mere cypher|a cipher in|\bzero\b|cypher of|cipher of|inscription|Zcypher|Z cypher|decipher(ed|ing)? (the )?(coin|legend|script|character|old|ancient)|cipher or|cipher,? (nor|no) ',re.I)
byv={}
for r in rows:
    if good.search(r[1]) and not noise.search(r[3]): byv.setdefault(r[0],[]).append(r)
out=[]
for v,rs in byv.items():
    last=-9999
    for r in rs:
        if r[2]-last>1200: out.append(r)
        last=r[2]
a,b=int(sys.argv[1]),int(sys.argv[2])
print(len(rows),len(out))
for r in out[a:b]: print('##',r[0][:34],r[2],'|',r[3][100:520])
