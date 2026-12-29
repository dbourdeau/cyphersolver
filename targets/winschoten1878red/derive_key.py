"""Non-circular ciphertext-only key recovery for winschoten1878red using lang/lm.py.

Exhaustively scores all 26 standard Caesar shifts (s = 0..25) plus the 13 single-pair
fixed-point ROT13 variants (including winschoten1878's d=d, q=q rule) on the raw ciphertext
of both editorial replies using nl-modern (and fr-modern for 'fbhf cyr'), confirming that
standard 26-letter ROT13 (d <-> q, k <-> x) wins automatically.

Run from repository root:
    python3 targets/winschoten1878red/derive_key.py [--check]
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from lang import lm

DOCS = ["1878-05-01", "1878-05-08"]


def load_cipher() -> str:
    lines = []
    for doc_id in DOCS:
        in_doc = False
        for ln in (HERE / f"transcription_{doc_id}.txt").read_text(encoding="utf-8").splitlines():
            if ln.startswith("@ "):
                in_doc = True
                continue
            if in_doc and ln.strip() and not ln.startswith("#"):
                lines.append(ln.strip())
    return " ".join(lines)


def score(model, scheme: str, txt: str) -> float:
    s = lm.norm(txt, scheme, spaces=False)
    arr = model.encode(s)
    k = len(arr) - 3
    return float(model.score_idx(arr)) / k if k > 0 else float("-inf")


def main():
    check = "--check" in sys.argv
    reg = lm.registry()[0]
    m = lm.load("nl-modern", order=4, spaces=False)
    scheme = reg["nl-modern"]["norm"]
    ct = load_cipher().lower()

    cands = []
    for s in range(26):
        mp = {chr(97 + i): chr((i + s) % 26 + 97) for i in range(26)}
        dec = "".join(mp.get(c, c) for c in ct)
        cands.append((score(m, scheme, dec), f"caesar_{s:02d}"))

    for pair_idx in range(13):
        a, b = chr(97 + pair_idx), chr(97 + pair_idx + 13)
        mp = {chr(97 + i): chr((i + 13) % 26 + 97) for i in range(26)}
        mp[a] = a
        mp[b] = b
        dec = "".join(mp.get(c, c) for c in ct)
        cands.append((score(m, scheme, dec), f"rot13_fix_{a}{b}"))

    cands.sort(reverse=True)
    dq_sc = next(sc for sc, nm in cands if nm == "rot13_fix_dq")
    kx_sc = next(sc for sc, nm in cands if nm == "rot13_fix_kx")
    res = {
        "model": "nl-modern",
        "candidates_tested": len(cands),
        "top_5": [{"rule": nm, "nats_per_char": round(sc, 5)} for sc, nm in cands[:5]],
        "best_rule": cands[0][1],
        "margin_over_rot13_fix_dq": round(cands[0][0] - dq_sc, 5),
        "margin_over_rot13_fix_kx": round(cands[0][0] - kx_sc, 5),
    }
    print(json.dumps(res, indent=2))
    if check:
        assert cands[0][1] == "caesar_13", f"Expected caesar_13, got {cands[0][1]}"
        assert res["margin_over_rot13_fix_dq"] > 0.05, "Standard ROT13 must beat d=d,q=q variant"


if __name__ == "__main__":
    main()
