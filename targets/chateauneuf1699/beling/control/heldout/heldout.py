import re, sys, random, unicodedata, json
def norm(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalpha() and c.isascii())
    return s.replace("j", "i").replace("y", "i").replace("v", "u")
K = {}
for l in open(sys.argv[1]).read().splitlines()[1:]:
    a, b = l.split("\t")[:2]; K[int(a)] = b
TX = open(sys.argv[2]).read()
HZ = " ".join(l for l in open("hurmuzaki_15june1693.txt").read().splitlines() if not l.startswith("#"))
# cipher passage: after the [blank] marker up to the clear "L'aga"
body = TX[TX.index("{[blank]}") + 9: TX.index("{L'aga")]
body = "\n".join(l for l in body.splitlines() if not l.startswith("@"))
cseg = [s.split() for s in re.split(r"\{[^}]*\}", body)]
cseg = [[int(g.strip("?")) for g in s] for s in cseg if s]
# plaintext segments split at the clear chunks shared by copy and print
cuts = ["on est persuadé en cette Cour que", "J’escrivis au commencement de ce mois", "Je prieray",
        "et jusqu’à ce temps-là je m’adresserai", "tout ce qui se passera en ce pays qui pourra"]
pseg = []; rest = HZ
for c in cuts:
    i = rest.index(c); pseg.append(rest[:i]); rest = rest[i + len(c):]
pseg.append(rest)
assert len(cseg) == len(pseg) == 6, (len(cseg), len(pseg))
def strip_brackets(g):
    out = []; nul = False
    for n in g:
        if n == 410: nul = True
        out.append((n, nul or 401 <= n <= 409 or n == 420))
        if n == 420: nul = False
    return out
def lev(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1): q.append(min(p[j] + 1, q[-1] + 1, p[j - 1] + (x != y)))
        p = q
    return p[-1]
def align(groups, text, key):
    T = norm(text); n = len(groups); L = len(T); INF = 1e9
    D = [[INF] * (L + 1) for _ in range(n + 1)]; B = {}; D[0][0] = 0
    for i, (g, isnul) in enumerate(groups):
        v = None if isnul else norm(key.get(g, "")) if key.get(g) is not None else None
        for a in range(L + 1):
            if D[i][a] >= INF: continue
            for k in range(0, 13):
                b = a + k
                if b > L: break
                s = T[a:b]
                if isnul: c = 0 if k == 0 else 2 + k
                elif v is None or g not in key: c = 1.2 if k else 1.5
                elif v == "": c = 0 if k == 0 else 2 + k
                else: c = lev(s, v)
                if D[i][a] + c < D[i + 1][b]: D[i + 1][b] = D[i][a] + c; B[i + 1, b] = a
    b = L; spans = []
    for i in range(n, 0, -1): a = B[i, b]; spans.append((a, b)); b = a
    spans.reverse()
    return T, spans
def measure(key, verbose=False):
    have = ok = 0; wl = wok = 0; rows = []
    for g, t in zip(cseg, pseg):
        G = strip_brackets(g); T, sp = align(G, t, key)
        cov = [False] * len(T)
        for (n, isnul), (a, b) in zip(G, sp):
            v = key.get(n)
            hit = None
            if not isnul and v not in (None, ""):
                have += 1; hit = norm(v) == T[a:b]; ok += hit
                if hit:
                    for x in range(a, b): cov[x] = True
            rows.append((n, "null" if isnul else v, T[a:b], hit))
        pos = 0
        for w in re.findall(r"[^\s’'-]+", t):
            nw = norm(w)
            if not nw: continue
            j = T.index(nw, pos); wl += 1; wok += all(cov[j:j + len(nw)]); pos = j + len(nw)
    return ok / have, wok / wl, have, ok, wl, wok, rows
M, W, have, ok, wl, wok, rows = measure(K)
print("REAL  M=%.3f (%d/%d groups)  W=%.3f (%d/%d words)" % (M, ok, have, W, wok, wl))
random.seed(1); C = []
keys = [k for k in K if K[k] != "" and k not in (410, 420)]
for r in range(50):
    vals = [K[k] for k in keys]; random.shuffle(vals); K2 = dict(K); K2.update(zip(keys, vals))
    C.append(measure(K2)[0])
print("CONTROL mean M=%.3f max=%.3f" % (sum(C) / len(C), max(C)))
print("PASS" if M >= 0.80 and sum(C) / len(C) <= 0.30 and max(C) < M else "MISS")
if len(sys.argv) > 3:
    json.dump(rows, open(sys.argv[3], "w"), ensure_ascii=False, indent=0)
