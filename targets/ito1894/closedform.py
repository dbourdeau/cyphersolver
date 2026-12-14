"""Closed form of the key and the decipherments of 4641 and 4652.

The 45 kana of the iroha order (the classical 47 without ヰ, オ and ヱ, with ン added at the end) form a ring I. The key is
f(I[i]) = I[(22 - i) mod 45]: a Beaufort-type involution with the fixed point ヲ (index 11) and イ <-> ム.
Run `python3 closedform.py` here. It checks the formula against key.tsv (45 of 45 cells), decodes the cipher
span of 4641 and the whole of 4652 with it, and checks 4650 (plain katakana) against its transcription.
"""
import csv
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
RING = "イロハニホヘトチリヌルヲワカヨタレソツネナラムウノクヤマケフコエテアサキユメミシヒモセスン"
FORM = {RING[i]: RING[(22 - i) % 45] for i in range(45)}


def rows(path):
    with (HERE / path).open(encoding="utf-8") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def decode(text):
    # a standalone voice mark follows its kana; 子 is a cursive ネ
    text = text.replace("゛", "\u3099").replace("゜", "\u309a").replace("子", "ネ")
    text = unicodedata.normalize("NFD", text)
    out = "".join(FORM.get(ch, ch) if not unicodedata.combining(ch) else ch for ch in text)
    return unicodedata.normalize("NFC", out)


def check():
    key = {r["cipher"]: r["plain"] for r in rows("key.tsv")}
    assert len(RING) == len(set(RING)) == 45
    same = sum(FORM[k] == v for k, v in key.items())
    assert same == 45 and set(FORM) == set(key)
    assert [k for k in FORM if FORM[k] == k] == ["ヲ"] and FORM["イ"] == "ム"
    print(f"closed form: {same}/45 cells of key.tsv; fixed point ヲ (index {RING.index('ヲ')})")
    for doc in ("4641", "4652"):
        cipher, edition = rows(f"{doc}/transcription.tsv"), rows(f"{doc}/decryption.tsv")
        for a, b in zip(cipher, edition, strict=True):
            assert a["text"] == b["text"]
            literal = decode(a["text"]) if a["segment"] == "cipher" else a["text"]
            assert literal == b["literal_kana"], (doc, a["segment"])
        body = "".join(r["text"] for r in cipher if r["segment"] == "cipher")
        units = [c for c in unicodedata.normalize("NFD", body.replace("゛", "\u3099").replace("゜", "\u309a"))
                 if not unicodedata.combining(c)]
        print(f"{doc}: {sum(c in FORM or c == '子' for c in units)} cipher kana decoded, every segment replays")
    plain = {r["column"]: r["signs"] for r in rows("4650/transcription.tsv")}
    order = ["1r.01", "1r.02", "1r.03", "1r.04", "1r.05i", "1r.05"] + [f"1r.{i:02d}" for i in range(6, 11)] \
        + [f"2r.{i:02d}" for i in range(1, 11)]
    signs = "".join(plain[k] for k in order)
    active = [v for k, v in plain.items() if k not in ("1r.S", "1r.04d")]
    print(f"4650: {sum(len(v.replace('?', '')) for v in active)} active signs in {len(active)} written lines "
          "(20 columns and one insertion), plain katakana")
    assert "ウナニカ" == plain["1r.S"] and "バチシン" in signs and "サイキヨウマル" in signs


if __name__ == "__main__":
    check()
