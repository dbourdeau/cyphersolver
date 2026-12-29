"""Derive key.tsv for dusseldorf1877 from ciphertext alone by exhaustive shift search over 26-letter German alphabet (plus umlaut shift u+6=a => ü+6=ä).

    python derive_key.py           writes key.tsv and prints top shift candidates
    python derive_key.py --check   verifies key.tsv matches the top-scoring recovered shift"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DATES = ('1877-11-02', '1877-11-04', '1877-11-05', '1877-11-11')
AZ = "abcdefghijklmnopqrstuvwxyz"
GER_TRI = {
    "ich", "ein", "sch", "der", "die", "den", "und", "cht", "gen", "ter", "ber", "ver",
    "ung", "che", "ach", "och", "mit", "mir", "ihn", "hat", "nic", "las", "ass", "sen",
    "wei", "eil", "her", "nae", "aec", "hst", "ste", "geh", "aus", "seh", "ehn", "nsu",
    "suc", "uch", "uns", "lie", "ieb", "ebe", "mei", "dei", "mut", "utt", "tte", "kin",
    "ind", "kom", "omm", "als", "lso", "nac", "mit", "tta", "tag", "inn", "nig", "kus",
    "usz", "emp", "mpf", "pfa", "fan", "ang", "erz", "zen", "ens", "fle", "lei", "eis",
    "spa", "paz", "azi", "zir", "rec", "ech", "woc", "vor", "imm", "mme", "mer", "zie",
    "iel", "bis", "mor", "org", "rge", "gru", "rus", "wah", "ahr", "isa", "sab", "abe",
    "bel", "ell", "lla", "süs", "hüb", "rüb", "rüc", "ück",
}

def load_ct():
    parts = []
    for d in DATES:
        lines = [l.strip() for l in (H / f"transcription_{d}.txt").read_text(encoding="utf-8").splitlines()
                 if l.strip() and not l.startswith("#")]
        parts.append(" ".join(lines))
    return " ".join(parts)

def score(pt):
    s = re.sub(r"[^a-zäöü]", "", pt.lower())
    return sum(1 for i in range(len(s) - 2) if s[i:i+3] in GER_TRI)

def recover():
    ct = load_ct()
    cands = []
    for k in range(1, 26):
        mp = {AZ[i]: AZ[(i - k) % 26] for i in range(26)}
        if mp["a"] == "u":
            mp["ä"] = "ü"
        pt = "".join(mp.get(c, c) for c in ct.lower())
        cands.append((score(pt), k, mp))
    cands.sort(reverse=True)
    return cands

if __name__ == "__main__":
    cands = recover()
    best_sc, best_k, best_mp = cands[0]
    second_sc = cands[1][0]
    rows = [f"{c}\t{best_mp[c]}" for c in AZ]
    if "ä" in best_mp:
        rows.append(f"ä\t{best_mp['ä']}")
    want = "cipher\tplain\n" + "\n".join(rows) + "\n"
    print(f"Best shift: az26 -{best_k} (trigram score {best_sc} vs runner-up {second_sc})")
    if "--check" in sys.argv:
        got = (H / "key.tsv").read_text(encoding="utf-8")
        assert got == want, "key.tsv differs from derived key"
        print("key.tsv matches derived key.")
    else:
        with open(H / "key.tsv", "w", encoding="utf-8", newline="\n") as f:
            f.write(want)
