import json, os, re, sys, time, urllib.parse, urllib.request
SEARCH = "https://manus.iccu.sbn.it/o/manus-api/titles-search-post"
DETAIL = "https://manus.iccu.sbn.it/o/manus-api/title?id="
HDR = {"X-Requested-With": "XMLHttpRequest", "User-Agent": "Mozilla/5.0 (research sweep; polite, 1 req/s)"}
def get(url, body=None):
    time.sleep(1.2); h = dict(HDR)
    if body: h["Content-Type"] = "application/x-www-form-urlencoded"
    return json.loads(urllib.request.urlopen(urllib.request.Request(url, data=body, headers=h), timeout=60).read().decode("utf8","replace"), strict=False)
def page(q,n):
    return get(SEARCH, urllib.parse.urlencode({"monocampo": q, "n": "v", "monocampo:tipo": "ONLY", "page": n}).encode()).get("data", {})
out = sys.argv[1]
recs = {}
r = page("Ginori Conti", 1); tot = r["pagination"]["total"]; print(r.get("total"), tot, flush=True)
for n in range(1, tot+1):
    d = r if n==1 else page("Ginori Conti", n)
    for it in d["results"]:
        recs[str(it["id"])] = {"id": it["id"], "title": it["title"]["text"], "info": it["title"].get("info")}
print(len(recs), flush=True)
for i,(k,h) in enumerate(recs.items()):
    try:
        t = json.dumps(get(DETAIL+k), ensure_ascii=False)
        h["idr"] = sorted(set(re.findall(r"idr=(BNCF\d+)", t)))
        h["teca"] = sorted(set(re.findall(r"https?://[^\"\\ ]*(?:teca|bncf)[^\"\\ ]*", t)))[:3]
    except Exception as e:
        h["err"] = str(e)
    if i%25==0: json.dump(recs, open(out,"w",encoding="utf8"), ensure_ascii=False); print(i, flush=True)
json.dump(recs, open(out,"w",encoding="utf8"), ensure_ascii=False)
