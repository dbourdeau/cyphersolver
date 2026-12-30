"""Non-circular ciphertext-only key recovery for winschoten1878 using lang/lm.py.

Exhaustively scores:
  - all 26 standard Caesar shifts (s = 0..25), both with raw letters and with Dutch digraph ij -> y
  - all 13 single-pair fixed-point involutions of ROT13 (leaving one opposite pair fixed, e.g. d=d & q=q, k=k & x=x),
    both with raw letters and with ij -> y (= l under ROT13)

Run from repository root:
    python3 targets/winschoten1878/derive_key.py [--check]
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from lang import lm


def load_cipher() -> str:
    lines = []
    in_doc = False
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if ln.startswith("@ "):
            in_doc = True
            continue
        if in_doc and ln.strip() and not ln.startswith("#"):
            lines.append(ln.strip())
    return " ".join(lines)


def apply_map(text: str, mp: dict, fold_ij: bool) -> str:
    s = text.lower()
    if fold_ij:
        s = s.replace("ij", "y")
    return "".join(mp.get(c, c) for c in s)


def score(model, scheme: str, txt: str) -> float:
    normed = lm.norm(txt, scheme, spaces=False)
    arr = model.encode(normed)
    k = len(arr) - 3
    return float(model.score_idx(arr)) / k if k > 0 else float("-inf")


def main():
    check = "--check" in sys.argv
    reg = lm.registry()[0]
    m = lm.load("fr-modern", order=4, spaces=False)
    scheme = reg["fr-modern"]["norm"]
    ct = load_cipher()

    cands = []
    for s in range(26):
        mp = {chr(97 + i): chr((i + s) % 26 + 97) for i in range(26)}
        for fold_ij in (False, True):
            sc = score(m, scheme, apply_map(ct, mp, fold_ij))
            cands.append((sc, f"caesar_{s:02d}" + ("_ij=y" if fold_ij else "")))

    # Single-pair fixed involutions of ROT13 (leaving pair (i, i+13) fixed)
    for pair_idx in range(13):
        a, b = chr(97 + pair_idx), chr(97 + pair_idx + 13)
        mp = {chr(97 + i): chr((i + 13) % 26 + 97) for i in range(26)}
        mp[a] = a
        mp[b] = b
        for fold_ij in (False, True):
            sc = score(m, scheme, apply_map(ct, mp, fold_ij))
            cands.append((sc, f"rot13_fix_{a}{b}" + ("_ij=y" if fold_ij else "")))

    cands.sort(reverse=True)
    res = {
        "model": "fr-modern",
        "candidates_tested": len(cands),
        "top_5": [{"rule": name, "nats_per_char": round(sc, 5)} for sc, name in cands[:5]],
        "best_rule": cands[0][1],
        "margin_over_pure_rot13_ij": round(
            cands[0][0] - next(sc for sc, nm in cands if nm == "caesar_13_ij=y"), 5
        ),
    }
    print(json.dumps(res, indent=2))
    if check:
        assert cands[0][1] == "rot13_fix_dq_ij=y", f"Expected rot13_fix_dq_ij=y, got {cands[0][1]}"
        assert res["margin_over_pure_rot13_ij"] > 0.25, "Expected strong margin over pure ROT13"


if __name__ == "__main__":
    main()
