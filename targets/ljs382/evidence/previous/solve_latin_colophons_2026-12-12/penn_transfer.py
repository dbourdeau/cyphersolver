from penn_replay import key, read_tsv

print("\nf57v comparisons using the frozen f57r lookup:")
for row in read_tsv("PENN57V_TEST.tsv"):
    decoded = "".join(key.get(g, g) for g in row["glyphs"].split())
    expected = row["expected"]
    assert len(decoded) == len(expected)
    paired_letters = [(a, b) for a, b in zip(decoded, expected)
                      if a not in "?/" and b != "/"]
    agreements = sum(a == b for a, b in paired_letters)
    print(f'{row["locator"]}: {decoded} vs {expected}; '
          f'{agreements}/{len(paired_letters)} assigned positions agree')
