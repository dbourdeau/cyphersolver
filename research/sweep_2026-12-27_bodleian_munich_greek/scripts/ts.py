import sys,re,json
sys.stdout.reconfigure(encoding='utf-8')
pat=re.compile(sys.argv[2],re.I); w=int(sys.argv[3]); n=0
for l in open(sys.argv[1],encoding='utf-8'):
    r=json.loads(l); hs=[]; last=-999
    for m in pat.finditer(r['t']):
        if m.start()-last<w: continue
        last=m.start(); hs.append(r['t'][max(0,m.start()-w):m.end()+w])
    if hs:
        n+=1; print('##',r['n'],r['b'],r['e'],'/'.join(r['l'][:1]),'DIG' if r['u'] else '')
        for h in hs[:3]: print('  ..',h)
print(n)
