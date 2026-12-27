"""Apply CRITERE-lewenhaupt.md. Usage: lew_promote.py <targets/lewenhaupt1707 directory> [out.tsv]"""
import sys, os, re

base = sys.argv[1]


def read(p):
    return open(os.path.join(base, p), encoding="utf-8").read()


def table(p, col):
    out = {}
    for l in read(p).splitlines():
        f = l.split("\t")
        if not l.startswith("#") and len(f) > col and f[0].isascii() and f[0].isdigit():
            out[f[0]] = f[col]
    return out


key = table("key.tsv", 1)
prop = table("verification_kubafracek/proposed_values.tsv", 1)


def N(s):
    s = s.lower()
    for a, b in (("ä", "a"), ("ö", "o"), ("ü", "u"), ("v", "u"), ("j", "i"), ("y", "i"), ("ck", "k"),
                 ("tz", "z"), ("th", "t"), ("c", "k")):
        s = s.replace(a, b)
    s = re.sub(r"[^a-z]", "", s)
    return re.sub(r"(.)\1+", r"\1", s)


def stream(path):
    """(groups, line index of each group, gloss per line)"""
    groups, where, gloss = [], [], []
    g = ""
    for l in read(path).splitlines():
        if l.startswith("G"):
            g = l[1:].strip()
        elif l.startswith("C"):
            gloss.append(g)
            g = ""
            for x in re.findall(r"\d+", l[1:]):
                groups.append(x)
                where.append(len(gloss) - 1)
    return groups, where, gloss


v1 = [stream("verification/gloss_v1/%s.txt" % n) for n in ("00188", "00189", "00190")]
# the three pages are one continuous text
g, w, gl = [], [], []
for a, b, c in v1:
    w += [i + len(gl) for i in b]
    g += a
    gl += c
readers = [stream("verification/gloss_v2/blind_00191/lecteur%d.txt" % i) for i in (1, 2, 3)]

rows = [l.split("\t") for l in read("verification_kubafracek/words.tsv").splitlines()[1:]]


def held(word, gloss_text):
    target = N(word)
    toks = gloss_text.split()
    for i in range(len(toks)):
        for j in range(i + 1, min(i + 4, len(toks) + 1)):
            span = " ".join(toks[i:j])
            if N(span) == target:
                return True
            if span[-1] in ".:" and len(N(span)) >= 5 and target.startswith(N(span)):
                return True
    return False


def find(s, grp, prev, nxt):
    groups, where, gloss = s
    n = len(grp)
    hits = []
    for i in range(len(groups) - n + 1):
        if groups[i:i + n] != grp:
            continue
        if n <= 2:
            before = i > 0 and prev and groups[i - 1] == prev
            after = i + n < len(groups) and nxt and groups[i + n] == nxt
            if not (before or after):
                continue
        hits.append(i)
    return hits


out, promoted = [], 0
for k, r in enumerate(rows):
    page, line, groups, frozen, withp, word, grade = r[:7]
    if grade.strip() != "probable":
        continue
    grp = groups.split()
    absent = [x for x in grp if x not in key]
    spelled = "".join((key.get(x) if x in key else prop.get(x, "?").split("/")[0].strip()) or "" for x in grp)
    alts = ["".join((key.get(x) if x in key else a.strip()) or "" for x in grp)
            for x in absent[:1] for a in prop.get(x, "?").split("/")]
    cond1 = bool(absent) and all(x in prop for x in absent) and N(word) in [N(spelled)] + [N(a) for a in alts]
    why, ok = "", False
    if not cond1:
        why = "not a value-only hole"
    else:
        prev = rows[k - 1][2].split()[-1] if k else None
        nxt = rows[k + 1][2].split()[0] if k + 1 < len(rows) else None
        hits = find((g, w, gl), grp, prev, nxt)
        for i in hits:
            lines = {w[i], w[i + len(grp) - 1]}
            lines |= {x - 1 for x in lines if x > 0}
            for x in sorted(lines):
                if held(word, gl[x]):
                    ok, why = True, "v1 gloss: " + gl[x]
        n_read, text = 0, ""
        for s in readers:
            found = False
            for i in find(s, grp, prev, nxt):
                lines = {s[1][i], s[1][i + len(grp) - 1]}
                lines |= {x - 1 for x in lines if x > 0}
                for x in lines:
                    if held(word, s[2][x]):
                        found, text = True, s[2][x]
                hits.append(i)
            n_read += found
        if n_read >= 2:
            ok, why = True, "00191 (%d/3): %s" % (n_read, text)
        if not ok:
            why = "groups not found in duplicate" if not hits else "gloss does not hold the word"
    promoted += ok
    out.append("\t".join([page, line, groups, word, "promoted" if ok else "held", why]))

print("page\tline\tgroups\tword\tverdict\treason")
print("\n".join(out))
print("# probable %d, promoted %d, 669+%d = %d/719 = %.4f" %
      (len(out), promoted, promoted, 669 + promoted, (669 + promoted) / 719))
