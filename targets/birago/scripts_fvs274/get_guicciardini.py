"""Italian sample: Guicciardini, Storia d'Italia, vol. I (1929 edition), page texts from Italian Wikisource."""
from pathlib import Path
import json, urllib.request, urllib.parse, re, time
def api(**p):
    p.update(format="json", formatversion="2")
    req = urllib.request.Request("https://it.wikisource.org/w/api.php?" + urllib.parse.urlencode(p), headers={"User-Agent": "ngram-research-script/0.1 (one-off text sample)"})
    for k in range(5):
        try: return json.load(urllib.request.urlopen(req, timeout=40))
        except Exception as e:
            print("retry", k, e, flush=True); time.sleep(8 * (k + 1))
    raise SystemExit("gave up")
out = []; cont = {}
for _ in range(14):
    d = api(action="query", generator="allpages", gapnamespace="108", gapprefix="Guicciardini, Francesco – Storia d'Italia, Vol. I, 1929 – BEIC 1845433.djvu/", gaplimit="50", prop="revisions", rvprop="content", rvslots="main", **cont)
    for pg in d.get("query", {}).get("pages", []):
        try: out.append(pg["revisions"][0]["slots"]["main"]["content"])
        except Exception: pass
    if "continue" not in d: break
    cont = d["continue"]; time.sleep(3)
t = "\n".join(out)
t = re.sub(r"<noinclude>.*?</noinclude>", " ", t, flags=re.S)
t = re.sub(r"\{\{[^{}]*\}\}", " ", t); t = re.sub(r"\{\{[^{}]*\}\}", " ", t)
t = re.sub(r"<[^>]+>", " ", t); t = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", t); t = re.sub(r"[\[\]]", "", t)
open(Path(__file__).parent / "guicciardini.txt", "w").write(t); print(len(out), "pages", len(t), "chars")
