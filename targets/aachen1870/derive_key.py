"""Derive key.tsv for aachen1870 from ciphertext alone by exhaustive shift search over 25- and 26-letter German alphabets.

    python derive_key.py           writes key.tsv and prints top shift candidates
    python derive_key.py --check   verifies key.tsv matches the top-scoring recovered shift"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
AL25 = "abcdefghiklmnopqrstuvwxyz"
AL26 = "abcdefghijklmnopqrstuvwxyz"
GER_TRI = {
    "ich", "ein", "sch", "der", "die", "den", "und", "cht", "gen", "ter", "ber", "ver",
    "ung", "che", "ach", "och", "mit", "mir", "ihn", "hat", "bot", "ote", "ten", "spr",
    "pre", "rec", "ech", "kom", "omm", "men", "nge", "gek", "wol", "oll", "lte", "nic",
    "las", "ass", "sen", "wei", "eil", "pat", "ate", "dah", "ahe", "her", "nae", "aec",
    "hst", "ste", "tag", "age", "geh", "eho", "oer", "rig", "aus", "que", "uet", "fas",
}

def load_ct():
    lines = [l.strip() for l in (H / "transcription_1870-10-21.txt").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return "\n".join(lines).replace("-\n", "").replace("\n", " ")

def score(pt):
    s = re.sub(r"[^a-z]", "", pt.lower())
    return sum(1 for i in range(len(s) - 2) if s[i:i+3] in GER_TRI)

def recover():
    ct = load_ct()
    cands = []
    for name, al in (("de25_noj", AL25), ("az26", AL26)):
        n = len(al)
        for k in range(1, n):
            mp = {al[i]: al[(i + k) % n] for i in range(n)}
            pt = "".join(mp.get(c, c) for c in ct.lower())
            cands.append((score(pt), name, k, mp, pt))
    cands.sort(reverse=True)
    return cands

if __name__ == "__main__":
    cands = recover()
    best_sc, best_name, best_k, best_mp, best_pt = cands[0]
    second_sc = cands[1][0]
    want = "cipher\tplain\n" + "".join(f"{c}\t{best_mp[c]}\n" for c in (AL25 if best_name == "de25_noj" else AL26))
    print(f"Best shift: {best_name} +{best_k} (trigram score {best_sc} vs runner-up {second_sc})")
    print("Decoded:", best_pt)
    if "--check" in sys.argv:
        got = (H / "key.tsv").read_text(encoding="utf-8")
        assert got == want, "key.tsv differs from derived key"
        print("key.tsv matches derived key.")
    else:
        with open(H / "key.tsv", "w", encoding="utf-8", newline="\n") as f:
            f.write(want)
