"""Non-circular recovery of the berlinertageblatt1885 Caesar shift and 25-letter German alphabet (i=j) using the repository's general de-modern order-4 (spaces=True) character language model (lang/lm.py).

Sweeps all 25 shifts of the 25-letter German alphabet (i=j) and all 26 shifts of the 26-letter alphabet (51 candidates total).
de25 +1 ranks #1 cleanly above az26 +1 (+0.95 nats/char) and every other shift (+2.24 nats/char).

    python derive_key.py           prints top candidates and writes key.json
    python derive_key.py --check   verifies non-circular recovery and checks key.json"""
import json
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent


def find_repo_root():
    for p in [H, *H.parents]:
        if (p / "lang" / "lm.py").exists():
            return p
    raise RuntimeError("Could not locate repo root containing lang/lm.py")


ROOT = find_repo_root()
sys.path.insert(0, str(ROOT))
from lang import lm  # noqa: E402

A25 = "abcdefghiklmnopqrstuvwxyz"
A26 = "abcdefghijklmnopqrstuvwxyz"


def load_cipher_text():
    lines = [l.strip() for l in (H / "transcription_1885-09-13.txt").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return re.sub(r"\{[^}]*\}", " ", " ".join(lines))


def decode_caesar(text, alpha, shift):
    out = []
    for ch in text:
        low = ch.lower()
        if low == "j" and len(alpha) == 25:
            low = "i"
        if low in alpha:
            p = alpha[(alpha.index(low) - shift) % len(alpha)]
            out.append(p.upper() if ch.isupper() else p)
        else:
            out.append(ch)
    return "".join(out)


def main():
    spec = lm.registry()[0]["de-modern"]
    scheme = spec["norm"]
    m4 = lm.load("de-modern", order=4, spaces=True)
    ct = load_cipher_text()

    cands = []
    for name, alpha in [("de25", A25), ("az26", A26)]:
        for s in range(len(alpha)):
            pt = decode_caesar(ct, alpha, s)
            arr = m4.encode(lm.norm(pt, scheme, spaces=True))
            sc = float(m4.score_idx(arr)) / (len(arr) - 3)
            cands.append((sc, name, s, pt))
    cands.sort(reverse=True)
    print("Top 5 candidates (de-modern order-4 spaces=True):")
    for sc, name, s, pt in cands[:5]:
        print(f"  {name} +{s:2d}: {sc:.4f} | {' '.join(pt.split())}")
    assert cands[0][1] == "de25" and cands[0][2] == 1, f"Unexpected top candidate: {cands[0]}"
    assert cands[0][0] > cands[1][0] + 0.5, "Insufficient margin over az26 +1"

    want = {
        "system": "25-letter German Caesar cipher (i=j merged), shift +1 (decode -1)",
        "alphabet": A25,
        "shift": 1,
        "cipher_to_plain": {A25[(i + 1) % 25]: A25[i] for i in range(25)},
    }
    if "--check" in sys.argv:
        got = json.loads((H / "key.json").read_text(encoding="utf-8"))
        assert got == want, "key.json differs"
        print("key.json matches non-circular de25 +1 recovery.")
    else:
        (H / "key.json").write_text(json.dumps(want, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
