"""Write validation.tsv: one cipher sign per line with the value key.tsv gives it (both cards)."""
from pathlib import Path
import replay

HERE = Path(__file__).resolve().parent
rows = ["# model: de-modern", "# source: key.tsv applied to alzey-cipher.txt and rose-cipher.txt (replay.mechanical)"]
for _label, words in replay.mechanical():
    for word in words:
        rows.extend(f"{sign}\t{value or '?'}" for sign, value in word)
(HERE / "validation.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
