# The adopted sign table: run on R9614 against the decipherment of the time, and applied to the letters (24 December 2026)

The maintainer adopted the one-value-per-form sign table (table B) in #3488. It is now `../sign_table_forms.tsv` (41 forms), and `../decode_forms.py` decodes with it. No sign value was changed.

## 1. R9614 against R9613's decipherment
R9614 (RAH Salazar 9/24 ff. 208r-210v, 18 June 1522) is a second cipher copy of the letter whose decipherment of the time is bound with R9613. The transcription already here (`R9614_signs.txt`) merges look-alike forms, so R9614 was copied again by form (`R9614_forms_signs.txt`). The older files stay as they are.

The rule (`protocol/table-adopted-2412/PREREG-R9614.md`), the table, the key, the clear text and the program were hashed before the copy, and the transcription before the decode. The measure was run once, with the key as it stood, without the six values of section 3. **The hash was not published beforehand**, so it has no outside witness.

| no. | criterion | threshold | result | |
|---|---|---|---|---|
| 1 | letters written with signs that stand against the same letter of the clear text | at least 85 %, and 30 points above the best mixed key | **1,721 of 1,821, 94.5 %**; best of 1,000 mixed keys 735, 40.4 % (mean 20.0 %) | pass |
| 1 | tables with values exchanged between look-alike signs that do as well | at most 10 of 1,000 | **0** (best 1,563, 85.8 %) | pass |
| 1 | the old table, first value, on the same copy | below | 1,479, 81.2 % | pass |
| 2 | forms contradicted, each hidden in turn (met 5 times or more) | at most 1 | **0 of 34** | pass |
| 3 | sure words, two readers blind to R9613 | at least 80 % | **1,142 of 1,267, 90.1 %** (without names 1,128 of 1,246, 90.5 %) | pass |

**Not decided:** six forms are met fewer than 5 times (`b`, `tt`, `oo`, `Bz`, `gq`, `xl`; their few places agree with the table), and `e9` = c is not met. The least clear of the 34 is `X` = h, 5 places of 9.

**Words.** Words of the clear text spelled in full by the raw decode, in place: 1,054 of 1,230, 85.7 % (without names 1,036 of 1,205, 86.0 %). Leaving out every word that touches a code value taken from this same pair in December: 1,006 of 1,180, 85.3 %.
Of the readers' 1,142 sure words, 991 are spelled the same as the clear text in place (86.8 %; without names 980 of 1,128, 86.9 %). The other 151 include spelling (*asi / assi*), wording that differs between the two copies, and possibly misreadings: they were not separated one by one.

**What this does not show.** The code values are not tested: 26 of them came from this same pair. The author had seen R9613's text before; the copyists, the arbiter and the readers had not. All are AI agents of one model family. No person has checked the signs.

The two copies agree at 3,040 of 3,056 tokens (99.5 %). A third agent settled 12 places on the image; 4 stay doubtful. R9614 stays counted once with R9613 and does not enter `fraction_read`.

## 2. The table applied to fourteen letters
Nothing was copied or read anew: these are the copies and blind readings of #3488, counted with the same strict rule. `Rxxxx_reading.txt`, `_decode.txt` and `_text_es.md` now follow the adopted table; the Spanish text changes only where one of the six codes stands. `_signs`, `_decode_A`, `_decode_B` and `_reading_forms` stay as the record of the earlier tests.

| letter (1522) | sure words, old table | sure words, adopted table and six values | the same without names | state |
|---|---|---|---|---|
| R9594, 15 March | 794 of 1,304, 60.9 % | 1,130 of 1,304, **86.7 %** | 1,100 of 1,265, 87.0 % | read in part |
| R9603, 2 May | 659 of 971, 67.9 % | 888 of 971, **91.5 %** | 875 of 954, 91.7 % | read in part |
| R9604, 3 May | 409 of 607, 67.4 % | 551 of 607, **90.8 %** | 544 of 600, 90.7 % | read in part |
| R9608, 21 May | 486 of 724, 67.1 % | 653 of 723, **90.3 %** | 626 of 692, 90.5 % | read in part |
| R9609, 26 May | 764 of 1,124, 68.0 % | 996 of 1,124, **88.6 %** | 974 of 1,095, 88.9 % | read in part |
| R9611, 4 June | 301 of 479, 62.8 % | 415 of 479, **86.6 %** | 400 of 460, 87.0 % | read in part |
| R9612, 11 June | 543 of 851, 63.8 % | 758 of 850, **89.2 %** | 740 of 825, 89.7 % | read in part |
| R9616, 26-30 June | 1,456 of 2,167, 67.2 % | 1,950 of 2,167, **90.0 %** | 1,899 of 2,107, 90.1 % | decoded, not read |
| R9618, 26-30 June | 197 of 288, 68.4 % | 267 of 288, **92.7 %** | 263 of 283, 92.9 % | read in part |
| R9620, 10 July | 280 of 418, 67.0 % | 353 of 418, **84.4 %** | 350 of 412, 85.0 % | read in part |
| R9623, 7-8 August | 283 of 444, 63.7 % | 384 of 444, **86.5 %** | 369 of 425, 86.8 % | read in part |
| R9628, 15-18 August | 276 of 461, 59.9 % | 364 of 461, **79.0 %** | 347 of 436, 79.6 % | decoded, not read |
| R9630, 27 August | 210 of 331, 63.4 % | 294 of 331, **88.8 %** | 283 of 320, 88.4 % | read in part |
| R9631, 27 August | 1,851 of 2,980, 62.1 % | 2,646 of 2,980, **88.8 %** | 2,583 of 2,896, 89.2 % | read in part |
| the twelve counted letters | 6,777 of 10,521, 64.4 % | 9,335 of 10,519, **88.7 %** | | |

`fraction_read` goes from 0.671 to **0.786** (17,422 of 22,162). R9616 and R9628 keep their state and are not counted. The gain comes from signs that no longer have two values, not from new text. R9612 has 850 words instead of 851, and R9608 723 instead of 724, because a word that had been split is now joined.

**Not converted:** R9607, R9610, R9640, R9647, R9633, R9636, R9638, R9639, R9643, R9651 and R9655. Their transcriptions merge the forms, so they would have to be copied again. `fraction_read` therefore mixes the two tables.

## 3. Six code values, from sense alone
They are in `../key_codes.tsv` with "?", so the words they give count as probable, never as sure. R9613's words opposite were looked up afterwards, as the rule had announced.

| code | was | now | R9613, where R9614 has the code |
|---|---|---|---|
| `paf` | menda | manda | *mandava hazer* (208r.24); *me tiene mandado* (210v.07, found by eye: the program aligned this place wrongly) |
| `xog` | dezir? | dezi | *dezir* at 208v.04, 209r.01 and 210r.24 |
| `pil` | mente? | miento (also -mento) | *fundamentos* (208v.13), *fundamento* (208v.28) |
| `no` | nuissa? | mucha | *mucha importancia* (209r.09) |
| `mug` | palabla? | palabra | not met |
| `dog` | vimes | viniese | not met |

Four of the six thus agree with the decipherment of the time wherever R9614 has them. They keep the "sense alone" mark; whether that is still right is the maintainer's decision.

Effect: no word becomes sure. Five stop being sure, because *mendado* and *mendava* had counted with the old `paf`: three in R9594 (1,133 to 1,130), two in R9614 (1,142 to 1,140 of 1,267, 90.0 %). `no` in R9630 180r.08 is still not understood. Every change is listed in `protocol/table-adopted-2412/SIX-VALEURS.tsv`.

The readings of the unconverted letters were not touched and still show the old values, for instance *mendara* (`../dec2026/R9607_reading.txt`, 66v.20), *mendado* and *mendando* (`../R9639_reading.txt`, 111r.15 and 114v.03), counted there as sure.

## 4. R9613 f. 207v: three places to look at
F. 207v, the last page of the clear text, is on one of R9614's images. An AI agent transcribed it without seeing the folder's version (`protocol/table-adopted-2412/R9613_f207v_COPIE-2.txt`). They differ, among other places, here:

| line | `R9613_decifrado_f206.txt` | second transcription | R9614 decoded |
|---|---|---|---|
| 91 | lo que passava el rector | lo que passo con el Rector | *lo que passo con el rector* (210r.19, one letter of *passo* corrected by the readers) |
| 93 | assi me escrivio | [?amj] me escreuio | *a mi me escrevio* (210r.24) |
| 98 | los tiene assi en sospecha | los tiene [?ahun] con esperança | *ahun con esperanca* (210v.05) |

The cipher sides with the second transcription each time. `R9613_decifrado_f206.txt` was the frozen input and is not changed here; the score above was made against it. Ff. 206r-207r were not looked at again: we have no image of them.

## Notes
- `cem`, `cig` and `ci` are written with a cedilla at some places in R9614; they are given with a plain c.
- `appliquer.py` and `compte_lot_v10.py` are given with local paths taken out; the other files are as run. The scripts expect the working folder they were run in.
- Images of R9614: DECODE files collected on 12 November 2026 through Brice Dudout's browser, probably by an automatic loop in it; our log does not say whether robots.txt and the site's conditions were read first. No request was made for this work. No image is in the folder.

## Credits
Key and drawn alphabet: S. Tomokiyo (2025). Decipherment of the time: an imperial clerk. Code pairings first tried by minimumnz (`../r9610/court.md`). Calendar: G. A. Bergenroth (1866). The cipher was already known; nothing here is a new cipher.

## Hashes (SHA-256), `protocol/table-adopted-2412/`
- `COMPTE-R9614.txt` `96920e3bc3f3b6bd94198d2fde899dc88fb5c484203324b2d8ba2d71d53c72f2`
- `COMPTES.txt` `f2870f3b21f606bdb63db649359b0a3bdf55d25134ba1e00effaa9da14f0a065`
- `CONSIGNE-COPISTES.md` `07bc88334136fb228f83427bf4ceaf7ea98b89c753d717fd851be90c2db05b7f`
- `CONSIGNE-LECTEUR.md` `2756d2abd4a716caf15e2422e61cb5d6963363e3deaf3ae2d56a388ad626388f`
- `MESURE-R9614.txt` `ca5eaeb7433ae211166ff2dab1a74cb22ff890e6e5bc8a9f94c73ece0ef1d3ab`
- `PREREG-R9614.md` `f03ab0fb8d4a2f53390afd6bfcaec1779e48229937697b55d48dcbc20ded02cd`
- `R9613_decifrado_f206.txt` `f62bcc30e78c37ffc460e3b53616fa4f7f35daf54cd142d87327a4cef670fbd2`
- `R9613_f207v_COPIE-2.txt` `5884327167c6c2f5074fdd43401d06488737ae7cc52d953299bd40b0f04b7b22`
- `R9614_ARBITRE.tsv` `ad90873774b83bc3d6270de902244641361196e83b70bc5e4d8b22a9d3348d29`
- `R9614_COPIE-1.txt` `b54c3904e02a3775db77b80e56ada2bf79aa3d2b4a3925ed3d0258d8bb76e28a`
- `R9614_COPIE-2.txt` `462b5eb5ba7d7dede14ef53aa1ae4b0ec3087a0cfcae8ab71b26db491f5b0d2d`
- `R9614_ECARTS.txt` `21b9c54532d03531b3defec914fa64fe49c851022dd81949020ac17736cab8ee`
- `R9614_forms_signs.txt` `54ecfdd08b8c95ce3ea5745cfe9b6071e84ac7b95401d7ab2d9b5ec975edb9ba`
- `SIX-VALEURS.tsv` `0da8f88b23be8f5b75137e29ad38794304bae6059deba87b7d08fe32a33f2891`
- `SURS-CONTRE-R9613.txt` `a659682e3a74913712fdd48220148b2c195b8f7c463c3240877ba60e52981b49`
- `aligne.c` `e5e6fbc74cea77e416c5281567645d58eaa0e60d4f8666d820271e024b94f79e`
- `appliquer.py` `b28cd2f248644abb3dcd50e18af83abac3c294831cb4d0636922b450049f804a`
- `compare_clerk.py` `0d5d919e08c29998314020ffb0a9a00bac737ba7bd752ee8a358b4851f4a2c4e`
- `compte_lot_v10.py` `94af96fd52d12012e2488c5421def8f5642627aa7ff590bb308bfdd91ccacf3d`
- `ecarts.py` `ef304792dd9691103efb71fa3958c89685092d148a8499b63497e24bb91484e2`
- `ecrire_lectures.py` `b65304c95842860279a925cfeb8fbe429fac009dba99d03cb6b884f13d209383`
- `fusion_r9614.py` `764827e756965630dce21dada2fe78bae2ff359d00a8199c9be7d4cd35134edf`
- `key_codes.tsv` `5aad7f745ebc45747d93659a211002c0d1e4af0951d8035e1b35ec76ca576fa5`
- `sign_table_forms.tsv` `22f05c07dc8a4450cb8c037fc07cc929af5d69b922461eaa03d2ce78c8b3d41c`
- `sure_vs_clerk.py` `6dad59a478b31947b0b0f2e311fe11662977d3a3594dadac0953b7fbadc54788`
