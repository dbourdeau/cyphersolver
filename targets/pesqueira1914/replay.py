"""Mechanical replay for pesqueira1914 (catalogue #13045, 6-column transposition)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "ciphertext.txt",
    "reading": "reading.md",
}

PERM = (3, 0, 1, 2, 5, 4)

READINGS = {
    "OCT29_B1": "senor cole telegrafiome ofre[c]ie[nd]",
    "OCT29_B2": "o ayuda expresid[en]te ro[os]evel[t] [xxx]",
    "NOV03_B1": "conven[c]ional nombrar e[u]lalio guti",
    "NOV03_B2": "errez fue restar [e]ste y s[u] gent[e] [e]n causa [a]",
    "NOV03_B3": "sostener acuerdo conven[c]ion esto [x]",
    "NOV03_B4": "sospe[c]h[o]so de que gral luis gutierr",
    "NOV03_B5": "ez herma[n]o de e[u]lalio y j[e]fe armas [xx]",
    "NOV03_B6": "coro[n]el salinas mover seiscientos",
    "NOV03_B7A": "hombres a saltillo y a coro[n]el carranza",
    "NOV03_B7B": "coronel carranza ya movia trescientos",
    "NOV03_B8": "pidiendole sus o[r]denes pu[e]s no obed",
    "NOV03_B9": "ecer[a]n las de gral l[u]is gutierre[z] [xx]",
    "NOV03_B10": "sospechosa [m]encionada salvo [q]ue ud",
}


def mechanical():
    for ln in (HERE / "ciphertext.txt").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        bid, ct = ln.split("\t", 1)
        cols = ct.split()
        # For OCT29_B2, pad the two 4-letter telegraph-truncated groups at row 2/3 so 5x6 aligns
        if bid == "OCT29_B2":
            cols = [cols[0], cols[1] + "_", cols[2] + "_", cols[3], cols[4], cols[5]]
        mx = max(len(c) for c in cols)
        pairs = []
        for r in range(mx):
            for j in PERM:
                if r < len(cols[j]):
                    ch = cols[j][r]
                    if ch == "_":
                        pairs.append((f"g{j+1}r{r+1}", None))
                    else:
                        pairs.append((f"g{j+1}r{r+1}", ch.lower()))
        yield bid.strip(), [pairs]


def reading():
    return dict(READINGS)


if __name__ == "__main__":
    n = sum(len(pairs) for _, runs in mechanical() for pairs in runs)
    print(f"Replayed {n} transposed letter positions across {len(READINGS)} blocks.")
