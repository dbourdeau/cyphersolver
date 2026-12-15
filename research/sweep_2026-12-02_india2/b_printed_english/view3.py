import json,sys,re,glob,os
rows=[json.loads(l) for f in sorted(glob.glob('raw/ctx_*.jsonl')) for l in open(f,encoding='utf8')]
pf='raw/printed.json'; printed=set(json.load(open(pf))) if os.path.exists(pf) else set()
good=re.compile(r'(cypher|cipher|decypher|decipher|code language|secret language|secret writing|secret character|in code\b)',re.I)
noise=re.compile(r'(a|the|mere|be|being|was|were|is|only|become|became|than|to|as|but|remained|reduced him to) (a )?(mere )?(cypher|cipher)\b|\bzero|cypher of|cipher of|inscription|coin|legend|Zcypher|Z cypher|read and cipher|write and cipher|cipher gratis|\bciphering\b|decipher(ed|ing)? the (script|character|old|ancient|handwriting|hand)|sixteen equals|IOU',re.I)
byv={}
for r in rows:
    if good.search(r[1]) and not noise.search(r[3][200:420]) and re.search(r'cypher|cipher|code language|secret (language|writing|character)|in code',r[3][180:440],re.I) and not re.search(r'Cypher Code,|Crest and|Zcypher',r[3][180:440]): byv.setdefault(r[0],[]).append(r)
out=[]
for v,rs in byv.items():
    last=-9999
    for r in rs:
        if r[2]-last>900: out.append(r)
        last=r[2]
n=int(sys.argv[1]); cnt=0
for r in out:
    k=r[0]+':'+str(r[2])
    if k in printed: continue
    printed.add(k); cnt+=1
    print('##',r[0][:30],r[2],'|',r[3][170:470])
    if cnt>=n: break
json.dump(sorted(printed),open(pf,'w'))
print(len(rows),len(out),cnt)
