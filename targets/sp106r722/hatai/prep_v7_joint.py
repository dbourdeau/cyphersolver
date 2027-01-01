#!/usr/bin/env python3
"""
Build v7 joint corpus (R722 v3 with R661/R684/R656/R720 fixes + all 18 verbatim phi fragments)
and the complete 200-599 frequency table from R667 p.1 + R667 p.3 + R684 p.2.
"""
import re, math, random, struct
from collections import Counter

BASE = "."

# 1. Apply the 4 newly confirmed worksheet fixes to r722_manuscript_v2 -> r722_manuscript_v3.txt
txt = open(f"{BASE}/r722_manuscript_v2.txt").read()
fixes = [
    ("11 <Io mi credo che questi siano> 350 446 432 494 395 296+ 219",
     "11 <Io mi credo che questi siano> 350 446 432 494 347 395 296+ 219"),
    ("26 <al> 406 432 <di V. E. et l'istesso a me lo confirma>",
     "26 <al> 406 432^o <di V. E. et l'istesso a me lo confirma>"),
    ("29 <-zarebbono> 541 447 215 444 207 238 463 127 245 235",
     "29 <-zarebbono> 541 442 215 444 504 207 238 463 127 245 235"),
    ("39 <dirle una etc. et l'altra che come> 247 367 244 494 239",
     "39 <dirle una etc. et l'altra che come> 247 367 244 494 289"),
]
for old, new in fixes:
    assert old in txt, f"Fix target not found: {old}"
    txt = txt.replace(old, new, 1)
open(f"{BASE}/r722_manuscript_v3.txt", "w").write(txt)
print("Wrote r722_manuscript_v3.txt (4 worksheet-confirmed fixes applied)")

# 2. Verbatim fragments of the second letter phi from R684 p.1, R720 p.2, R661 p.2, R656 p.1
phi_fragments = [
    # (label, lctx, rctx, tokens_str)
    ("phi_l01", "-", "-", "367 293 247 393 297"),
    ("phi_l02", "-", "-", "320^o 493 427 495 377 291"),
    ("phi_l03a", "-", "-", "526 293 536 541"),
    ("phi_l03b", "-", "-", "541 325 323 513 249"),
    ("phi_l05", "-", "-", "464 254 513 350 467 533"),
    ("phi_l07", "-", "-", "325 323 513 201"),
    ("phi_l09", "-", "-", "297 293 217 289 375"),
    ("phi_l10", "-", "-", "350 275"),
    ("phi_l11a", "-", "-", "438+ 254 513 350 467 272"),
    ("phi_l11b", "-", "-", "272 232 235 430 442"),
    ("phi_l11c", "-", "-", "350 273 463 353"),
    ("phi_l12", "-", "-", "297 288 297 275 217 319 238 444"),
    ("phi_l13a", "-", "-", "288 247 459 244 296"),
    ("phi_l13b", "-", "-", "427 459 245 244 210 249"),
    ("phi_l15a", "-", "-", "272 334 335 407 314 316 427"),
    ("phi_l15b", "-", "il", "459 445 211 210 244"),
    ("phi_l16", "-", "-", "288 444 210_ 215_ 213_"),
    ("phi_l19", "-", "-", "430_ 335 207 413 334 297_"),
    ("phi_l20", "-", "-", "288 444 210_ 215_ 204_ 203_"),
    ("phi_l21", "-", "-", "369 232 347 378 232"),
    ("phi_l24", "-", "-", "526 293 536 540"),
    ("phi_l26", "-", "-", "314 395 293 395 253"),
]

# Parse R722 v3 into bare segments (splitting at diacritics)
def clean_alpha(s):
    return re.sub(r"[^a-z]", "", s.lower().replace("j", "i"))

stream = []
for line in txt.splitlines():
    line = line.strip()
    if not line or line.startswith("#"): continue
    m = re.match(r"^(\d+)\s+(.*)$", line)
    for part in re.finditer(r"<[^>]+>|/|--|\S+", m.group(2)):
        s = part.group(0)
        if s.startswith("<"): stream.append(("C", clean_alpha(s[1:-1])))
        elif s == "--": stream.append(("B", ""))
        elif s == "/": continue
        else:
            num = int(re.match(r"^(\d+)", s).group(1))
            dia = s[len(str(num)):]
            stream.append(("N", num, dia))

def extract_bare_segs(stream_items):
    segs, cur, lctx = [], [], ""
    for it in stream_items:
        if it[0] == "C":
            if cur:
                segs.append((lctx, cur, it[1][:4]))
                cur = []
            lctx = it[1][-4:]
        elif it[0] == "B":
            if cur:
                segs.append((lctx, cur, ""))
                cur = []
            lctx = ""
        else:
            num, dia = it[1], it[2]
            if dia == "":
                cur.append(num)
            else:
                if cur:
                    segs.append((lctx, cur, ""))
                    cur = []
                lctx = ""
    if cur: segs.append((lctx, cur, ""))
    return segs

segs_r722 = extract_bare_segs(stream)

# Extract bare segments from phi_fragments
segs_phi = []
for lbl, lc, rc, tstr in phi_fragments:
    cur = []
    lctx = "" if lc == "-" else lc
    toks = tstr.split()
    for idx, s in enumerate(toks):
        num = int(re.match(r"^(\d+)", s).group(1))
        dia = s[len(str(num)):]
        if dia == "":
            cur.append(num)
        else:
            if cur:
                segs_phi.append((lctx, cur, ""))
                cur = []
            lctx = ""
    if cur:
        segs_phi.append((lctx, cur, "" if rc == "-" else rc))

segs_joint = segs_r722 + segs_phi

def save_segs(path, segs):
    with open(path, "w") as out:
        for lc, cs, rc in segs:
            out.write(f"{lc or '-'}\t{rc or '-'}\t{' '.join(map(str, cs))}\n")
    toks = [c for _, cs, _ in segs for c in cs]
    pairs = sum(len(cs)-1 for _, cs, _ in segs)
    print(f"{path.split('/')[-1]:24s}: {len(segs):2d} segs, {len(toks):3d} toks, {len(set(toks)):3d} types, {pairs:3d} pairs")

save_segs(f"{BASE}/r722_v7_bare.txt", segs_r722)
save_segs(f"{BASE}/r722_v7_joint.txt", segs_joint)

# Check bigram overlap between R722 and phi!
p722 = Counter((cs[i], cs[i+1]) for _, cs, _ in segs_r722 for i in range(len(cs)-1))
pphi = Counter((cs[i], cs[i+1]) for _, cs, _ in segs_phi for i in range(len(cs)-1))
pjoint = p722 + pphi
shared_bg = set(p722) & set(pphi)
print(f"\nShared bigrams between R722 and phi ({len(shared_bg)}): {sorted(shared_bg)}")
# Check Z-score of joint corpus
all_t = [c for _, cs, _ in segs_joint for c in cs]
real_bg_rep = sum(v*(v-1) for v in pjoint.values())
rng = random.Random(1)
sh = []
for _ in range(200):
    pool = list(all_t); rng.shuffle(pool); it = iter(pool)
    sp = Counter()
    for _, cs, _ in segs_joint:
        ss = [next(it) for _ in cs]
        for i in range(len(ss)-1): sp[(ss[i], ss[i+1])] += 1
    sh.append(sum(v*(v-1) for v in sp.values()))
m = sum(sh)/len(sh)
sd = (sum((x-m)**2 for x in sh)/len(sh))**0.5
print(f"Joint R722+phi bigram repeat score = {real_bg_rep} vs shuf = {m:.1f}+/-{sd:.1f} (Z = {(real_bg_rep-m)/sd:+.2f})")

# Save complete 200-599 frequency table (R667 p.1 + R667 p.3 + R684 p.2)
full_grid_cnt = {
    # R667 p.1 (00-37)
    201:11, 204:4, 206:1, 207:18, 402:1, 404:12, 405:1, 406:3, 504:6, 506:3, 507:1,
    209:1, 210:2, 211:2, 212:2, 213:1, 215:5, 217:6, 313:7, 314:8, 316:4, 411:2, 412:3, 413:4, 414:1, 509:3, 510:4, 511:6, 513:2, 515:5,
    219:7, 319:1, 321:1, 323:5, 325:3, 326:1, 327:2, 423:1, 426:1, 427:8, 525:9, 526:9,
    232:12, 235:4, 236:1, 328:1, 331:2, 332:1, 333:2, 334:9, 335:3, 430:9, 432:3, 434:6, 436:5, 530:1, 533:3, 534:1, 536:5, 537:1,
    # R667 p.3 (38-77)
    238:8, 240:1, 244:15, 245:12, 246:3, 247:9, 340:1, 343:1, 347:9, 442:3, 444:14, 445:1, 446:3, 540:13, 541:8, 542:5, 543:1, 544:1, 545:2,
    248:1, 249:1, 250:3, 253:1, 254:3, 350:13, 352:1, 355:1, 449:2, 450:1, 457:2,
    261:1, 360:1, 362:1, 365:3, 366:5, 367:8, 459:4, 462:1, 463:9, 464:9, 466:1, 467:1,
    272:5, 275:9, 368:2, 369:5, 370:2, 375:1, 377:19, 471:1, 474:1,
    # R684 p.2 (78-99)
    378:5, 280:6, 281:1, 381:1, 282:1, 283:8, 284:1, 485:1, 286:1, 487:3, 288:2, 488:1,
    289:1, 290:7, 391:4, 491:6, 293:17, 393:8, 493:2, 294:4, 494:4, 295:1, 395:15, 495:25,
    296:12, 297:19, 499:1,
}
with open(f"{BASE}/r667_r684_full_counts.tsv", "w") as out:
    for k in sorted(full_grid_cnt):
        out.write(f"{k}\t{full_grid_cnt[k]}\n")
print(f"Saved complete 200-599 grid counts: {len(full_grid_cnt)} types, {sum(full_grid_cnt.values())} total tokens!")

# Save anchor-pinned shuffled control of joint corpus
ANCHORS = set(list(range(209,214)) + list(range(231,236)) + list(range(244,249)) +
              list(range(333,338)) + list(range(366,371)) + list(range(375,380)) +
              list(range(510,515)) + [525, 283])
rng2 = random.Random(42)
free_pool = [c for _, cs, _ in segs_joint for c in cs if c not in ANCHORS]
rng2.shuffle(free_pool)
it = iter(free_pool)
with open(f"{BASE}/r722_v7_joint_shuf.txt", "w") as out:
    for lc, cs, rc in segs_joint:
        shcs = [c if c in ANCHORS else next(it) for c in cs]
        out.write(f"{lc or '-'}\t{rc or '-'}\t{' '.join(map(str, shcs))}\n")
print("Saved r722_v7_joint_shuf.txt")
