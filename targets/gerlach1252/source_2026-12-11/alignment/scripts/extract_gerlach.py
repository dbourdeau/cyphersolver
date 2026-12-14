# builds per-page plain text of Gerlach pp.20-123 from the repo's decode_once.txt (first-pass decode, no emendation)
import re,sys,os,json
base=sys.argv[1]; out=sys.argv[2]
pages=[]  # (batch,page,[lines])
for b in "DEFGHIJKLM":
    p=os.path.join(base,b,"decode_once.txt")
    cur=None
    for ln in open(p,encoding="utf-8"):
        m=re.match(r"^(p\.\S+)\s+L(\d+)",ln)
        if m:
            cur=(b,m.group(1)); 
            if not pages or pages[-1][0:2]!=cur: pages.append((b,m.group(1),[]))
            continue
        m=re.match(r"^\s+letters:\s?(.*)$",ln)
        if m and cur: pages[-1][2].append(m.group(1).rstrip("\n"))
json.dump(pages,open(out,"w"),ensure_ascii=False)
for b,p,l in pages: print(b,p,len(l),sum(len(x.split()) for x in l))
