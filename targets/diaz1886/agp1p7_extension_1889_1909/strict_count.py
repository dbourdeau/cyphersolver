"""Strict word count for the 25 Clave del Sr. Presidente telegrams of the agp1p7 extension (PR #2588).

Rules (maintainers' integration, 17 Dec 2026):
- Cipher words: the words of the Spanish reading in readings_es_en.md that stand where the transcription has
  cipher groups. The clear words of the transcription are matched in order against the reading (anchored on runs
  of clear words); every reading word between two clear anchors is a cipher word.
- A cipher word is a hole when the reading marks it ([code], [...], [word], ?, or a supplied word in brackets),
  or when it rests on a value proposed in new_keys.tsv (listed by hand in NEW_KEY_WORDS from the starred output of
  texts/<DLI>_decryption.txt). Proposed values stay holes until a contemporary plaintext confirms them.
Run from the repository root: python targets/diaz1886/agp1p7_extension_1889_1909/strict_count.py
Writes strict_count.tsv next to this file.
"""
import os, re, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))

# reading words (as written in the Spanish reading) that rest on a proposed new_keys.tsv value; a word listed twice
# is two occurrences, taken in reading order
NEW_KEY_WORDS = {
    "DLI.10.1881.1": ["salve"],
    "DLI.10.1904.1": ["proteger", "personalidades", "subirá"],            # gasto, 2nd proteger already holes
    "DLI.10.1945.1": ["tranquilizo"],
    "DLI.11.2057.1": ["presidente"],
    "DLI.12.2279.1": ["leyes", "clase"],                                  # gasto already a hole
    "DLI.12.2349.1": ["gastos"],
    "DLI.12.2355.1": ["procurará", "debilidad"],
    "DLI.12.2364.1": ["jurisdicción", "siguientes", "adivinarse", "criterio", "conducta", "observamos", "infraganti", "pena"],
    "DLI.12.2399.1": ["logra", "aprehensión", "contrabandistas"],
    "DLI.13.2466.1": ["definitivo"],
    "DLI.14.2648.1": ["Blaine", "refirió", "presumido", "senadores", "pedimento", "Blaine", "pedimento", "tratado", "secretaría"],  # ad in extrad[257]ción, aprehension at [654] already holes
    "DLI.19.3627.1": ["conviene", "criterio", "público", "diputados", "realmente", "convendría", "criterio", "mismo", "deseo", "Ramírez", "deseo", "criterio"],  # ab in a run the reading leaves open
    "DLI.24.4649.1": ["regir", "realmente", "suprimirían", "ley", "cobrarlas", "suprimieron"],
    "DLI.26.5126.1": ["presidente"],
    "DLI.27.5326.1": ["desempeñar"],                                    # ad in Ad[332][230] already a hole
    "DLI.28.5445.1": ["cajita", "tridigistina", "meta", "usado", "semana"],
    "DLI.29.5621.1": ["sacar", "llevarlo"],
    "DLI.35.6948.1": ["electorales"],
    "DLI.35.6966.1": ["publique"],
    "DLI.39.7706.1": ["preguntó", "encargo", "apreciable", "afirmativamente", "escribí"],
    "DLI.39.7720.1": ["periódicos", "capital", "clubs", "corriente", "público", "comentarios", "términos", "civilizado"],
}

def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9\[\]…?+=]", "", s)

def is_hole(w):
    return "[" in w or "…" in w or "?" in w

def words(text):
    out = []
    for t in re.split(r"[\s—]+", text):
        t = t.strip(".,;:()*«»\"¿¡")
        if t:
            out.append(t)
    return out

def segments(body):
    """Alternating clear-word runs and cipher runs of the transcription."""
    segs, cur, kind = [], [], None
    for t in re.split(r"[\s.\-=,;:]+", body):
        if not t:
            continue
        k = "cipher" if re.fullmatch(r"\d+(cs)?(\[\?\])?|quintales|gsgs|q'", t) else "clear"
        if k != kind and cur:
            segs.append((kind, cur)); cur = []
        kind = k; cur.append(t)
    if cur:
        segs.append((kind, cur))
    return segs

def count(tid, spanish):
    tr = open(os.path.join(HERE, "texts", tid + "_transcription.txt"), encoding="utf-8").read()
    body = "\n".join(l for l in tr.splitlines() if not l.startswith("#"))
    rw = words(spanish)
    rn = [norm(w) for w in rw]
    # items: one per clear word, one per cipher run
    items = []
    for kind, seg in segments(body):
        if kind == "clear":
            items += [("clear", norm(w)) for w in words(" ".join(seg))]
        else:
            items.append(("cipher", None))
    # alignment by dynamic programming: a clear word matches the same reading word (cost 0) or is missing from
    # the reading (cost 1); a cipher run takes any number of reading words (cost 0, or 0.5 for none); a reading
    # word outside every run is an editorial addition (cost 1) and is not a cipher word
    INF = float("inf")
    n, m = len(rw), len(items)
    cost = [[INF] * (m + 1) for _ in range(n + 1)]
    back = [[None] * (m + 1) for _ in range(n + 1)]
    cost[0][0] = 0
    for i in range(n + 1):
        for j in range(m + 1):
            c = cost[i][j]
            if c == INF:
                continue
            if i < n and c + 1 < cost[i + 1][j]:
                cost[i + 1][j] = c + 1; back[i + 1][j] = ("extra", i, j)
            if j < m:
                kind, w = items[j]
                if kind == "clear":
                    if i < n and rn[i] == w and c < cost[i + 1][j + 1]:
                        cost[i + 1][j + 1] = c; back[i + 1][j + 1] = ("match", i, j)
                    if c + 1 < cost[i][j + 1]:
                        cost[i][j + 1] = c + 1; back[i][j + 1] = ("skip", i, j)
                else:
                    if c + 0.5 < cost[i][j + 1]:
                        cost[i][j + 1] = c + 0.5; back[i][j + 1] = ("empty", i, j)
                    for k in range(i + 1, n + 1):
                        if c < cost[k][j + 1]:
                            cost[k][j + 1] = c; back[k][j + 1] = ("run", i, j)
    clear = [True] * n
    i, j = n, m
    while (i, j) != (0, 0):
        op, pi, pj = back[i][j]
        if op == "run":
            for k in range(pi, i):
                clear[k] = False
        i, j = pi, pj
    cw = [w for w, c in zip(rw, clear) if not c]
    nk = list(NEW_KEY_WORDS.get(tid, []))
    marks = []
    for w in cw:
        if is_hole(w):
            marks.append("hole")
        elif w in nk:
            nk.remove(w); marks.append("proposed")
        else:
            marks.append("read")
    return cw, marks, nk

def main():
    md = open(os.path.join(HERE, "readings_es_en.md"), encoding="utf-8").read()
    rows = []
    for s in re.split(r"\n### \d+\. ", md)[1:]:
        tid = re.match(r"`([^`]+)`", s).group(1)
        sp = re.search(r"- \*\*Spanish[^*]*\*\*: (.*)", s).group(1)
        state = re.search(r"- \*\*State\*\*: `([^`]+)`", s).group(1)
        cw, marks, left = count(tid, sp)
        if left:
            raise SystemExit(f"{tid}: proposed-value words not found among the cipher words: {left}")
        rows.append((tid, state, len(cw), marks.count("read"), marks.count("hole"), marks.count("proposed"),
                     " ".join(f"{w}/{m[0]}" for w, m in zip(cw, marks))))
    rows.sort()
    with open(os.path.join(HERE, "strict_count.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("dli\tauthor_state\tcipher_words\tread\tholes_marked\tholes_proposed\twords (r read, h hole, p proposed value)\n")
        for r in rows:
            f.write("\t".join(map(str, r)) + "\n")
    tot = [sum(r[i] for r in rows) for i in (2, 3, 4, 5)]
    for r in rows:
        print(f"{r[0]:15s} {r[1]:18s} {r[3]:3d}/{r[2]:3d}  marked {r[4]:2d}  proposed {r[5]:2d}")
    print(f"all 25: {tot[1]}/{tot[0]} read ({tot[1]/tot[0]:.1%}); holes marked {tot[2]}, proposed {tot[3]}")
    rest = [r for r in rows if r[1] != "decoded, not read"]
    t2 = [sum(r[i] for r in rest) for i in (2, 3)]
    print(f"without the four 'decoded, not read': {t2[1]}/{t2[0]} ({t2[1]/t2[0]:.1%}) in {len(rest)} telegrams")

if __name__ == "__main__":
    main()
