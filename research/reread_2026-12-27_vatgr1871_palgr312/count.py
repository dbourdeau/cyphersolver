"""Vat. gr. 1871, ff. 166v-167r: sign places, two copies, shares. Run: python3 -I -B count.py [--tsv]

Each line of ROWS is one stretch of the margin: crop, then WORD=signs. A sign is letter + state:
  letter+  SURE    both copies give the same shape without doubt, and the key gives this letter
  letter~  AGREES  one copy gives it, the other marks doubt or gives a second name
  ?-       OPEN    nothing certain, or only sense would fill it
The states follow CRITERION.md; the shapes of the second copy are in second_copy.md.
Points, the cross signs, accents and strokes above the row are not sign places.
"""
import sys

ROWS = [
    ("166v head", "δεξε=δ~ε+ξ~ε+ ο=ο+ φι=φ~ι+ μοικρον=μ+ο~ι+κ+ρ+ο+ν+ (φι)λε=λ+ε~"),
    ("167r head", "εκ=ε~κ~ ποθου=π+ο+θ+ο+υ+ δορον=δ+ω+ρ+ο+ν+ οσπερ=ο~σ+π+ε+ρ+"),
    ("167r right margin", "ο=ο~ χριστο[ς]=χ+ρ+ι+σ+τ~ο+?-?-?- λελευτα=λ+ε+λ+ε~υ+τ+α+ το[ις]=τ+ο+?-?- [χηρ]ας=?-?-?-α~σ+"),
    ("167r foot", "δοιω=δ~ο~ι~ω+ μνστιτι=μ+ν+σ+τ+ι~τ+ι+ κε=κ+ε+ του=τ+ο+υ+ δουλ[ου]=δ+ο+υ+?-?-?-"),
    ("166v foot", "[σο]υ=?-?-?-υ~ ο=ο+ δινα=δ+ι+ν+α+ φεσιν=?-ε+σ+ι+ν+ χορισ..=χ+ο+ρ+ι+σ~?-?- (above)=?-?-"),
    ("166v left margin", "(start)=?-?-?- πλημελ[η]μα=π+λ+η+μ~ε+λ+?-μ~α+ ακουσιον=α+κ+ο+υ+σ+ι+ω+ν+ τε=τ+ε+ κε=κ+ε~ "
                         "(.)ον=?-ο~?- αμιν=α~μ~ι~ν~ ακο..=α+κ+ο~?-?-"),
]


def signs():
    for place, row in ROWS:
        for w, item in enumerate(row.split(), 1):
            word, s = item.split("=")
            assert len(s) % 2 == 0, item
            for i in range(0, len(s), 2):
                yield place, w, word, s[i], s[i + 1]


def main():
    allsigns = list(signs())
    if "--tsv" in sys.argv:
        print("place\tword_no\tword\tletter\tstate")
        for x in allsigns: print("\t".join(map(str, x)))
        return
    n = len(allsigns)
    c = {k: sum(x[4] == k for x in allsigns) for k in "+~-"}
    words = {}
    for p, w, word, _, st in allsigns: words.setdefault((p, w, word), []).append(st)
    sure = [k for k, v in words.items() if set(v) == {"+"}]
    print("sign places %d: sure %d (%.1f %%), agrees %d (%.1f %%), open %d (%.1f %%)" % (
        n, c["+"], 100 * c["+"] / n, c["~"], 100 * c["~"] / n, c["-"], 100 * c["-"] / n))
    print("words %d: sure %d (%.1f %%): %s" % (len(words), len(sure), 100 * len(sure) / len(words), " ".join(k[2] for k in sure)))


main()
