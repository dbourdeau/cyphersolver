"""Key from the training alignment (align2 output) plus corrections made by hand on the training part only (views 22-30).
Usage: build_key.py ALIGNMENT KEY_ALL KEY_CONFIRMED TABLE"""
import sys, collections
al, kall, kconf, table = sys.argv[1:5]
# limits between neighbours and values settled by hand; 0 = sign without value (stop); None = open
HAND = {2255:"non", 298:"cer", 983:"con", 936:"a", 954:"votreexcellence", 345:"russie", 385:"prusse", 250:"france", 1398:"roi", 1566:"ditalie",
 411:"la", 2615:"la", 3123:"la", 79:"quel", 102:"cette", 63:"aujourdhui", 109:"qui", 130:"lasublimeporte", 150:"armee", 155:"il", 463:"s", 614:"s",
 1560:"quelle", 159:"et", 185:"or", 237:"fer", 312:"de", 317:"tou", 526:"et", 471:"particuliere", 491:"po", 2242:"ur", 631:"c", 683:"les", 685:"lettre",
 700:"cette", 726:"faire", 727:"que", 728:"pour", 734:"vous", 3455:"vous", 842:"et", 847:"valachie", 854:"obt", 1408:"enir", 856:"me", 869:"dan",
 872:"al", 2861:"ter", 652:"able", 479:"able", 901:"desire", 306:"constantinople", 1020:"constante", 967:"d", 2860:"conclu", 1198:"un", 1191:"te",
 1221:"au", 1411:"cherch", 316:"toujours", 723:"moyens", 469:"des", 1883:"pos", 2863:"vent", 3121:"er", 3285:"entre", 3292:"un", 3287:"i",
 348:"turc", 1053:"troupe", 993:"con", 116:"clu", 212:"au", 121:"pu", 1077:"interret", 260:"demande", 2599:"stent", 517:"seule", 1879:"la", 446:"saxe",
 190:"t", 611:"a", 1044:"r", 350:"u", 360:"en", 375:"les", 412:"ge", 1138:"ni", 822:"evenement", 1189:"souverain", 929:"par", 866:"re", 145:"r", 770:"cho",
 1392:"conduit", 1168:None, 502:0, 886:0, 710:0, 708:0, 128:0, 36:None, 2597:None, 2613:None, 2432:None, 2378:None, 1402:None, 151:None, 1395:None,
 1561:None, 3072:None, 290:None, 1252:None, 422:None, 248:None, 147:None, 933:None, 612:None}
rows = [l.split() for l in open(al) if l.startswith("A ")]
d = collections.defaultdict(collections.Counter)
for r in rows: d[int(r[1])][r[2] if len(r) == 4 else ""] += 1
key = {}
for g, c in d.items():
    if g in HAND: key[g] = HAND[g]
    else:
        v, n = c.most_common(1)[0]
        key[g] = v if v and (len(c) == 1 or n >= 2) else None
key[190] = "t"; d[190][""] += 1; d[130][""] += 0
def write(p, items):
    with open(p, "w") as f:
        for g, v, u, a in items: f.write(f"{g} {v} {u} {a}\n")
if table == "-":                                            # first pass: uses only
    write(kall, [(g, v, sum(d[g].values()), 0) for g, v in sorted(key.items()) if v])
else:                                                       # second pass: count the agreeing uses in the placement of the training part
    ok = collections.Counter(); us = collections.Counter()
    for l in open(table):
        if not l.startswith("H "): continue
        p = l.split(" "); g, s = int(p[1]), p[2]; us[g] += 1; v = key.get(g)
        if v and s and (s == v or (len(v) >= 3 and s.startswith(v)) or (len(s) >= 3 and v.startswith(s))): ok[g] += 1
    it = [(g, v, us[g], ok[g]) for g, v in sorted(key.items()) if v]
    write(kall, it); write(kconf, [x for x in it if x[3] >= 2])
    print(len(key), "numbers;", len(it), "with a value;", sum(x[3] >= 2 for x in it), "confirmed;", sum(v == 0 for v in key.values()), "stops;", sum(v is None for v in key.values()), "open")
    for x in it:
        if x[2] > x[3]: print(x, end=" ")
    print()
