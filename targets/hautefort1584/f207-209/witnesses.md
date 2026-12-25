# Testing another 1584 key against both hands

The alphabet at the foot of [BnF Français 3995, f. 5r](https://gallica.bnf.fr/ark:/12148/btv1b525085665/f16.item) belongs to the October 1584 system listed as [no. 2 in Tomokiyo’s catalogue](https://cryptiana.web.fc2.com/code/nevers.htm). It mixes figures with other signs. Three figures suffice to test a direct match. Read down from the clear letters L, M and O on the sheet.

| Figure | Français 3995 | [First hand](../key_hand1.json) | [Second hand](../key_hand2.json) | Occurrences in 2839 | Occurrences in 2841 |
|---|---|---|---|---:|---:|
| 3 | l | p | p | 67 | 69 |
| 4 | m | a | a | 193 | 163 |
| 8 | o | e | e | 317 | 372 |

On [158r.15](../f158r/lines.tsv), `3 4 O W Q` gives *parle* in *le roi ne parle clair*. On [207v.2](../f207v/lines.tsv), `3 4 + L H Q` gives *pagnie* in *compagnie*. Reading the first two figures from the October sheet would start both sequences with *lm*. The 8 in `W 8` at the start of 158r.15 would give *lo* instead of *le* if only that figure changed. These are tests of individual assignments. The sheet cannot supply the ordinary key for either hand. Its list of nulls gives no warrant for discarding the interruptions in 2841.

## Other letters checked

The [BnF inventory of Français 15540–15584](https://archivesetmanuscrits.bnf.fr/ark:/12148/cc459423) indexes the writer under Bellièvre-Hautefort. The following samples cover entries for him and adjacent pages. The numbers in the right column are Gallica views, which differ from the folio numbers. I screened these spreads for blocks of the distinctive separated signs. I found no additional match. Short insertions in running script could escape this check.

| Volume | Views screened |
|---|---|
| Français 15563 | [170–179](https://gallica.bnf.fr/ark:/12148/btv1b90640288/f170.item) |
| Français 15564 | [120–131](https://gallica.bnf.fr/ark:/12148/btv1b9064027v/f120.item) |
| Français 15565 | [60–69](https://gallica.bnf.fr/ark:/12148/btv1b9064026f/f60.item) |
| Français 15566 | [54–71](https://gallica.bnf.fr/ark:/12148/btv1b9063929g/f54.item) and [93–98](https://gallica.bnf.fr/ark:/12148/btv1b9063929g/f93.item) |
| Français 15567 | [13–15](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f13.item) |
| Français 15568 | [24–26](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f24.item) and [60–62](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f60.item) |

One lead is especially easy to confuse with the 1584 correspondence. The inventory places a cipher letter at [Français 15566, f. 50r, right](https://gallica.bnf.fr/ark:/12148/btv1b9063929g/f61.item), close to Hautefort’s drafts. Its first lines repeatedly use an equals sign and a rounded arch. [Tomokiyo, under Français 15566](https://cryptiana.web.fc2.com/code/henryiii.htm), reports a preliminary solution by George Lasry and lists the Hautefort material separately. Proximity alone cannot supply a reading for the [two z shapes before *portées*](../f207r/escus.md).

## Repeating the sign count

Run this from `targets/hautefort1584`. Count whole tokens so that 13 and 40 never contribute a 3 or a 4. The pair search includes line breaks within each folio file. It tests transcription labels only.

```python
from collections import Counter
from pathlib import Path

for pattern in ("f1*/lines.tsv", "f20??/lines.tsv"):
    counts = Counter()
    for page in sorted(Path(".").glob(pattern)):
        previous = ""
        for row in page.read_text(encoding="utf8").splitlines()[1:]:
            line, signs, *_ = row.split("\t")
            for sign in signs.split():
                counts[sign] += 1
                if sign in {"22", "zz", "2z", "z2"} or (
                    previous in {"2", "z"} and sign in {"2", "z"}
                ):
                    print(page.parent.name, line, previous, sign)
                previous = sign
    print(pattern, [counts[s] for s in "348"])
```

The only hit is 207r.05, `z z`. A second use in a dated dispatch with a contemporary gloss could settle the tense. An independent account of [Alexandre’s mission](../f209v/README.md#who-was-alexandre) could identify the principal, but would still leave the exact words hidden by the tied X in doubt.
