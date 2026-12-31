"""Non-circular ciphertext-only key recovery for rotterdam1891 using lang/lm.py.

Exhaustively scores candidate alphabetical numeric encodings on the repository's general
nl-modern order-4 character language model (no spaces):
  - all 26 circular shifts of standard 26-letter alphabetical order (A=1..Z=26, A=2..Z=1, ...)
  - all 26 circular shifts of reversed 26-letter alphabetical order (Z=1..A=26, ...)
  - all 26 circular shifts of 25-letter I=J (omitting j) and no-Q alphabets (mapping remaining value to j/q)

Run from repository root:
    python3 targets/rotterdam1891/derive_key.py [--check]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from lang import lm


def load_nums() -> list:
    nums = []
    in_doc = False
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if ln.startswith("@ "):
            in_doc = True
            continue
        if in_doc and ln.strip() and not ln.startswith("#"):
            cleaned = re.sub(r"\{[^}]*\}", "", ln)
            nums.extend(int(x) for x in re.findall(r"\d+", cleaned))
    return nums


def score(model, scheme: str, txt: str) -> float:
    normed = lm.norm(txt, scheme, spaces=False)
    arr = model.encode(normed)
    k = len(arr) - 3
    return float(model.score_idx(arr)) / k if k > 0 else float("-inf")


def main():
    check = "--check" in sys.argv
    reg = lm.registry()[0]
    m = lm.load("nl-modern", order=4, spaces=False)
    scheme = reg["nl-modern"]["norm"]
    nums = load_nums()

    alpha = "abcdefghijklmnopqrstuvwxyz"
    alpha_rev = alpha[::-1]
    alpha_ij = "abcdefghiklmnopqrstuvwxyzj"
    alpha_noq = "abcdefghijklmnoprstuvwxyzq"

    cands = []
    for label, al in [("fwd26", alpha), ("rev26", alpha_rev), ("ij25", alpha_ij), ("noq25", alpha_noq)]:
        for s in range(26):
            mp = {i + 1: al[(i + s) % 26] for i in range(26)}
            txt = "".join(mp[n] for n in nums)
            cands.append((score(m, scheme, txt), f"{label}_shift_{s:02d}"))

    cands.sort(reverse=True)
    res = {
        "model": "nl-modern",
        "tokens": len(nums),
        "candidates_tested": len(cands),
        "top_5": [{"rule": nm, "nats_per_char": round(sc, 5)} for sc, nm in cands[:5]],
        "best_rule": cands[0][1],
        "margin_over_runner_up": round(cands[0][0] - cands[1][0], 5),
    }
    print(json.dumps(res, indent=2))
    if check:
        assert cands[0][1] == "fwd26_shift_00", f"Expected fwd26_shift_00 (A=1..Z=26), got {cands[0][1]}"
        assert res["margin_over_runner_up"] > 0.5, "Expected decisive margin over runner-up"


if __name__ == "__main__":
    main()
