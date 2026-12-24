"""Score the Matignon Cipher-1 (cat#2840) independent decode with the repository's French model.

Reads transcription_70lines.txt and key.tsv directly from this folder and uses
`lang.lm.load('fr-1530-despatches')` (no local fr_4gram.bin or external module required).
"""
from pathlib import Path
import random
import sys

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from lang import lm  # noqa: E402


def load_key(path: Path) -> dict[str, str]:
    key: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip():
            continue
        parts = line.split("\t")
        sign = parts[0]
        val = parts[1] if len(parts) > 1 else ""
        key[sign] = val
    return key


def decode_transcription(trans_path: Path, key: dict[str, str]) -> str:
    out: list[str] = []
    for line in trans_path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        _, seq = line.split("\t", 1)
        out.append("".join(key.get(tok, "") for tok in seq.split()))
    return "".join(out)


def main() -> None:
    model = lm.load("fr-1530-despatches", order=4, spaces=False)
    key = load_key(HERE / "key.tsv")
    decoded = decode_transcription(HERE / "transcription_70lines.txt", key)
    letters = "".join(ch for ch in decoded.lower() if "a" <= ch <= "z")

    real_score = model.score(letters) / max(1, len(letters))
    rng = random.Random(42)
    alpha = list("abcdefghijklmnopqrstuvwxyz")
    best_null = float("-inf")
    for _ in range(1000):
        perm = alpha[:]
        rng.shuffle(perm)
        table = str.maketrans("".join(alpha), "".join(perm))
        sc = model.score(letters.translate(table)) / max(1, len(letters))
        if sc > best_null:
            best_null = sc

    print(f"Decoded letters: {len(letters)}")
    print(f"fr-1530-despatches score (per letter): {real_score:.2f}")
    print(f"Best of 1,000 shuffled alphabets     : {best_null:.2f}")


if __name__ == "__main__":
    main()
