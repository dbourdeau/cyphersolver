"""Score the Hautefort 1584 (cat#2841) independent decode with the repository's French model.

Reads raw_decode_by_folio_line.tsv (70 wrapped decode rows covering ff. 207r-209v)
and uses `lang.lm.load('fr-1530-despatches')` (no local fr_4gram.bin required).
"""
from pathlib import Path
import random
import sys

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from lang import lm  # noqa: E402


def load_decode_rows(path: Path) -> list[str]:
    rows: list[str] = []
    for line in path.read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip():
            continue
        parts = line.split("\t")
        if len(parts) >= 3:
            rows.append(parts[2])
    return rows


def main() -> None:
    model = lm.load("fr-1530-despatches", order=4, spaces=False)
    rows = load_decode_rows(HERE / "raw_decode_by_folio_line.tsv")
    letters = "".join(ch for row in rows for ch in row.lower() if "a" <= ch <= "z")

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

    print(f"Decode rows    : {len(rows)} (wrapped decode rows, ff. 207r-209v)")
    print(f"Decoded letters: {len(letters)}")
    print(f"fr-1530-despatches score (per letter): {real_score:.2f}")
    print(f"Best of 1,000 shuffled alphabets     : {best_null:.2f}")


if __name__ == "__main__":
    main()
