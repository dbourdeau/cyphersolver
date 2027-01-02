# Jain palm-leaf catalogues, cipher test (2 Jan 2027)

By Claude Code. **No cipher found (0 rows).** The printed catalogues of the Cambay, Jaisalmer and Patan palm-leaf books (mostly 12th to 14th c.)
were read again from the page images and every line was tested against the documented Indian scribal ciphers.

## Why again

`sweep_2026-12-31_india` searched these four catalogues by word and found nothing, but the archive.org text of Cambay I has no Devanagari
at all, so a note in Sanskrit could not have shown there.

| Catalogue | archive.org item | Pages |
|---|---|---|
| Punyavijaya, Cambay I (1961) | `in.ernet.dli.2015.495233` | 204 |
| Punyavijaya, Cambay II (1966) | `in.ernet.dli.2015.325555` | 307 |
| Dalal, Jesalmere (1923) | `DalalCatalogueOfManuscriptsAtJesalmere1923` | 180 |
| Dalal and Gandhi, Pattan I (1937) | `in.ernet.dli.2015.367307` | 590 |

All 1,281 pages were read twice with Tesseract (tesseract.js): Sanskrit alone, and Sanskrit with English.

## Tests

1. **Ciphers undone on every line** (`scripts/cipher_scan.py`; 47,267 and 41,939 lines and parts of lines of 8 to 60 syllables). 40 systems: reversed
   syllables, neighbours exchanged, Muladeviya (Yasodhara's pairs, and with the Mysore pairs), Kautiliya (with and without the vowel exchange), Sahadevi,
   Datasi, and every shift of the consonant row. A line counts as a hit when it looks more like the catalogues' own language after the cipher is undone.
2. **Colophon words turned round** (`reversed.py` of the December sweep, strict and loose): 0 hits.
3. **Digit ciphers** (runs of nine digits or more found by both readings): of 305, the 40-odd without page-number spacing that were listed first were looked at;
   they are misread English, and the two inside verses are dotted gaps (seen on the page). The rest, mostly number lists, were not read one by one.
4. **Editors' remarks** (cipher, secret, peculiar, cannot be read, mystic ...): only damage, and the letter-numerals of the Patan leaf numbers.

| Control | Sanskrit reading | Mixed reading |
|---|---|---|
| Real lines enciphered with a letter exchange or shift, gain over 0.4 | 91 to 99% | 96 to 100% |
| Real lines reversed, gain over 0.4 | 51% | 54% |
| Neighbours exchanged, gain over 0.4 | 50% | 54% |
| Best line of a random exchange table: median of 24 tables, highest | 0.54, 0.98 | 0.43, 0.76 |

The two reversed Poona colophons of the December sweep gain 0.46 and 0.57, and "reversed" comes first for both.

The highest gains of the real systems (1.27 and 1.22) are short, garbled lines and make no sense undone. The top 45 or so of each reading, all reversed hits
over 0.4, and the first 110 of the 197 hits found in both readings were read through: Prakrit verse, index entries, grammar, misread print. Two were checked on
the page: Cambay II p. 407 (Unadi rules) and scan 214 (a list of letters in a Prakrit grammar).

## What this does not show

- Only what the editors printed was tested. A line they left out, or called illegible, is not here. Many entries print no colophon.
- **Reversed lines are the weak point:** about half would stay under 0.4. The word search covers only those with *likhitam* or *pustakam*.
- Lines under 8 syllables, digit ciphers written in words, and invented signs were not tested.
- The Sahadevi and Datasi tables come from OCR and are doubtful in places (see the December sweep).
- The OCR has many errors, and the model was trained on it.

## Left

- Minkowski 1994 and 1998: still no text online. The INDOLOGY thread of January 2015 cites the second and names no manuscript.
- Punyavijaya's *Bharatiya Jain Sramana Samskrti ane Lekhanakala* (1935): not found as a file.
- Punyavijaya's Jaisalmer catalogue (1972), the later Patan catalogues and the Koba library: not searched. Photographs of the leaves would test what the editors skipped.

## Running it

`render.py <pdf folder> <image folder>`, then `ocr.js <image folder> <text folder> <workers> [san+eng | san]` with `NODE_PATH` at a folder holding `tesseract.js`,
`@tesseract.js-data/san` and `@tesseract.js-data/eng`, then `cipher_scan.py <text folder> <out.tsv>` (`JOBS` sets the number of processes). The scans and the text are not kept here.
