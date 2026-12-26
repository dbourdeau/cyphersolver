"""Final table: frozen training key plus values taken, after the measure, from views 31-32 and from a review of the open numbers.
Usage: finish_key.py KEY_ALL CIPHERTEXT OUT_FLAT            (first pass)
       finish_key.py KEY_ALL CIPHERTEXT OUT_TSV PLACEMENT   (second pass: uses and grades)"""
import sys, re, collections
kall, cip, out = sys.argv[1:4]
place = sys.argv[4] if len(sys.argv) > 4 else None
key = {int(l.split()[0]): l.split()[1] for l in open(kall)}
train = dict(key)
STOPS = {502, 886, 710, 708, 128, 2613, 2378}
LATER = {3072:"en", 1561:"vous", 862:"duche", 965:"so", 437:"vi", 2187:"rois", 30:"hollande", 467:"der", 2431:"pour", 1115:"petersbourg", 268:"koe", 989:"g",
 378:"berg", 363:"nom", 603:"officier", 719:"za", 1133:"ordres", 476:"porteur", 422:"cor", 248:"fou", 2374:"monsieur", 335:"l", 897:"mission", 2188:"v",
 1119:"dra", 480:"vous", 1402:"est", 2597:"leon", 151:"sans", 1074:"serve", 933:"per", 612:"ation", 147:"accele", 1395:"es", 36:"main", 290:"luidonn",
 1168:"pointresiste", 1884:"ne", 3450:"l", 2920:"che", 614:"sattendre", 2370:"cou", 2790:"sser", 154:"ig", 956:"norer", 1887:"il", 980:None, 316:None, 242:None}
NOTE = {316:"'toujours' at 29.07 but 'lai(sser)' at 32.10: open", 242:"'peut' at 25.04 but part of 'porteur' at 32.05: open", 2432:"'t' at 22.06, 'bien' at 24.10: open",
 61:"no letters in the clear text (que vous ... a Constantinople); perhaps 'avez'", 1252:"no letters in the clear text (si il est ...)",
 36:"'main' at 25.01; 'actuellement' in the clear text at 29.01, perhaps 'maintenant'", 2597:"'leon' twice; 'ont' in the clear text at 30.02",
 1402:"'est' twice; no letters left for it at 24.08", 3450:"was 'el' in the frozen key; 'l' fits all uses", 2920:"was 'ch' in the frozen key",
 614:"was 's' in the frozen key; 2613 is a stop at its other uses", 1887:"'qu'il' at 27.04, 'il' twice in views 31-32"}
for g, v in LATER.items():
    if v: key[g] = v
    else: key.pop(g, None)
for g in STOPS: key.pop(g, None)
if not place:
    with open(out, "w") as f:
        for g, v in sorted(key.items()): f.write(f"{g} {v} 1 1\n")
    sys.exit()
uses = collections.Counter()
for l in open(cip):
    m = re.match(r"\d\d\.\d\d: (.*)", l)
    if m:
        for t in m[1].split(): uses[int(t.rstrip("?"))] += 1
ok = collections.Counter()
for l in open(place):
    if l.startswith("H "):
        p = l.rstrip("\n").split(" "); g, s = int(p[1]), p[2]; v = key.get(g)
        if v and s and (s == v or (len(v) >= 3 and s.startswith(v)) or (len(s) >= 3 and v.startswith(s))): ok[g] += 1
cnt = collections.Counter()
with open(out, "w") as f:
    f.write("group\tvalue\tuses\tagreeing\tgrade\tbasis\tnote\n")
    for g in sorted(uses):
        v = key.get(g, "")
        grade = "stop" if g in STOPS else "open" if not v else "confirmed" if ok[g] >= 2 else "probable"
        basis = "" if grade == "open" else "frozen" if (g in train and train[g] == v) or g in (502, 886, 710, 708, 128) else "later"
        cnt[grade, basis] += 1
        f.write(f"{g}\t{v}\t{uses[g]}\t{ok[g]}\t{grade}\t{basis}\t{NOTE.get(g, '')}\n")
print(sum(uses.values()), "groups", len(uses), "numbers", dict(cnt))
print("open:", [g for g in sorted(uses) if g not in key and g not in STOPS])
print("groups with a value or stop:", sum(n for g, n in uses.items() if g in key or g in STOPS))
