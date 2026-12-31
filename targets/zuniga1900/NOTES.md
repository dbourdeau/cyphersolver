# zuniga1900: Ysmael G. Zúñiga, Chilapa, to the Finance Ministry, January to July 1900: numerical key

Status: already solved at the time for sixteen of the eighteen pieces. One sentence of 15127 that the decipherment of the time leaves out is read here with the key. **15106 and 15125 are decoded, not read: the test set for them failed.**

What the folder adds is the key. CEHM-Carso, Mexico City, Fondo CDLIV (Colección José Y. Limantour), second series: 1900.2.15105-15127, to Vicente Luengas at the Finance Ministry, and 1900.10.18087, to Limantour. Sixteen telegrams and two letters (15119 and 15123).

[Transcription](transcription.txt) · [period decipherments](period_clear.txt) · [key](key_zuniga.tsv) · raw output and readings in [texts/](texts/) · [checks](verification/README.md)

Two other keys from the same papers have their own folders: [torres1900](../torres1900/NOTES.md) (the "Clave Pineda") and [garcia1900](../garcia1900/NOTES.md). The three were made and tested together; the frozen files of all three are here, in [verification/frozen/](verification/frozen/).

## The key
Syllables in alphabetical order, about 7 to 345; words 353 to 654. 269 frozen entries, of which 85 seen once.

The Torres table has the same design and 35 numbers in common with this one. None of the 35 has the same value: they are two tables.

In a letter in clear to Limantour (15102, 23 January 1900) Zúñiga writes that Governor Mercenario gave him a key, and then sent him a telegram in another key, similar but not the same. We do not know whether the key rebuilt here is one of them.

## What is new
- The key. We found it neither in this repository nor elsewhere.
- **15127** (27 July 1900), page 2: one sentence that the typed decipherment 15128 leaves out. Read under the short-text floor: 16 of 18 cipher words, 2 holes (`floor_used`).
- **15106** (12 March 1900), decoded, not read: Zúñiga has caught the threads of the Oxtutla crime, against the State Government's account. No period clear on file.
- **15125** (25 June 1900), decoded, not read: the Governor of Guerrero tries to stop his festivities for the re-election of Porfirio Díaz and takes the band. No period clear on file.

15106 is underlined and crossed in pencil group by group, and pencil strokes on 15125 cut 21.81.20 again as 218-120. Somebody worked on both at the time. We have not found that decipherment.

Three pieces in clear touch the matter of these two telegrams. In 15124 (21 June 1900) Zúñiga complains that the Governor has ordered him to break the contract with the town band. 15102 says that fifty men of the 14th battalion had come to Chilapa; the frozen key gives *ag* for the 14 that the sense wants in 15125. 15118, Luengas's reply to the messages of 19 and 23 May, names a Don Rosendo; a {Rosendo} is not sure in 15106. This is context, not a test: both telegrams stay decoded, not read.

`python3 scripts/count_words.py` counts the words of the three passages: 119 clean, 21 not sure, 7 not read, of 147. By passage: 39 of 53 (15106), 64 of 76 (15125), 16 of 18 (15127). Clean means that the frozen key gives the word as it stands. `fraction_read` in `profile.json` counts 15127 only.

## Tests
See [verification/README.md](verification/README.md). In short:
- One telegram left out at a time: 2,040 of 2,209 groups right (0.923); best of 2,000 shuffled keys 0.021.
- Letter-triple score on the two telegrams held out, to beat all 2,000 shuffled keys: 15106 (3 above) and 15125 (1 above) **fail**. Not repeated.

## Values added after the test
`key_zuniga.tsv` marks them; the frozen key is `verification/frozen/final/cle-Z.tsv`. 7 values from the context: 273 tre, 329 ando, 231 pla, 63 cha, 218 or, 94 ep, 278 ua. They are not counted as clean.

## Limits
- The key was aligned by script and then corrected by hand (`FIX` and `DROP` in `verification/frozen/outils/cles.py`). The score with one telegram left out was made after that, so it is not blind.
- Numbers such as 9, 14 or 16 also stand for themselves in the telegrams. In 15125 the key gives *ac* for 9 and *ag* for 14; the sense wants the figures.
- The sender makes slips: *verga* for *venga*, *batallor* for *batallón*, *arreguéme* for *arrégleme*. They are left in the transcription and marked { } in the readings.
- No person has checked the transcription or the readings. All readers are the same model.

## Remaining gaps
- 15106 and 15125 - blocker: no-key-material; the test failed. A period decipherment, if found, would settle them.
- 15127, two words of the sentence read here - blocker: no-key-material; {política} is written pe-li-ti-ca, and one group gives *za*, which makes no sense there.
- Groups without a value (3, 8, 16, 19, 30, 81, 90, 137, 163, 164, 212, 216, 295, 308, 315, 342, 359, 374, 496, 515, 562, 614, 704, 755) - blocker: no-key-material; rare numbers, or places where the period clear does not follow the cipher. `scripts/decode.py` prints them as [n].
- 15106, a word after "Al" - blocker: illegible; under the CEHM watermark.

## Escalation
- [x] siblings: the numbers from 15101 to 15128 opened, with 18087. 15102, 15103, 15104, 15118 and 15124 are in clear, without a key table. The viewer has no image under 15129.
- [x] clear-pages: the period decipherments are on the sheets or filed next to them (15107, 15110, 15114, 15116, 15128); none for 15106 or 15125.
- [x] known-keys: the Torres table is another table (35 numbers in common, no value the same). The neighbours 15130 and 15131, to and from General Reyes, August 1900, also have number groups; this key was not tried on them.
- [x] print: see Prior work; Narváez's book of 2019 not seen.
- [x] key-rebuild: 7 values added from the context after the test, marked in the key.
- [x] retry: 15106, 15125 and the sentence of 15127 gone through again with those values, which count as not sure. The test was not repeated.

## Prior work
Checked on 23 December 2026.
- This repository: 15119 and 15123 are lead 1458 in `research/leads.json` (not in the catalogue), vetted "partly_read" with their pencil glosses and no key table. Both are also in `research/latam_mexico/cehm_hits.json`, with the clear letters 15102 and 15124. The other pieces are in neither file, nor in `targets/` or the catalogue. Pull requests and issues: nothing on Luengas.
- DECODE, public search: no record for Limantour, Luengas, Chilapa, Zacatecas or the shelfmarks. Narváez 2015: nothing.
- Web searches with the rare names (Oxtutla, Copalillo, Courmont, Dupin): inconclusive. Works on Guerrero under Porfirio Díaz exist that we could not read.
- **Not checked:** Narváez's book of 2019 (no copy at hand), Historia Mexicana 75/2, HCPortal, Cryptiana page by page.

No claim of priority. The CEHM records of the glossed telegrams give the period clear as "posible significado".

## Images
CEHM's public viewer, no login. The scans are linked in `profile.json`, not copied.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Y. G. Zúñiga to Vicente Luengas, Finance Ministry, 12 March 1900](https://www.ww1ciphers.com/m/4439) (his count: 122 of 124 (deciphered)). State raised on this list: see the reading named in profile.json (words our key does not give letter for letter stay in brackets).
