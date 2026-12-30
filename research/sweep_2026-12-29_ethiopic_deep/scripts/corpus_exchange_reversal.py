import tarfile,re,collections,sys
rx=re.compile('[^\\s፡።፤፣<>"]*[ጸ-ጾፀ-ፆ][ለ-ሎ][በ-ቦ][^\\s፡።፤፣<>"]*')
rn=re.compile('ሳዶ[ርር]|ሳዶር|ሳደር|አላዶር|ቅንዋት|ቅንዋተ|ቅንዋ')
c=collections.Counter();ex=[];near=collections.Counter()
t=tarfile.open(sys.argv[1])
for m in t:
    if not m.name.endswith('.xml'):continue
    x=re.sub(r'<[^>]+>',' ',t.extractfile(m).read().decode('utf8','replace')); x=re.sub(r'\s+',' ',x)
    for h in rx.finditer(x):
        w=h.group()
        c[w]+=1
        if c[w]<=3:ex.append((w,m.name.split('/')[-1],x[max(0,h.start()-60):h.end()+60]))
print(c.most_common(50))
for e in ex[:45]:print(e)
