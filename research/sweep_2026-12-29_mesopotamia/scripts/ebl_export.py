"""eBL bulk export (/fragments/retrieve-all, the endpoint of eBL's own export code, Zenodo 10018951). Honours robots.txt Crawl-delay 10. Resumable.
ebl_export.py OUTDIR -> OUTDIR/p_<skip>.json"""
import json,subprocess,sys,time,os
out=sys.argv[1]; skip=0; total=None
while total is None or skip<total:
    p=f"{out}/p_{skip:06d}.json"
    if not os.path.exists(p):
        r=subprocess.run(["curl","-s","-m","900","-o",p+".part","-w","%{http_code}",f"https://www.ebl.lmu.de/api/fragments/retrieve-all?skip={skip}"],capture_output=True,text=True).stdout
        if r!="200": print("STOP",skip,r,flush=True); sys.exit(1)
        json.load(open(p+".part",encoding="utf8")); os.rename(p+".part",p); time.sleep(10)
    d=json.load(open(p,encoding="utf8")); total=d["totalCount"]; n=len(d["fragments"])
    print(skip,n,total,flush=True)
    if not n: break
    skip+=n
print("DONE")
