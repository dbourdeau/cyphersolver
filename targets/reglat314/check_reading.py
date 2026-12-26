"""Check reading.txt: every expansion must contain the letters of its token in order. Count what is read.
    python check_reading.py
"""
import re, sys
sys.stdout.reconfigure(encoding="utf-8")
NUM = re.compile(r"^[xiu]+$")
sec, rows, bad = None, {}, []
for line in open("reading.txt", encoding="utf-8"):
    line = line.strip()
    if line.startswith("## "):
        sec = line[3:].split(" (")[0]; rows[sec] = [0, 0, 0]
    elif line and not line.startswith("#"):
        ref, body = line.split(": ", 1)
        for t in body.split():
            m = re.match(r"^(.+?)([=~?])(.*)$", t)
            tok, kind, exp = m.groups()
            if kind == "?":
                rows[sec][2] += 1; continue
            rows[sec][0 if kind == "=" else 1] += 1
            it = iter(exp.lower())
            letters = re.sub(r"[^a-z]", "", re.sub(r"\[.*?\]", "", tok)).lower()
            if tok != "L" and not all(c in it for c in letters):
                bad.append((sec, ref, t))
tot = [0, 0, 0]
print(f"{'section':12} supported proposed unread  share supported / with proposals")
for s, (a, b, c) in rows.items():
    n = a + b + c; tot = [x + y for x, y in zip(tot, (a, b, c))]
    print(f"{s:12} {a:9} {b:8} {c:6}  {a/n:.0%} / {(a+b)/n:.0%}  of {n}")
a, b, c = tot; n = a + b + c
print(f"{'all':12} {a:9} {b:8} {c:6}  {a/n:.0%} / {(a+b)/n:.0%}  of {n}")
print("letters not in order:", bad or "none")
