"""Replay the competing readings on f. 24r. Write review copies only to a new folder."""
import csv
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
KV = HERE.parent / "contributor_tydverk"
sys.path.insert(0, str(KV))
from verify_replay import load_key, decode_tokens


def lines(path, prefix):
    return {row.split()[0].rstrip(":")[-3:]: row.split()[1:]
            for row in path.read_text(encoding="utf8").splitlines() if row.startswith(prefix)}


def check():
    first = lines(HERE / "transcription.txt", "L")
    second = lines(KV / "transcription.txt", "f24_L")
    key, _ = load_key(KV / "key.tsv")
    with (KV / "f24_word_alignment.tsv").open(encoding="utf8") as fp:
        ledger = list(csv.DictReader(fp, delimiter="\t"))
    assert len(ledger) == 114
    assert [s for row in ledger for s in row["cipher_tokens"].split()] == [
        s for line in second.values() for s in line]
    for row in ledger:
        assert decode_tokens(key, row["cipher_tokens"]) == row["literal_decode"]
    assert [ledger[k-1]["cipher_tokens"] for k in (19, 92)] == ["Q9 HSH C3 DOT3"] * 2
    for i, a, b, n in [(2, 25, 23, 4), (6, 30, 29, 3), (10, 16, 15, 7)]:
        label = f"L{i:02}"
        left = first[label][a-1:a-1+(2 if i == 2 else n)]
        right = second[label][b-1:b-1+n]
        print(label, a, left, b, right, decode_tokens(key, " ".join(right)))
    assert first["L02"][24:27] == ["Dp", "th", "z"]
    assert second["L02"][22:27] == ["Q9", "HSH", "C3", "DOT3", "WAV2"]
    # Image-based proposal at item 19 only. Keep the later que l'on.
    second["L02"][23:26] = ["OVB"]
    assert second["L10"][17:21] == ["Q9", "HSH", "C3", "DOT3"]
    assert sum(map(len, second.values())) == 497
    print("Proposed item 19", decode_tokens(key, " ".join(second["L02"][22:24])))
    return second, key


def export(out, proposed, key):
    from PIL import Image
    out.mkdir()
    for name, convert in [("signs", lambda t: t), ("literal", lambda t: decode_tokens(key, t) or "[null]")]:
        with (out / (name + ".txt")).open("w", encoding="utf8") as f:
            for label, tokens in proposed.items():
                print(label, *(convert(t) for t in tokens), file=f)
    cipher = Image.open(out.parent / "mat.jpg")
    clear = Image.open(out.parent / "plain.jpg")
    assert cipher.size == (2100, 1400) and clear.size == (1714, 905)
    sheet = Image.new("L", (440, 720), 255)
    for i, (x, y, u, v) in enumerate([(975, 450, 460, 120), (1180, 700, 1205, 370),
                                       (825, 967, 1210, 625)]):
        sheet.paste(cipher.crop((x, y, x+440, y+100)), (0, 240*i))
        sheet.paste(clear.crop((u, v, u+440, v+135)), (0, 240*i+100))
    sheet.save(out / "pairs.png")


if __name__ == "__main__":
    proposed, key = check()
    if len(sys.argv) == 2:
        export(Path(sys.argv[1]), proposed, key)
