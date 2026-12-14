# What the treasure manual asks its reader to write

Image comparison by minimumnz with OpenAI Codex GPT-6, 13 December 2026.
Follow-up to Daniel Bourdeau's [Gotha survey](README.md) and the
[question about the introductory sentences](../vetting_2026-11-30_dbourdeau/README.md).
These are proposed readings of the surrounding Arabic and a comparison
of the drawings. The signs have no proposed plaintext here.

## The word before the ruled lines on Gotha 36r

Immediately above the first ruled line I read **وهذه القلفطريات**,
approximately “and these are the magical signs”. The spelling of the
middle of the noun is less certain than the identification. Compare
*qalfaṭīriyyāt* in Lucia Raggetti, [Apollonius of Tyana's Great Book of
Talismans, p. 166 n. 22](https://cris.unibo.it/retrieve/e1dcb332-54fc-7715-e053-1705fe0a6cc9/2019_Raggetti_Nuncius_34_Apollonius%20of%20Tyana%20s%20Great%20Book%20of%20Talismans.pdf#page=12).
The note allows magical signs or talismanic drawings. That is a lexical
parallel from another work. It supplies no sign values.

Several lines earlier we have **في شقفة نيه**, apparently “on a raw
[unfired?] potsherd”. The fumigants occur in the prose. Further instructions
intervene before the demonstrative *these* and the signs. The immediate
label makes it risky to align the first group with the first ingredient
in that earlier list. De Sacy's report may still apply elsewhere.

## Reconsidering the two “lips” on Gotha 106r

The order of the consonants matters. I read **شقفتين** (š-q-f-t-y-n,
two sherds) where the earlier notes took the noun as **شفتين**
(š-f-t-y-n, two lips). Compare these places from right to left.

- **106r**, in the line with *fa-ktub* and *hādhihi l-asmāʾ* (“write …
  these names”), look for the extra letter between shin and fa. The
  following word looks like **نيه** again. The bottom rubric repeats the
  noun in the singular before “the second”.
- **Paris view 76, right**, fourth prose line, has the corresponding
  dual after “the names”, followed shortly by a dual pronoun in the
  instruction to throw them in the water.
- **106v and Paris**, after the pictographs, both have **في شقفة نيه**.
  The singular also occurs independently on Gotha 36r. The repeated
  spelling and the physical action favour portable objects. The precise
  material and vocalization need checking by an Arabic reader.

The earlier filenames with “lips” still identify the same sign rows.
The instruction calls what is to be written *names*. It leaves open
whether any one picture spells a letter, represents a whole name or
serves a ritual function on its own.

## The third writing crosses different line breaks

Start just after the third heading, red in Gotha and pale in Paris.
Read **right to left across lines**. The rows below refer to the
comparison sheet, each row showing a region rather than a fixed number
of characters. Some crops overlap.

- **1–3.** The initial curved sign differs. Then comes a zigzag near a
  cross and a figure with three tipped branches. Paris ends the line
  there. Gotha puts the branches and the next box on the same line.
- **4–9.** Both have a box with two short strokes at its base, a small
  looped or hooked cross, paired bars with teeth or loops below, a
  cross with feet, a double crossbar and a fork hanging from a bar.
  Gotha breaks here. Paris continues. The number of teeth differs.
- **10–11.** The first narrow Paris sign is a weak match for the wide
  Gotha gate. A fan, a horizontal stroke with an end bar and a set of
  loops follow. Paris breaks again.
- **12–15.** Both show a gate with a projection, two angles, a stacked
  figure between uprights and a bent stroke over bars. Gotha moves
  that last figure onto the next line, just before the Arabic.

Thus the order of several complex figures survives changes in layout.
It is worth keeping the two-bar group together in a transcription trial.
The comparison was made side by side and the group boundaries are
editorial. It cannot distinguish copied talismans from enciphered words.

## Reproduce the comparison

The Gotha host (dhb.thulb.uni-jena.de) answers scripts with a bot-check page (HTTP 200, no image), so the Gotha curl lines below fail from a script: save those images from a browser (Chrome route) into the same folder names. The Paris (openapi.bnf.fr) line works with curl.

Download the three [Forschungsbibliothek Gotha, Ms. orient. A 1299](https://dhb.thulb.uni-jena.de/receive/ufb_cbu_00005027)
images and the [BnF, Arabe 2764, Gallica view 76](https://gallica.bnf.fr/ark:/12148/btv1b110024829/f76.item)
spread locally. Run from this directory with Pillow installed.

```sh
d=$(mktemp -d)
for i in 077 217 218; do
    curl -fLsS "https://dhb.thulb.uni-jena.de/api/iiif/image/v2/ufb_derivate_00004297%2FMs-orient-A-01299_${i}.tif/full/full/0/default.jpg" -o "$d/${i#0}.jpg"
done
curl -fLsS 'https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f76/full/max/0/default.jpg' -o "$d/par.jpg"
python compare_third.py "$d" "$d/sheet.png"
echo "$d/sheet.png"
```

The script checks scan dimensions and places the crops at native size
with Gotha on the left. No scans are included in the repository.

## A control for the direction of reading on 34v

The [Gotha circle, canvas 74](https://dhb.thulb.uni-jena.de/api/iiif/image/v2/ufb_derivate_00004297%2FMs-orient-A-01299_074.tif/full/full/0/default.jpg)
resolves the two similar letters in the [Paris circle, view 70](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f70/3120,1300,1100,1080/1100,/0/default.jpg).
On the 1836 × 2580 Gotha image inspect x 490–760, y 1500–1580.
Counting from the right in the top band, the sixth letter has a dark dot
inside its bowl (jim). The ninth lacks it (ḥāʾ). This supports the
earlier reading of the Paris line on graphic grounds. The order of the
last two values in question had previously been chosen to fit the sum.

Reading by threes gives 294, 753, 618. Each row, column and diagonal
sums to 15. Swapping 3 and 8 gives row sums 15, 20 and 10. The
manuscript writes a single line. The grid is a reconstruction, and its
success gives no letter values for the next band.
