"""Check the Adda reading and Adorno warning against the March transcript."""
from enclosure import BASE, keyed, rows

march = keyed("R9593_signs.txt", "")
codes = {s.split()[0]: s.split()[1] for s in (BASE / "key_codes.tsv").read_text().splitlines()
         if "\t" in s and not s.startswith("#")}
letters = {"b": "b", "n": "a", "ꝗ": "r", "∞": "g", "&": "n", "∂": "e",
           "U": "v", "h": "e", "g": "y", "ǂ": "o", "ꝑ": "m", "oo": "d",
           "ꝫ": "a", "ai": "i", "q": "s"}

def read(tokens):
    result = []
    for token in tokens:
        base, _, plural = token.partition("+")
        val = letters[base] if base in letters else codes[base]
        result.append(val + plural)
    return "".join(result)


def occurrences(span):
    for ref, seq in march.items():
        for j in range(len(seq)-len(span)+1):
            if seq[j:j+len(span)] == span:
                yield ref, j+1


def main():
    text = (BASE / "R9593_reading.md").read_text()
    def v(line):
        return march[f"27v.{line}"]

    # Do not consult place names to supply letters after passado.
    river = v(12)[13:16]
    assert read(v(12)[11:13]) == "passado"
    assert read(river) == "ada"
    print("Ada signs elsewhere", list(occurrences(river)))
    print("following letters", read(v(12)[16:] + v(13)[:2]))
    assert "havian passado Ada" in text
    assert "Rivolta" not in text

    # Two separate labels in the transcription. Test the three segment readings.
    seq = v(5)
    assert seq[7:9] == ["ꝗ", "∂"]
    for ref, pos in occurrences(seq[7:9]):
        t = march[ref]
        print(ref, pos, *t[max(0, pos-4):pos+4])
    prefix = read(v(4)[-1:] + seq[:7])
    assert prefix == "noenbargan"
    print("endings", [prefix + pair for pair in ("re", "te", "le")])
    assert read(seq[9:12]) == "todasestaspalabla?s"
    for j, k in [(12, 16), (16, 17), (17, 19), (19, 20), (20, 21)]:
        print(j+1, k, read(seq[j:k]))
    assert read(seq[12:]) == "devendeyrsobresi"
    assert "no [?enbargante] todas estas [?palabras] deven de yr sobre si" in text
    for ref, pos in occurrences(["mug+s"]):
        print("March mug+s", ref, pos, *march[ref][pos-3:pos+2])
    assert v(11)[2:4] == ["pac+s", "mug+s"]
    assert rows(9647)["257r.26"][-2:] == ["mug", "meb"]


if __name__ == "__main__":
    main()
