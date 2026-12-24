"""List where signs.txt differs from ../rest/signs.txt on the eleven pages both transcribe (ff. 87v-88r, 112v-116v).

    python3 tools/compare_rest.py

The two lists use different labels for the same shapes, so they cannot be compared as text. Each page is aligned sign by sign;
from the aligned pairs the script learns which label of one list regularly stands for which label of the other, and aligns
again with that knowledge until the pairing settles. A place is listed when the two signs are not such a regular pair, or
when only one list has a sign. Plain-writing blocks {...} are not compared, but they count in the sign positions."""
import collections
import re

VIEW = {"87v": 151, "88r": 152, "112v": 193, "113r": 194, "113v": 195, "114r": 196, "114v": 197, "115r": 198, "115v": 199,
        "116r": 200, "116v": 201}
TOKEN = r"\{[^}]*\}|\[[^\]]*\]\??|\S+"
GAP = -1.0


def signs(path, pattern, view):
    pages = collections.defaultdict(list)
    for line in open(path, encoding="utf-8"):
        m = re.match(pattern, line)
        if not m or view(m) is None:
            continue
        for i, t in enumerate(re.findall(TOKEN, m[3]), 1):
            if not t.startswith("{"):
                doubt = t.endswith("?") and t not in ("?", "[?]")
                pages[view(m)].append((t[:-1] if doubt else t, f"{m[1]}.{m[2]}.{i}", doubt))
    return pages


def align(a, b, score):
    n, m = len(a), len(b)
    d = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        d[i][0] = i * GAP
    for j in range(1, m + 1):
        d[0][j] = j * GAP
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            d[i][j] = max(d[i - 1][j - 1] + score(a[i - 1], b[j - 1]), d[i - 1][j] + GAP, d[i][j - 1] + GAP)
    i, j, out = n, m, []
    while i or j:
        if i and j and d[i][j] == d[i - 1][j - 1] + score(a[i - 1], b[j - 1]):
            out.append((i - 1, j - 1)); i -= 1; j -= 1
        elif i and d[i][j] == d[i - 1][j] + GAP:
            out.append((i - 1, None)); i -= 1
        else:
            out.append((None, j - 1)); j -= 1
    return out[::-1]


def key(*paths):
    k = {}
    for p in paths:
        for line in open(p, encoding="utf-8"):
            a = line.rstrip("\n").split("\t")
            if len(a) > 1 and not line.startswith("#") and a[0] not in ("sign", "label"):
                k.setdefault(a[0].rstrip("*"), a[1])
    return k


def letters(v):
    return re.sub(r"[^a-z]", "", (v or "").lower().replace("v", "u").replace("j", "i").replace("y", "i"))


if __name__ == "__main__":
    rest = signs("../rest/signs.txt", r"(\d+[rv])\.(\d+)\s*\|\s*(.*)", lambda m: VIEW.get(m[1]))
    ours = signs("signs.txt", r"(\d+)\.(\d+)\s*\|\s*(.*)", lambda m: int(m[1]) if int(m[1]) in VIEW.values() else None)
    pairs = collections.Counter()
    for turn in range(6):
        if turn == 0:
            score = lambda x, y: 0.1 if x == y else 0.0
        else:
            a, b, old = collections.Counter(), collections.Counter(), dict(pairs)
            for (x, y), c in old.items():
                a[x] += c; b[y] += c
            score = lambda x, y, old=old, a=a, b=b: 4 * old.get((x, y), 0) / (a[x] + b[y]) - 0.6
        aligned = {v: align([s[0] for s in rest[v]], [s[0] for s in ours[v]], score) for v in rest}
        pairs = collections.Counter((rest[v][i][0], ours[v][j][0]) for v, o in aligned.items() for i, j in o
                                    if i is not None and j is not None)
    by_rest, by_ours = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter)
    for (x, y), c in pairs.items():
        by_rest[x][y] += c; by_ours[y][x] += c

    def regular(x, y):
        top_x, top_y = by_rest[x].most_common(1)[0][0] == y, by_ours[y].most_common(1)[0][0] == x
        return x == y or (top_x and top_y) or (pairs[x, y] >= 3 and (top_x or top_y))

    rk, ok = key("../rest/key.tsv"), key("key_chart.tsv", "key_added.tsv")
    rows, same = [], 0
    for v, o in aligned.items():
        for i, j in o:
            r = rest[v][i] if i is not None else None
            u = ours[v][j] if j is not None else None
            if r and u and regular(r[0], u[0]):
                same += 1
                continue
            kind = "only here" if not r else "only rest" if not u else \
                "shape label" if letters(rk.get(r[0])) and letters(rk.get(r[0])) == letters(ok.get(u[0])) else "sign"
            rows.append((kind, r[1] if r else "-", r[0] if r else "-", (rk.get(r[0]) or "-") if r else "-",
                         u[1] if u else "-", (u[0] + ("?" if u[2] else "")) if u else "-", (ok.get(u[0]) or "-") if u else "-"))
    n = collections.Counter(r[0] for r in rows)
    print(f"# rest {sum(map(len, rest.values()))} signs, here {sum(map(len, ours.values()))} signs, {same} regular pairs; "
          f"{n['sign']} places with different signs, {n['only here']} signs only here, {n['only rest']} only in rest, "
          f"{n['shape label']} with two labels for one letter")
    print("kind\trest place\trest sign\trest value\tplace here\tsign here\tvalue here")
    for r in rows:
        print("\t".join(r))
