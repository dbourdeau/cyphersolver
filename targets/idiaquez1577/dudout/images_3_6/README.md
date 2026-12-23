# idiaquez1577, images 3-6: transcription and reading (23 Dec 2026)

The target, its conventions and images 1-2 are LcCompany/WAINUT's (PR #510, credit lccompany). This folder adds the part
that was not transcribed: the 78 cipher lines of images 3-6 (23 + 22 + 23 + 10; the earlier estimate was about 105).
None of their transcription, reading or script files is changed.

## Method

1. `PROTOCOL.md` was written and hashed (SHA-256 ac1b0be8...6188) before any sign was transcribed; local hash only, no
   time stamp token. Image 3 had been opened once at screen size to judge whether it was legible.
2. Transcription A (Claude Opus 5.6, who knew the key) and transcription B (a second Opus 5.6 agent, which saw only the images
   and the sign conventions, not the key or any reading). Both hashed before comparison. Agreement 0.990: 12 differences of 1,232 signs,
   settled by shape on the image.
3. `../../key_frozen.tsv` applied without change. It was made on other letters.
4. One measure (`scripts/mesure.py`, result in `MEASURE.txt`): Spanish trigram log-likelihood per letter of the raw decode,
   against 200 keys with permuted values. Frozen key -2.141, best control -3.028, median -3.573. The criterion written
   beforehand (above all 200 and by 0.20 or more) is met. The corpus is not in the repository.

## Count (`scripts/count.py`, `words.tsv`)

516 cipher words.

| class | words | share |
|---|---|---|
| given by the frozen key alone (S) | 456 | |
| code group V.Md. (C) | 11 | |
| **strict count (S + C)** | **467** | **90.5 %** |
| need one of the sign rules below (R) | 39 | |
| with the sign rules (S + C + R) | 506 | 98.1 % |
| probable (P) | 8 | |
| hole (H) | 2 | |

The headline is the strict count: the rules were found on this same letter, so words that need them are holes there. The
count treats u/v, i/j/y and doubled letters as equal.

## Sign rules seen on images 3-6

Proposals, not added to the key. Tested on another letter with its period decipherment, 1410,65-66 (`rule_test_1410_65/`):
**small 2, tilde and underline pass; 2 = f, dot before 7 = ch and two dots above 15 = ll could not be tested** (too few occurrences).

With the three rules that pass, 23 of the 39 words are read: 490 of 516 (95.0 %, 0.9496 unrounded, so still under the bar). Eight of the 23 rest on
a form of the tilde that did not occur in the test (over 30, 33 or 35); without them the figure is 482 (93.4 %). This second count departs from
the protocol of images 3-6, which makes a hole of every value not known beforehand. The headline stays 467 of 516.

- **small 2 above a sign: the sign is cancelled** (*exhorta*, *lexos*, *rayz*);
- **2 with a vowel mark: f** (*oficio*, *fue*, *confundir*, *defender*, *ofrescieron*); the key already has 26 = *fi*;
- **a dot before 7: ch** (*hecho*, *mucho* twice, *sospechas*, *enpacho*);
- **a tilde on 30, 33, 35, 36: r is written** (*sembrado*, *proposito*, *protector*); on another numeral it adds a final *r*;
  **an underline on 30, 31, 35: l instead of r** (*obligada*, *platicas*, *cumplidas*);
- **two dots above 15: ll** (*ella*, *dello*, *della*).

They would also explain marks left open on images 1-2: *aquí llaman*, *mudable* and *recato* (small 2), *inferiores* (2 with
a dot), *excluydo* and *exemplar* (underline), *mucho*. This is for LcCompany to decide; the figure for images 1-2 is not
changed here.

## Limits

- Both transcriptions and the reading are by AI agents of the same model; no person has checked them.
- Three of the sign rules are still untested on another letter (see above). More glossed letters of 1577 would be needed.
- Images: PARES 3577720, used privately; no image, crop or derivative is included. Origen de los datos: Ministerio de Cultura.
- DECODE public records searched on 23 Dec 2026 ("Idiaquez", "Idiáquez", "Simancas", "Genova 1577", "1410"): no record of leg. 1410.
  Of the 20 Simancas rows listed, the 12 displayed belong to other legajos.

## Run

From this folder: `python3 scripts/decode.py transcription_images_3_6.txt ../../key_frozen.tsv [--rules]` and
`python3 scripts/count.py`. `mesure.py` needs a Spanish corpus file `corpus-es1900-letters.txt`.
