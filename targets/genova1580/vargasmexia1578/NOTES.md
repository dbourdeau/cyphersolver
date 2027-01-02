# Philip II to Juan de Vargas Mexía, El Pardo, 4 August 1578 (BnF Espagnol 132 no. 37, f. 79r-80r)

Read with the published key of Philip II's general cipher (Cp.30), 1 January 2027. Part of the entry `targets/genova1580`: the profile in force is `../profile.json`, the first one is kept as `profile_PR6038.json`; page https://cyphersolver.com/genova1580.html.

**State:** read. 1,108 cipher signs, 1,106 with a value; 616 cipher words, 585 of them sure (0.950). **The key is not ours.** It was printed by Mariano Alcocer in 1921 and tied to this volume by Satoshi Tomokiyo in 2020. New here: the text of this letter, for which we found no earlier reading.

**Same key as `targets/genova1580`.** That entry holds the letters in Cp.30 under "one key, one entry". So this letter stands in a subfolder of it, like the other letters in the same key.

| Document | Where | Date | Cipher |
|---|---|---|---|
| f79 | BnF Espagnol 132 no. 37, f. 79r-80r, Gallica [view 76](https://gallica.bnf.fr/ark:/12148/btv1b10032556x/f76.item) (right page) and [view 77](https://gallica.bnf.fr/ark:/12148/btv1b10032556x/f77.item) | 4 August 1578 | 1,108 signs, 66 lines |

## Content

The King answers eleven letters from his ambassador in Paris. They report how the Duke of Alençon entered the Netherlands and was received by the Count of Lalaing at Mons. Saint-Gouard, the French ambassador, has had an audience: he said how much the King and Queen Mother of France regretted it, that she had gone to speak to her son herself, and that people were forbidden to follow him. He brought a letter in her own hand. Philip answered that he trusted them and asked for deeds. Vargas is to speak in Paris in the same sense, and to go on finding out which French ships sail for the Indies.

The clear opening says five letters but gives four dates (6, 7, 10, 11 July), then six letters with five dates (15, 16, 20, 22, 23). Two letters may share a day; it does not touch the cipher.

## System

Each sign is a consonant or vowel (number or letter), a mark after it for a vowel, and a mark above it for a closing consonant; two dots above double the consonant. Groups of consonants have numbers 30-37. Common words have numbers from 38, crossed numbers, or short cursive words (*Ta* duque, *zom* para). No word division.

`key.tsv` is the whole table printed by Alcocer (pp. 634-640), copied from the page images, with four crossed numbers from published readings, because the print has a gap between 99 and 129. `key_added.tsv` has two more: 115 *tanto* (an earlier table by Brice Dudout) and 107 *su Santidad* (below).

One rule of the printed table solves a sign that looked odd: a sign with a small number above it is a null. 79r.13 has 20 with a bar and a small 3.

The cursive *z* of *zom* and *zum* looks like a capital R; the script reads `{Rom}` and `{Rum}` as *zom* and *zum*, as the published readings do.

## Order of work

1. Key tables and the list of readings already made were studied. No reading of this letter was seen.
2. The letter was transcribed by shape: `passes/blind_transcription.txt`, SHA-256 `89b2997fa6b23ffd51f2fccccbfcd5800cb62c938f3c73d9e90e7ae07e6991ea`. The table of letters had been seen before, and a few names (Lalaing, Sant Gouart) were recognised while copying. So it was made before any decoding, but not by someone ignorant of the key.
3. Alcocer's table was copied and hashed: `key.tsv`, SHA-256 `a2f16b71dd8ff31bde21529526350f62499de548134e33434b38a3781c443cf8`.
4. First decode, of the blind file unchanged: 1,107 of 1,111 signs had a value and the text read.
5. Doubtful signs were looked at again on the image, now knowing the decode. Changes are listed below.
6. Decode and word list were hashed, and only after that were printed editions searched (`PRIOR_ART.md`).

The order rests on our own record.

Changes against the hashed transcription, each from the image:

- 79r.4 crossed 41: the doubtful bar above is not there.
- 79v.7 `{Lam}` is `{Lum}` (the u is open at the top).
- 80r.13 13 with a caret, not a small v: *indias*.
- 79v.16: the remains after 20 are not counted as a sign.
- Question marks taken off 79r.13 `20^-3`, 79r.24 `t`, 79v.5 `6c` (next to a blot), 79v.7 `10^\`, 80r.1 `12t`.

## How much this proves

`control.py` (output in `control.txt`): the printed key scores -1.961 per letter against Spanish of the period. 1,000 shuffled keys of the same build give -4.238 on average and -3.330 at best. `docs/_validate.py`: pass (random keys at best -2.951, keys fitted to shuffled text at best -2.284). The key was fixed before this letter was decoded, and no letter value was changed.

The transcription was checked by one reader only, the one who made it.

## Words not counted as sure

All 31 are in `words.tsv`. Twenty-two are damaged by the binding, which hides the line ends of f. 79v. The others:

- 79r.5 *atevio*: the writer left out the r of *atrevio*.
- 79r.9 *hec o*: only one dot stands before the 7 where *cho* needs its own; read *hecho*.
- 79r.11 crossed 107, *su Santidad*: our inference, one place here ("nuncio ordinario de ..."). The same number stands in letters of ff. 73 and 81 of this volume, where cabinet-noir also suggests it ("audiencia de ..."). 108 is *su Magestad* and 109 *su Alteza*, so a block of titles fits. Not proved.
- 79r.23 crossed 143 with -as: the table gives *voluntad*, which has no such form and no sense here. 144 is *vuestro*, and "las dichas vuestras primeras cinco cartas" fits. Probably a slip of one number. The image shows 143.
- 79v.7 *mismo Reyna*: the + for the feminine and the article are missing.
- 79v.9 *prohibicions*: no dot for the e.
- 79v.12 *iuntamente*: a grave (m) stands over the sign for *-mente*; no m is wanted.
- 79v.22 and 79v.27 *assegura*, *deve ... vir*: the supplied letters are ours; no remains are visible.

Slips of the writer where every letter is clear, counted as sure: *una cartas*, *embiamdo*, *hermandads*, *corespondiendo*, *menester menester*, *en las quales* twice.

## Remaining gaps

- The line ends in the gutter of f. 79v; they need the original.
- Crossed 107 and 143, as above.
- The King's answer to the Queen Mother, and her letter, both mentioned here, were not looked for.
- Teulet's volume V, which prints Spanish papers of these years, was not found openly readable.

## Files

`transcription.txt`, `key.tsv`, `key_added.tsv`, `words.txt` (word limits), `decode.py` (writes `decryption.txt`, `words.tsv`, `validation.tsv`; `--check` compares), `control.py`, `control.txt`, `reading.md`, `translation.md`, `PRIOR_ART.md`, `passes/`.

## Credit

Key: Mariano Alcocer (1921); J. P. Devos printed it too (1950). Identification of the cipher in this volume: Satoshi Tomokiyo (2020). Values of crossed 108, 113, 117, 118: cabinet-noir and the contributors of `targets/genova1580`; 115: Brice Dudout. Transcription, reading and translation: KubaFracek with Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz, 1 January 2027. No human palaeographer has checked it. Images: Gallica, BnF; none are stored here.
