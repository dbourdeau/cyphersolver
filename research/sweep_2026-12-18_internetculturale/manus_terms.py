"""Manus Online (ICCU; the source of Internet Culturale's manuscript records): run cipher terms not run by earlier
sweeps, ONLY mode, and fetch each new record's detail JSON. Output: raw/hits.json (git-ignored), appended after each term.

    python -I -X utf8 manus_terms.py term ...
"""
import json, os, sys, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SEARCH = "https://manus.iccu.sbn.it/o/manus-api/titles-search-post"
DETAIL = "https://manus.iccu.sbn.it/o/manus-api/title?id="
RAW = os.path.join(HERE, "raw")
P = os.environ.get("MANUS_HITS", os.path.join(RAW, "hits.json"))
HDR = {"X-Requested-With": "XMLHttpRequest", "User-Agent": "Mozilla/5.0 (research sweep; polite, 1 req/s)"}
MAX_PAGES = 10


def get(url, body=None):
    time.sleep(1.2)
    h = dict(HDR)
    if body:
        h["Content-Type"] = "application/x-www-form-urlencoded"
    req = urllib.request.Request(url, data=body, headers=h)
    return json.loads(urllib.request.urlopen(req, timeout=60).read().decode("utf8", "replace"), strict=False)


def page(q, n):
    body = urllib.parse.urlencode({"monocampo": q, "n": "v", "monocampo:tipo": "ONLY", "page": n}).encode()
    return get(SEARCH, body).get("data", {})


def main(terms):
    os.makedirs(RAW, exist_ok=True)
    db = json.load(open(P, encoding="utf8")) if os.path.exists(P) else {"counts": {}, "hits": {}}
    for q in terms:
        if q in db["counts"]:
            continue
        try:
            r = page(q, 1)
        except Exception as e:
            print("##", q, "ERR", e, flush=True)
            continue
        total = r.get("total") or 0
        pages = min(r.get("pagination", {}).get("total", 1) or 1, MAX_PAGES)
        print(f"## {q}: {total}", flush=True)
        for n in range(1, pages + 1):
            d = r if n == 1 else page(q, n)
            for it in d.get("results", []):
                h = db["hits"].setdefault(str(it["id"]), {"id": it["id"], "title": it["title"]["text"],
                                                         "info": it["title"].get("info"), "snippet": it.get("snippet"),
                                                         "queries": []})
                if q not in h["queries"]:
                    h["queries"].append(q)
        db["counts"][q] = total
        json.dump(db, open(P, "w", encoding="utf8"), ensure_ascii=False)


def details(limit=400):
    db = json.load(open(P, encoding="utf8"))
    n = 0
    for k, h in db["hits"].items():
        if "detail" in h or n >= limit:
            continue
        try:
            h["detail"] = get(DETAIL + k)
        except Exception as e:
            h["detail"] = {"error": str(e)}
        n += 1
        if n % 20 == 0:
            json.dump(db, open(P, "w", encoding="utf8"), ensure_ascii=False)
    json.dump(db, open(P, "w", encoding="utf8"), ensure_ascii=False)
    print("details fetched:", n)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--details"]:
        details()
    else:
        main(sys.argv[1:])
