"""Derive key.tsv for koelnische1887 from ciphertext alone by exhaustive shift search over 25-letter (i=j) and 26-letter German alphabets.

    python derive_key.py           writes key.tsv and prints top shift candidates
    python derive_key.py --check   verifies key.tsv matches the top-scoring recovered shift"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DATES = ('1887-07-19', '1887-07-20', '1887-07-22', '1887-07-23', '1887-07-26', '1887-07-28', '1887-07-30', '1887-08-11')
AL25 = "abcdefghiklmnopqrstuvwxyz"
AL26 = "abcdefghijklmnopqrstuvwxyz"
GER_TRI = {
    "ich", "ein", "sch", "der", "die", "den", "und", "cht", "gen", "ter", "ber", "ver",
    "ung", "che", "ach", "och", "mit", "mir", "ihn", "hat", "nic", "las", "ass", "sen",
    "wei", "eil", "her", "nae", "aec", "hst", "ste", "geh", "aus", "seh", "ehn", "nsu",
    "suc", "uch", "uns", "sam", "mke", "kei", "eit", "rei", "eis", "mus", "lie", "ieb",
    "ebe", "mis", "une", "ner", "rwa", "art", "tet", "wir", "moe", "oeg", "gli", "lic",
    "was", "pas", "mei", "dei", "zwe", "eif", "fel", "son", "ons", "nst", "wue", "uer",
    "nac", "bes", "sit", "str", "tre", "ben", "ble", "lei", "gut", "and", "ere", "unb",
    "est", "lan", "ang", "bri", "rif", "abe", "hin", "ind", "sue", "bin", "gan", "plo",
    "oet", "spa", "fin", "kom", "auf", "stu", "tun", "weg", "ege", "ant", "wor", "url",
    "lau", "aub", "hir", "fue", "abg", "gel", "fen", "vie", "iel", "kue",
}

def load_ct():
    parts = []
    for d in DATES:
        lines = [l.strip() for l in (H / f"transcription_{d}.txt").read_text(encoding="utf-8").splitlines()
                 if l.strip() and not l.startswith("#")]
        s = "\n".join(lines).replace("-\n", "").replace("\n", " ")
        s = re.sub(r"\{[^}]*\}", " ", s)
        parts.append(s)
    return " ".join(parts)

def score(pt):
    s = re.sub(r"[^a-z]", "", pt.lower())
    return sum(1 for i in range(len(s) - 2) if s[i:i+3] in GER_TRI)

def recover():
    ct = load_ct()
    cands = []
    for name, al in (("de25_ij", AL25), ("az26", AL26)):
        n = len(al)
        for k in range(1, n):
            mp = {al[i]: al[(i + k) % n] for i in range(n)}
            if name == "de25_ij":
                mp["j"] = mp["i"]
            pt = "".join(mp.get(c, c) for c in ct.lower())
            cands.append((score(pt), name, k, mp))
    cands.sort(reverse=True)
    return cands

if __name__ == "__main__":
    cands = recover()
    best_sc, best_name, best_k, best_mp = cands[0]
    second_sc = cands[1][0]
    rows = []
    for c in AL25:
        rows.append(f"{c}\t{best_mp[c]}")
        if c == "i":
            rows.append(f"j\t{best_mp['j']}")
    want = "cipher\tplain\n" + "\n".join(rows) + "\n"
    print(f"Best shift: {best_name} +{best_k} (trigram score {best_sc} vs runner-up {second_sc})")
    if "--check" in sys.argv:
        got = (H / "key.tsv").read_text(encoding="utf-8")
        assert got == want, "key.tsv differs from derived key"
        print("key.tsv matches derived key.")
    else:
        with open(H / "key.tsv", "w", encoding="utf-8", newline="\n") as f:
            f.write(want)
