"""Manus Online keyword counts for the Casanate / Inquisitor-of-Malta checks (ONLY mode, first page only).

    python -I -X utf8 manus_q.py "Casanate Malta" "inquisitore di Malta" ...
Writes manus_q.json next to this file. One request every 1.2 s.
"""
import json, os, sys, time, urllib.parse, urllib.request

S = "https://manus.iccu.sbn.it/o/manus-api/titles-search-post"
H = {"X-Requested-With": "XMLHttpRequest", "User-Agent": "Mozilla/5.0 (research sweep; polite, 1 req/s)",
     "Content-Type": "application/x-www-form-urlencoded"}
out = {}
for q in sys.argv[1:]:
    time.sleep(1.2)
    b = urllib.parse.urlencode({"monocampo": q, "n": "v", "monocampo:tipo": "ONLY", "page": 1}).encode()
    d = json.loads(urllib.request.urlopen(urllib.request.Request(S, data=b, headers=H), timeout=60)
                   .read().decode("utf8", "replace"), strict=False).get("data", {})
    rs = d.get("results", [])
    out[q] = {"total": d.get("total"), "records": [[r["id"], r["title"]["text"]] for r in rs]}
    print("##", q, d.get("total"))
    for r in rs:
        print("  ", r["id"], r["title"]["text"])
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "manus_q.json"), "w", encoding="utf8"),
          ensure_ascii=False, indent=1)
