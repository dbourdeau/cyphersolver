"""Count the words of reading/*.md and check that every letter outside brackets is given by the key.  python count.py"""
import re
from pathlib import Path
H = Path(__file__).resolve().parent
tot = [0, 0]
for n in ("929", "941", "942", "945"):
    r = (H/"reading"/f"{n}.md").read_text(encoding="utf-8").split("## Reading")[1].strip()
    words = r.split(); holes = [w for w in words if "[" in w]
    pat = "".join("." if p == "[-]" else ".{0,8}" if p == "[...]" else ".{0,%d}" % (len(p) - 1) if p[0] == "[" else re.escape(p)
                  for p in re.findall(r"\[[^]]*\]|[^\[\s]", r))
    d = re.sub(r"<[^>]*>", "?", (H/"decryption"/f"{n}.txt").read_text(encoding="utf-8")).replace(" ", "").strip()
    ok = re.fullmatch(pat + r"\?*", d) is not None
    tot[0] += len(words); tot[1] += len(holes)
    print(n, "words", len(words), "holes", len(holes), "share %.3f" % (1 - len(holes)/len(words)), "letters outside brackets given by the key:", ok)
print("all words", tot[0], "holes", tot[1], "share %.3f" % (1 - tot[1]/tot[0]))
