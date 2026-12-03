import json,sys,re,glob,os
rows=[json.loads(l) for f in sorted(glob.glob('raw/ctx_*.jsonl')) for l in open(f,encoding='utf8')]
pf='raw/printed4.json'; printed=set(json.load(open(pf))) if os.path.exists(pf) else set()
RX=re.compile(r'(?<![dD]e)(cypher|cipher)|in code\b|code language|secret language|secret writing|undeciphered|not deciphered|undecoded|not decoded|cannot be deciphered|could not be deciphered',re.I)
FIL=re.compile(r'rest of|remainder|portion|part of|parts of|undecoded|not decoded|not deciphered|undeciphered|omitted|cannot be (de)?ciphered|could not be (de)?ciphered|untranslated|not translated|figures|numerals|written in (a )?(cy|ci)pher|in (a )?(cy|ci)pher[\)\]\.,;]|is in (cy|ci)pher|are in (cy|ci)pher|(cy|ci)phered (letter|despatch|dispatch)|letters? in (cy|ci)pher|in code',re.I)
bad=re.compile(r'mere (cypher|cipher)|a (mere )?(cypher|cipher)\b|Cypher Code|Crest|ciphering|write and cipher|cipher gratis|Zcypher',re.I)
byv={}
for r in rows:
    c=r[3]
    if RX.search(c[240:380]) and FIL.search(c[180:440]) and not bad.search(c[150:480]): byv.setdefault(r[0],[]).append(r)
out=[];
for v,rs in byv.items():
    last=-9999
    for r in rs:
        if r[2]-last>700: out.append(r)
        last=r[2]
cnt=0
for r in out:
    k=r[0]+':'+str(r[2])
    if k in printed: continue
    printed.add(k); cnt+=1
    print('##',r[0][-22:],r[2],'|',r[3][150:480].encode('ascii','replace').decode())
    if cnt>=int(sys.argv[1]): break
json.dump(sorted(printed),open(pf,'w'))
print(len(rows),len(out),cnt)
