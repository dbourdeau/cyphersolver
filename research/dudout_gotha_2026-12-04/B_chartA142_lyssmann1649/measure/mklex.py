import sys,os,re,collections
d,wl,out=sys.argv[1:4]
FW={'und','der','die','das','ist','nicht','ich','zu','mit','den','sich','auch','von','dem','wie','so','auff','auf','ein','eine','hat','haben','daß','dass','wir','sie','er','in'}
cnt=collections.Counter()
for f in sorted(os.listdir(d)):
    t=open(os.path.join(d,f),encoding='utf-8',errors='ignore').read()
    toks=re.findall(r"[A-Za-zÄÖÜäöüßſÿ]+",t)
    if len(toks)<30: continue
    if sum(1 for x in toks if x.lower() in FW)/len(toks)>0.12: cnt.update(x.lower().replace('ſ','s') for x in toks)
words=set(w for w,c in cnt.items() if c>=2)
words|=set(x.strip().lower() for x in open(wl,encoding='utf-8') if x.strip())
open(out,'w',encoding='utf-8').write('\n'.join(sorted(words))+'\n'); print(len(words))
