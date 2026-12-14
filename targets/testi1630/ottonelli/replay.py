"""Check every cipher group, literal output and supplied word alignment."""
import csv
from pathlib import Path
import sys
from collections import Counter

HERE = Path(__file__).resolve().parent


def table(file):
    with (HERE/file).open(encoding="utf8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def lines(file):
    data = [s.split() for s in (HERE/file).read_text().splitlines()]
    return {r: t for r, *t in data}


def main():
    key = {r["sign"]: r["value"] for r in table("key.tsv")}
    plain = lines("words.txt")
    digits = {(r["date"][:4], int(r["row"])): r["digits"] for r in table("digits.tsv")}
    for year, prefix, n in (("1642","A",8), ("1647","B",3)):
        source = lines("transcription-"+year+".txt")
        assert list(source) == [prefix+str(i) for i in range(1,n+1)]
        literal = []
        groups = Counter()
        words = Counter()
        symbols = Counter()
        carry = None
        for i, (row, tokens) in enumerate(source.items(), 1):
            signs = [s.lstrip("?") for s in tokens]
            assert "".join(signs).replace("u","0") == digits[year,i]
            symbols.update(signs)
            raw = [key.get(s, "["+s+"]") for s in signs]
            literal.append(row+" "+"".join(raw))
            offset = 0
            for word in plain[row]:
                if word.startswith("-"):
                    assert carry
                    status = carry
                else:
                    assert not carry
                    status = "open" if word.startswith("[") else "trial" if word.startswith("?") else "read"
                    words[status] += 1
                carry = status if word.endswith("-") else None
                expected = word.strip("?-").lower()
                size = 1 if status == "open" else len(expected)
                got = "".join(raw[offset:offset+size])
                if status == "read":
                    assert all(not t.startswith("?") for t in tokens[offset:offset+size])
                if status != "trial":
                    assert got == expected, (row, word, got)
                elif got != expected:
                    print(row, offset+1, got, "->", expected)
                groups[status] += size
                offset += size
            assert offset == len(signs), row
        assert not carry
        out = HERE/("decryption-"+year+".txt")
        result = "\n".join(literal)+"\n"
        if "--write" in sys.argv:
            out.write_text(result)
        assert out.read_text() == result
        print(year, "tokens", sum(groups.values()), len(symbols), "distinct", groups, "words", words)
        print("oval classes", {s:symbols[s] for s in ("20","2u")})


if __name__ == "__main__":
    main()
