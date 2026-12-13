# Cinquante mil escus en deniers

[View 215, right](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f215.item)
· [Detail of lines 5–7](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f215/7580,2490,990,790/max/0/default.jpg)
· [Sign rows](lines.tsv)

The earlier [Beck transcription](../beck/transcription.tsv) gives *escut*.
The [previous edition](earlier-review.json) marked *escus* conjectural
because the dark knot at 6.27 could be S or K. The two shapes share a
loop at the top left. K has another loop or sweep on the right, extending
below the foot. Compare the adjacent S and K in *Ast* at 10.9–10.
The disputed sign ends level with its left foot. Read S. With the existing
key the end of line 6 from sign 11 and the first two signs of line 7
now give *cinquantemilescusendeniers*. The literal output gains one s.

## Check the lower stroke

From this directory run `python escus.py` to check the inventory and text.
With Pillow and curl, `python escus.py /tmp/hautefort-cash` also downloads
the BnF image at 50% and produces escus.png. The first tile is 6.27.
The rest show every other S and K through line 14, grouped by label.
The labels give line, sign and range of vertical differences in pixels.

The centres were marked by hand. Within the lower 31 rows from each
centre, measure the deepest ink at horizontal offsets 0 through 25, minus
the deepest ink at offsets −19 through −8. Positive means lower on the
right. Repeat with the centre moved up to two pixels horizontally either
way and grey cutoffs 160, 170, 180, 190 and 200 on a 0–255 scale.
These are sensitivity checks on one scan.

| Sample | S range | K range |
| --- | --- | --- |
| Lines 1–8, excluding 6.27 | −3 to +1 (8 signs) | +2 to +16 (5 signs) |
| Lines 9–14 | −4 to 0 (5 signs) | +4 to +17 (4 signs) |
| Disputed 6.27 | −1 to 0 | |

This is an exploratory test. Whole-tile similarity gave conflicting
matches. We chose the two strips using the opening eight lines, then
tested the same measurements on lines 9–14. The marks at 6.27 are
unusually heavy. The lower edge survives and the plural fits the amount.

## Limits on the preceding line

The small diamond in *baiues* at 5.10 lacks the tall stroke visible at
3.30 in *Ségur* and 4.17 in *Calignon*. The [Bremen receipt](../f209r/README.md#calignon-and-the-german-journey)
supports the transport of jewels. Reading *bagues* still requires an
emendation. The two z shapes at 5.26–27 could represent 22, but no
second occurrence establishes a verb or tense. See the [code comparison](../f161r/README.md#two-unresolved-groups).
The amount is what Hautefort reported. The receipt does not verify it.

## What Ségur said he carried

In [La Huguerye, *Mémoires*, ed. de Ruble, II, p. 334](https://archive.org/download/mmoiresindit02lahuuoft/page/334.jpg),
the writer says Ségur advertised chests full of *pierreries et
d’argent* while soliciting the German princes. La Huguerye mocks
the stones as *pierrailles*. He gives no sum. The narrative at the
top of that page has reached 1585 and looks back to Ségur’s mission.
It supplies no date for the claim about the chests.

[Léonard, p. 74 n. 2](https://www.persee.fr/renderPage/bec_0373-6237_1933_num_94_1_449004/bec_0373-6237_1933_num_94_1_T1_0074_0000_1136.jpg)
cites [p. 313](https://archive.org/download/mmoiresindit02lahuuoft/page/313.jpg)
for this quotation. That page mentions Ségur’s dispatch and its first
footnote dates the instructions. The passage about the contents of
the chests is on p. 334. I checked the printed pages in both editions.

The [Bremen inventory](../f209r/README.md#calignon-and-the-german-journey)
provides separate evidence for valuables on the journey.

The distinction matters for translation. [Cotgrave, 1611, under *Bague*](https://en.wikisource.org/wiki/Page:A_dictionarie_of_the_French_and_English_tongues_-_Cotgrave_-_1611.djvu/90)
allows both jewellery and goods more generally for the plural. The parallel
with *pierreries* makes “jewels” plausible alongside the cash. The letter
does not identify particular pieces or say where they ended up.

### Why the party went via England

Friedrich von Bezold prints German summaries in *Briefe des Pfalzgrafen Johann Casimir*, II (Munich, 1884). Neither summary states an amount.

- [No. 184, p. 145, Nérac, 15 July 1583](https://archive.org/download/briefedespfalzgr02joha/briefedespfalzgr02joha.pdf#page=153). In the instructions concerning Johann Casimir, Navarre explains the safer route through England by the royal jewels and money in Ségur's charge. He offers help in the Cologne conflict. A separate passage directs Ségur to deposit the valuables in Germany as a reserve for the defence of the French churches.
- [No. 252, p. 186, Kassel, 12 January 1584](https://archive.org/download/briefedespfalzgr02joha/briefedespfalzgr02joha.pdf#page=194). Ségur himself explains to Johann Casimir why he did not visit him first. The summary again mentions jewels and money, giving the route via England, Holland, Bremen and Brunswick. It does not specify what remained in Bremen.

Bezold cites Ma. 545/3, f. 2 (copy) and f. 170 (original) respectively. His [abbreviations](https://archive.org/download/briefedespfalzgr02joha/briefedespfalzgr02joha.pdf#page=7) identify Ma. as the Munich state archive, black division. These are historical references. I checked only the printed summaries. The present shelfmarks are unknown to me. Ségur's explanation repeats the rationale of his instructions, so these accounts are related.

These reports support the distinction between jewels and cash. They cannot resolve the short diamond in *[?bagues]* or establish what arrived in Bremen. The sum of 50,000 écus remains the letter writer’s report.

### Test of the proposed spelling

Run from the target directory. The test fixes the six signs between
*les* and *du roy*. It lists every isolated 1 in this hand, then every
six-letter entry in the project’s French lexicon within one substitution
of each decoding. It uses no words from the reading column.

```python
import gzip
import json
from code_context import BASE, literal, streams

rows = [(loc, s) for hand, loc, s in streams() if hand == 1]
for i, (loc, sign) in enumerate(rows):
    if sign == "1":
        print(loc, literal([s for _, s in rows[i-3:i+7]], 1))
group = [s for (page, line, k), s in rows
         if (page, line) == ("f207r", "05") and 8 <= k <= 13]
raw = literal(group, 1)
with gzip.open(BASE.parents[1] / "lang/lexicons/fr.json.gz", "rt") as f:
    words = json.load(f)
for form in (raw, "b" + raw[1:]):
    print(form, sorted(w for w in words if len(w) == len(form)
                       and sum(x != y for x, y in zip(w, form)) <= 1))
```

| Value for 1 | Result | Neighbours |
|---|---|---|
| s, frozen key | saiues | naiues, saines, saires, sauues, suiues |
| b, proposed replay | baiues | bagues, naiues |

The controls favour b. In particular the same change gives *bien*
in *ou bien* (207v.23), *se repentist bien* (208r.21) and *qu’il ait
bien* (209r.15–16). Of the two neighbours of *baiues*, only *bagues*
preserves that initial. This test assumes the word boundaries and a
limited vocabulary. A missing spelling could change the outcome.
The [diamond comparison](../arches.md) still favours i at 5.10.
Keep *[?bagues]* and leave the key unchanged.

## Did the writer group the two z shapes?

On 207r.5 the gap between signs 26 and 27 is smaller than either
neighbouring gap. Code 12 on the same page also has this feature.
But in code 33 the gap on the right is even smaller, and a single z
for c in *escrite* has neighbours about as close as our two signs.

| Site | Before | Inside | After |
|---|---:|---:|---:|
| 2.19, code 12 | 15–19 | 10–13 | 15–23 |
| 5.26–27, z z | 22–24 | 14–17 | 22–27 |
| 13.13, code 33 | 18–21 | 13–16 | 10–12 |
| 2.37, c | 12–16 | | 11–16 |

The figures count blank pixel columns in hand-selected horizontal strips
at half size. For each gap [pair.py](pair.py) starts at a chosen blank
column and searches both ways for ink. The ranges cover grey cutoffs
140, 160, 180 and 200. These few examples allow 22 but cannot establish
it. Different sign widths and the slope of the line affect the gaps.

If the preceding signs give *qu’ilz y*, which verb might follow?
In five volumes of Henri IV's letters, *ont* follows the corresponding
phrase in 10 of 53 OCR matches and *avoient* in two. Both occur with a
preceding feminine noun and an agreeing participle. Compare *une grande
armée qu’ils y avoient assemblée* and *barbaries qu’ils y ont exercées*
in [volume IV](https://archive.org/details/recueildeslettre04henr)
(OCR lines 20341–42 and 34988). Neither example concerns this journey.

The search allows s or z, i or y, ignores accents and accepts punctuation
between words. It requires two words after y. No match has *portées* as
the second word. The count includes editorial matter, OCR errors and
uses of *ont* as a main verb. It gives no reliable odds for the tense.
Keep the two signs separate in the transcription and the verb open.

From this directory, with Pillow and the [five OCR files](../mais.md#reproduction)
in the same temporary folder used for the scan, run

```sh
python escus.py "$folder"
python pair.py "$folder/215.jpg" "$folder"
```
