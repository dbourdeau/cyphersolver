# The letter from Enarya in an unknown script (Paris, BnF, Éthiopien d'Abbadie 249)

Status: attempted, open (closed from the evidence 28 Dec 2026). Not deciphered. The signs do not behave like Oromo written in syllables or in letters, and no trace of the Arabic letter that came with it was found. No key, no second text in this script.

Lead: `research/sweep_2026-12-27_coptic/candidates.json` (found in this project's search of Ethiopic books).

## The document

A scroll, 400 x 65 mm, red ink but for a few lines at the top, with a painted band at the top, about 60 lines, a diagram with single signs in the middle, and small figures at the foot. Arnauld d'Abbadie got it with an Arabic letter from
Dejazmach Goshu Zewde of Gojjam, probably in 1839. He sent a tracing from Berbera to J. T. Reinaud in Paris on 14 January 1841. The Arabic letter names as sender Sanna, son of Amir Jibril; Antoine d'Abbadie was told in 1843 that this was the son of Abba Bagibo, ruler of Limmu-Enarya.

Images used:
- **The lithograph of the tracing, dated February 1842** (*Bulletin de la Société de Géographie*, 2nd series, vol. 17, plate; Internet Archive `bulletindelageog17deux`, image n169). Clear; all counts below are made on it.
- The plate of the original in S. Rubenson (ed.), *Acta Aethiopica* I (1987), no. 31, reproduced at <http://abyssiniagateway.net/fidel/SannaIbsa/>. Small and in black and white, but it has the same lines in the same places as the lithograph (the groups of four zeros in lines 26, 36 and 48, counted without the part-lines). It was not compared sign by sign.
- The original was not found among the BnF's open data as digitised.

## Earlier attempts

- Antoine d'Abbadie, letter from Massawa of 28 August 1841 (*Bulletin* vol. 17, pp. 120-124): held up at Tadjoura, he takes the language to be Oromo and the script to be syllabic, written from right to left. He put the Arabic into Oromo in Ethiopic letters and counted 563 letters, against 570 in the letter (without the signs he took for punctuation). He failed; three words are mentioned as weak guesses. Date and both counts were read on the page image.
- His notebooks: d'Abbadie 272, ff. 65r-66r (his copy of the signs in groups, with remarks) and d'Abbadie 265, f. 2v and f. 106v (1843), again without result.
- Rubenson 1987: no later attempt known; no internal evidence that the scroll and the Arabic letter belong together; it "strongly resembles an ordinary magical scroll".
- Two web searches on 28 Dec 2026 found nothing later. The *Athenaeum* also printed a notice of the letter (Glottolog record); not seen.

## What was done here

1. `tests/seg3.py` cut the lithograph into 616 numbered boxes on 61 lines (the diagram left out; a few signs that touch the frame lines at the top are missing). `boxes.json`.
2. Two separate model readers sorted the boxes into kinds of sign, each making its own list, without seeing the other's: `signs_reader1.tsv` (33 kinds), `signs_reader2.tsv` (57 kinds). Dots and small strokes are kept as marks after a slash.
   **They agree only in part:** two signs that reader 1 calls the same are the same for reader 2 in 39% of cases, the other way round in 54%; chance would give 5 to 7%. Both say that more than a third of the signs, the 2-shaped and wave-shaped ones, shade into one another.
3. `tests/repeats.py` counts groups of signs that come back and that **both** readers see as the same. The control is real Oromo prose, cut to the same line lengths, written in syllables (57 kinds) or letters (33 kinds), and read by two simulated readers who make as many errors as ours. The 19 signs that both readers call a zero are left out; with them the letter has 11, 122 and 37. The counts are pairs of matching places: the 82 come from 39 different groups, 44 of them from the 2-shaped sign beside itself.

| | the letter | the letter's signs shuffled | Oromo in syllables, same reading error (20 samples) | Oromo in letters (20 samples) |
|---|---|---|---|---|
| repeated groups of three signs (pairs) | **3** | 1.1 | 20 on average, 3 to 98 | 26 on average, 8 to 57 |
| repeated groups of two signs (pairs) | **82** | 64 | 122 on average, 45 to 316 | 343 on average, 157 to 539 |
| the same sign twice in a row | **27** | 11 | 4 on average, 1 to 8 | 40 on average, 28 to 50 |

   One of the 20 syllable samples has as few repeated groups of three as the letter, none of the letter samples.
4. `tests/feat.py`: the same question without any labels, by comparing the shapes with a program. In the plain test groups of three do repeat more than in a shuffle (z = 4.3), through the zeros and look-alike neighbours. Leaving out neighbours that look alike, groups of three repeat no more than in a shuffle (z = -1.1). Two pages of Ge'ez, bent by a program until the signs vary as much as here, still show it (z = 4.9); bent one step further they do not (z = 1.0).
5. The Arabic letter repeats *lakin* ("but") about thirteen times and "the land of Gudru" three times. Under both readings the commonest pairs in the letter are a sign beside itself or beside its near twin. The commonest pair of two different signs that both readers see occurs twice. No group behaves like *lakin*.
6. The claims reviewer's control (`tests/variation_control.py`, 1,000 samples a row; it needs the Oromo sample): if some signs are drawn differently in a way that misleads both readers alike, the readers' agreement stays the same (0.39 / 0.54) and the repeats go.
   With no such signs 2% of the syllable samples have three or fewer matching pairs of three-sign groups, with 20% of them 32%, with 30% of them 55%. So a script with many forms, or a careless tracing, could hide Oromo. It would not explain why like stands beside like.

## What it means

- The counts speak against d'Abbadie's assumption, a sign-for-sign version of the Arabic letter in Oromo, in syllables or in letters. **They do not rule it out** (point 6).
- Like stands beside like far more often than in the syllable control. This can be a mark of invented writing, where the hand varies the sign it has just made (our general knowledge, no source looked up). It is not proof: a script with many forms for one sound, or a text of lists or charms, could also give few repeats.
- The form (painted band, diagram, small figures, red ink) is that of a protective scroll, as Rubenson says.
- **We think the signs are for show and carry no text. That is a guess, not a result.**

Limits: the counts rest on a tracing of 1841, on two model readers who agree only in part, and on Oromo prose of today from an encyclopaedia, not on an Oromo letter of 1839. Nobody who knows Ethiopian scrolls has looked at this.

## Remaining gaps

- The whole text, about 60 lines and a diagram - blocker: no-key-material. No second text in the script, no key; the Arabic letter does not fit as a parallel.

## Escalation

- [x] siblings: no other document in this script is known (Rubenson 1987); first leaves of 193 Ethiopic books in Paris seen, none.
- [x] clear-pages: the Arabic letter was tested as a parallel by its repeated words; no match.
- [x] known-keys: d'Abbadie's syllabic assumption tested against controls.
- [x] print: Bulletin 1842, Acta Aethiopica I, d'Abbadie's notebooks 265 and 272.
- [x] key-rebuild: no stable set of signs to work on; two readers differ on more than a third.
- [x] retry: a colour photograph of the original, and a specialist in Ethiopian talismanic scrolls, are the next step.
