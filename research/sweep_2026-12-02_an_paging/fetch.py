"""Resolve units -> manifests -> images for Archivi Nazionali (Teca/Cineca public API, no token needed).
usage: PYTHONUTF8=1 python fetch.py <tree.json> <outdir> [--resolve-only] [--workers 4] [--wid 1272] [--limit N]
Writes <outdir>/res.json  {unit_id: {uuid, man, label, date, seg, canvases:[{n,img,w,h}]}} and <outdir>/img/<unit>/pNNN.jpg
"""
import sys, os, re, json, time, subprocess, argparse, threading
from concurrent.futures import ThreadPoolExecutor
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
API = "https://public-api.prod.os01.ocp.cineca.it/api/v1/apipublic/resource"
PORTAL = "https://archivinazionali.cultura.gov.it/it/unita-archivistica/-/ua/view/"
lock = threading.Lock()

def curl(url, out=None, retries=3):
    for k in range(retries):
        cmd = ["curl", "-s", "-L", "-A", UA, "--max-time", "90", "-w", "%{http_code}"]
        if out: cmd += ["-o", out]
        r = subprocess.run(cmd + [url], capture_output=True)
        code = r.stdout.decode()[-3:] if not out else r.stdout.decode()
        body = None if out else r.stdout.decode("utf8", "replace")[:-3]
        if code.endswith("200"): return body if not out else True
        if code.endswith("429") or code.endswith("503"): time.sleep(8 * (k + 1))
        else: time.sleep(2)
    return None

def resolve(u, delay):
    time.sleep(delay)
    t = curl(PORTAL + u["id"])
    if not t: return None
    mu = re.search(r'data-url-manifest="([^"]+)"', t)
    if not mu: return {"nomanifest": True}
    url = mu.group(1).replace("&amp;", "&")
    mm = re.search(r"resource/([0-9A-F]{32})/manifest/([0-9A-F]{32})", url)
    uu = mm
    m = curl(url)
    if not m: return {"uuid": mm.group(1) if mm else "", "err": "manifest", "url": url}
    j = json.loads(m); cv = []
    for i, c in enumerate(j.get("items", [])):
        body = c["items"][0]["items"][0]["body"]
        cv.append(dict(n=c["label"].get("none", [str(i + 1)])[0], img=body["service"][0]["id"].rsplit("/", 1)[1], w=body["width"], h=body["height"]))
    return {"uuid": mm.group(1), "man": mm.group(2), "canvases": cv}

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("tree"); ap.add_argument("outdir")
    ap.add_argument("--resolve-only", action="store_true"); ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--wid", type=int, default=1272); ap.add_argument("--limit", type=int, default=10**9)
    ap.add_argument("--maxpages", type=int, default=10**9, help="skip units with more canvases than this when downloading")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    resf = os.path.join(a.outdir, "res.json")
    res = json.load(open(resf, encoding="utf8")) if os.path.exists(resf) else {}
    tree = [x for x in json.load(open(a.tree, encoding="utf8")) if x["dig"]][: a.limit]
    todo = [x for x in tree if x["id"] not in res or res[x["id"]].get("err")]
    print(len(tree), "digitised units;", len(todo), "to resolve", flush=True)
    def work(x):
        r = resolve(x, 0.6)
        if r is None: return
        r.update(date=x["date"], seg=x["seg"], title=x["title"])
        with lock:
            res[x["id"]] = r
            if len(res) % 50 == 0:
                json.dump(res, open(resf, "w", encoding="utf8")); print(len(res), "resolved", flush=True)
    with ThreadPoolExecutor(a.workers) as ex: list(ex.map(work, todo))
    json.dump(res, open(resf, "w", encoding="utf8"))
    npages = sum(len(v.get("canvases", [])) for v in res.values())
    print("resolved", len(res), "units;", npages, "canvases;", sum(1 for v in res.values() if v.get("nomanifest")), "without manifest")
    if a.resolve_only: sys.exit()
    jobs = []
    for uid, v in res.items():
        cv = v.get("canvases", [])
        if len(cv) > a.maxpages: continue
        for i, c in enumerate(cv):
            fn = os.path.join(a.outdir, "img", uid, "p%03d.jpg" % (i + 1))
            if not os.path.exists(fn): jobs.append((fn, "%s/iiif/3/%s/full/%d,/0/default.jpg" % (API, c["img"], a.wid)))
    print(len(jobs), "images to fetch", flush=True)
    def dl(j):
        os.makedirs(os.path.dirname(j[0]), exist_ok=True); curl(j[1], j[0])
    with ThreadPoolExecutor(a.workers) as ex:
        for k, _ in enumerate(ex.map(dl, jobs)):
            if k % 200 == 0: print(k, "/", len(jobs), flush=True)
